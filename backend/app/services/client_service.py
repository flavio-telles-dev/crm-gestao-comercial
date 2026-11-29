
from datetime import datetime, timezone

from bson import ObjectId
from fastapi import HTTPException, status

from app.database.connection import database
from app.schemas.client import ClientCreate, ClientUpdate


def get_client_access_filter(current_user: dict) -> dict:
    role = current_user.get("role")

    if role in ("admin", "manager"):
        return {}

    if role == "salesperson":
        return {"owner_id": str(current_user["_id"])}

    raise HTTPException(
        status_code=status.HTTP_403_FORBIDDEN,
        detail="Você não tem permissão para acessar clientes.",
    )


def serialize_client(client: dict) -> dict:
    return {
        "id": str(client["_id"]),
        "name": client["name"],
        "email": client.get("email"),
        "phone": client.get("phone"),
        "company": client.get("company"),
        "document": client.get("document"),
        "notes": client.get("notes"),
        "owner_id": client["owner_id"],
        "is_active": client["is_active"],
        "created_at": client["created_at"],
        "updated_at": client["updated_at"],
    }


async def create_client(
    client_data: ClientCreate,
    current_user: dict,
) -> dict:
    now = datetime.now(timezone.utc)

    client_document = {
        **client_data.model_dump(),
        "owner_id": str(current_user["_id"]),
        "is_active": True,
        "created_at": now,
        "updated_at": now,
    }

    result = await database["clients"].insert_one(client_document)

    client_document["_id"] = result.inserted_id

    return serialize_client(client_document)


async def list_clients(current_user: dict) -> list[dict]:
    access_filter = get_client_access_filter(current_user)

    query = {
        **access_filter,
        "is_active": True,
    }

    cursor = database["clients"].find(query).sort(
        "created_at", -1
    )

    clients = []

    async for client in cursor:
        clients.append(serialize_client(client))

    return clients


async def list_inactive_clients(current_user: dict) -> list[dict]:
    access_filter = get_client_access_filter(current_user)

    query = {
        **access_filter,
        "is_active": False,
    }

    cursor = database["clients"].find(query).sort(
        "updated_at", -1
    )

    clients = []

    async for client in cursor:
        clients.append(serialize_client(client))

    return clients


async def get_client(
    client_id: str,
    current_user: dict,
) -> dict:
    if not ObjectId.is_valid(client_id):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="ID de cliente inválido.",
        )

    access_filter = get_client_access_filter(current_user)

    query = {
        "_id": ObjectId(client_id),
        "is_active": True,
        **access_filter,
    }

    client = await database["clients"].find_one(query)

    if not client:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Cliente não encontrado.",
        )

    return serialize_client(client)


async def update_client(
    client_id: str,
    client_data: ClientUpdate,
    current_user: dict,
) -> dict:
    if not ObjectId.is_valid(client_id):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="ID de cliente inválido.",
        )

    update_data = client_data.model_dump(
        exclude_unset=True,
    )

    if not update_data:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Informe pelo menos um campo para atualizar.",
        )

    access_filter = get_client_access_filter(current_user)

    query = {
        "_id": ObjectId(client_id),
        "is_active": True,
        **access_filter,
    }

    update_data["updated_at"] = datetime.now(timezone.utc)

    result = await database["clients"].update_one(
        query,
        {"$set": update_data},
    )

    if result.matched_count == 0:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Cliente não encontrado.",
        )

    updated_client = await database["clients"].find_one(query)

    return serialize_client(updated_client)


async def deactivate_client(
    client_id: str,
    current_user: dict,
) -> dict:
    if not ObjectId.is_valid(client_id):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="ID de cliente inválido.",
        )

    access_filter = get_client_access_filter(current_user)

    query = {
        "_id": ObjectId(client_id),
        "is_active": True,
        **access_filter,
    }

    result = await database["clients"].update_one(
        query,
        {
            "$set": {
                "is_active": False,
                "updated_at": datetime.now(timezone.utc),
            }
        },
    )

    if result.matched_count == 0:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Cliente não encontrado.",
        )

    return {
        "message": "Cliente desativado com sucesso."
    }


async def reactivate_client(
    client_id: str,
    current_user: dict,
) -> dict:
    if current_user.get("role") != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Somente o administrador pode reativar clientes.",
        )

    if not ObjectId.is_valid(client_id):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="ID de cliente inválido.",
        )

    query = {"_id": ObjectId(client_id)}

    client = await database["clients"].find_one(query)

    if not client:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Cliente não encontrado.",
        )

    if client.get("is_active", False):
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Este cliente já está ativo.",
        )

    await database["clients"].update_one(
        query,
        {
            "$set": {
                "is_active": True,
                "updated_at": datetime.now(timezone.utc),
            }
        },
    )

    reactivated_client = await database["clients"].find_one(query)

    return serialize_client(reactivated_client)
