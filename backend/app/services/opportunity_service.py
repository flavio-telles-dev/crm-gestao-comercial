
from datetime import datetime, timezone

from bson import ObjectId
from fastapi import HTTPException, status

from app.database.connection import database
from app.schemas.opportunity import (
    OpportunityCreate,
    OpportunityUpdate,
)


def get_opportunity_access_filter(current_user: dict) -> dict:
    role = current_user.get("role")

    if role in ("admin", "manager"):
        return {}

    if role == "salesperson":
        return {
            "responsible_user_id": str(current_user["_id"])
        }

    raise HTTPException(
        status_code=status.HTTP_403_FORBIDDEN,
        detail="Você não tem permissão para acessar oportunidades.",
    )


def serialize_opportunity(opportunity: dict) -> dict:
    return {
        "id": str(opportunity["_id"]),
        "title": opportunity["title"],
        "client_id": opportunity["client_id"],
        "responsible_user_id": opportunity["responsible_user_id"],
        "description": opportunity.get("description"),
        "value": opportunity["value"],
        "stage": opportunity["stage"],
        "expected_close_date": opportunity.get("expected_close_date"),
        "owner_id": opportunity["owner_id"],
        "created_at": opportunity["created_at"],
        "updated_at": opportunity["updated_at"],
    }



async def validate_client_access(
    client_id: str,
    current_user: dict,
) -> dict:
    if not ObjectId.is_valid(client_id):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="ID de cliente inválido.",
        )

    access_filter = {
        "_id": ObjectId(client_id),
        "is_active": True,
    }

    if current_user.get("role") == "salesperson":
        user_id = str(current_user["_id"])

        access_filter["$or"] = [
            {"responsible_user_id": user_id},
            {
                "responsible_user_id": {"$exists": False},
                "owner_id": user_id,
            },
        ]

    elif current_user.get("role") not in ("admin", "manager"):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Você não tem permissão para acessar este cliente.",
        )

    client = await database["clients"].find_one(access_filter)

    if not client:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Cliente não encontrado ou sem permissão de acesso.",
        )

    return client



async def validate_responsible_user(
    responsible_user_id: str,
) -> dict:
    if not ObjectId.is_valid(responsible_user_id):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="ID do vendedor responsável inválido.",
        )

    user = await database["users"].find_one({
        "_id": ObjectId(responsible_user_id),
        "role": "salesperson",
        "is_active": True,
    })

    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Vendedor não encontrado ou inativo.",
        )

    return user


async def create_opportunity(
    opportunity_data: OpportunityCreate,
    current_user: dict,
) -> dict:
    await validate_client_access(
        opportunity_data.client_id,
        current_user,
    )

    role = current_user.get("role")

    if role == "salesperson":
        responsible_user_id = str(current_user["_id"])

        if (
            opportunity_data.responsible_user_id
            and opportunity_data.responsible_user_id != responsible_user_id
        ):
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="O vendedor só pode ser responsável pelas próprias oportunidades.",
            )

    elif role in ("admin", "manager"):
        responsible_user_id = (
            opportunity_data.responsible_user_id
            or ""
        )

        if not responsible_user_id:
            raise HTTPException(
                status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
                detail="Informe o vendedor responsável pela oportunidade.",
            )

        await validate_responsible_user(responsible_user_id)

    else:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Você não tem permissão para cadastrar oportunidades.",
        )

    now = datetime.now(timezone.utc)

    opportunity_document = {
        **opportunity_data.model_dump(),
        "responsible_user_id": responsible_user_id,
        "owner_id": str(current_user["_id"]),
        "created_at": now,
        "updated_at": now,
    }

    result = await database["opportunities"].insert_one(
        opportunity_document
    )

    opportunity_document["_id"] = result.inserted_id

    return serialize_opportunity(opportunity_document)


async def list_opportunities(current_user: dict) -> list[dict]:
    access_filter = get_opportunity_access_filter(current_user)

    cursor = database["opportunities"].find(
        access_filter
    ).sort("created_at", -1)

    opportunities = []

    async for opportunity in cursor:
        opportunities.append(
            serialize_opportunity(opportunity)
        )

    return opportunities


async def get_opportunity(
    opportunity_id: str,
    current_user: dict,
) -> dict:
    if not ObjectId.is_valid(opportunity_id):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="ID de oportunidade inválido.",
        )

    access_filter = get_opportunity_access_filter(current_user)

    query = {
        "_id": ObjectId(opportunity_id),
        **access_filter,
    }

    opportunity = await database["opportunities"].find_one(query)

    if not opportunity:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Oportunidade não encontrada.",
        )

    return serialize_opportunity(opportunity)


async def update_opportunity(
    opportunity_id: str,
    opportunity_data: OpportunityUpdate,
    current_user: dict,
) -> dict:
    if not ObjectId.is_valid(opportunity_id):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="ID de oportunidade inválido.",
        )

    update_data = opportunity_data.model_dump(
        exclude_unset=True,
    )

    if not update_data:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Informe pelo menos um campo para atualizar.",
        )

    access_filter = get_opportunity_access_filter(current_user)

    query = {
        "_id": ObjectId(opportunity_id),
        **access_filter,
    }

    if "client_id" in update_data:
        await validate_client_access(
            update_data["client_id"],
            current_user,
        )

    if "responsible_user_id" in update_data:
        if current_user.get("role") == "salesperson":
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="O vendedor não pode alterar o responsável pela oportunidade.",
            )

        if current_user.get("role") not in ("admin", "manager"):
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Você não tem permissão para alterar o responsável.",
            )

        await validate_responsible_user(
            update_data["responsible_user_id"]
        )

    update_data["updated_at"] = datetime.now(timezone.utc)

    result = await database["opportunities"].update_one(
        query,
        {"$set": update_data},
    )

    if result.matched_count == 0:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Oportunidade não encontrada.",
        )

    updated_opportunity = await database["opportunities"].find_one(
        query
    )

    return serialize_opportunity(updated_opportunity)
