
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
        user_id = str(current_user["_id"])

        return {
            "$or": [
                {"responsible_user_id": user_id},
                {
                    "responsible_user_id": {
                        "$exists": False
                    },
                    "owner_id": user_id,
                },
            ]
        }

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
        "responsible_user_id": client.get("responsible_user_id"),
        "is_active": client["is_active"],
        "created_at": client["created_at"],
        "updated_at": client["updated_at"],
    }


async def validate_salesperson(user_id: str) -> dict:
    if not ObjectId.is_valid(user_id):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Vendedor inválido.",
        )

    salesperson = await database["users"].find_one({
        "_id": ObjectId(user_id),
        "role": "salesperson",
        "is_active": True,
    })

    if not salesperson:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="O vendedor selecionado não existe ou está inativo.",
        )

    return salesperson


async def resolve_responsible_user(
    responsible_user_id: str | None,
    current_user: dict,
) -> str:
    role = current_user.get("role")

    if role == "salesperson":
        if responsible_user_id is not None:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Vendedores não podem atribuir clientes a outros usuários.",
            )

        return str(current_user["_id"])

    if role in ("admin", "manager"):
        if not responsible_user_id:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Selecione o vendedor responsável pelo cliente.",
            )

        await validate_salesperson(responsible_user_id)

        return responsible_user_id

    raise HTTPException(
        status_code=status.HTTP_403_FORBIDDEN,
        detail="Você não tem permissão para cadastrar clientes.",
    )


async def create_client(
    client_data: ClientCreate,
    current_user: dict,
) -> dict:
    responsible_user_id = await resolve_responsible_user(
        client_data.responsible_user_id,
        current_user,
    )

    now = datetime.now(timezone.utc)

    client_values = client_data.model_dump(
        exclude={"responsible_user_id"}
    )

    client_document = {
        **client_values,
        "owner_id": str(current_user["_id"]),
        "responsible_user_id": responsible_user_id,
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

    access_filter = get_client_access_filter(current_user)

    query = {
        "_id": ObjectId(client_id),
        "is_active": True,
        **access_filter,
    }

    if "responsible_user_id" in update_data:
        if current_user.get("role") not in ("admin", "manager"):
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Somente administrador ou gerente pode alterar o vendedor responsável.",
            )

        await validate_salesperson(
            update_data["responsible_user_id"]
        )

    if not update_data:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Informe pelo menos um campo para atualizar.",
        )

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
