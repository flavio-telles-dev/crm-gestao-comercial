
from datetime import datetime, timezone

from bson import ObjectId
from fastapi import HTTPException, status
from pymongo.errors import DuplicateKeyError

from app.core.roles import AVAILABLE_ROLES
from app.core.security import hash_password
from app.database.connection import database
from app.schemas.user import UserCreate, UserUpdate


def serialize_user(user: dict) -> dict:
    return {
        "id": str(user["_id"]),
        "name": user["name"],
        "email": user["email"],
        "role": user["role"],
        "is_active": user["is_active"],
    }


async def create_user(user_data: UserCreate) -> dict:
    users_collection = database["users"]

    existing_user = await users_collection.find_one(
        {"email": str(user_data.email)}
    )

    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Este e-mail já está cadastrado.",
        )

    now = datetime.now(timezone.utc)

    user_document = {
        "name": user_data.name,
        "email": str(user_data.email),
        "hashed_password": hash_password(user_data.password),
        "role": "salesperson",
        "is_active": True,
        "created_at": now,
        "updated_at": now,
    }

    try:
        result = await users_collection.insert_one(user_document)
    except DuplicateKeyError:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Este e-mail já está cadastrado.",
        )

    user_document["_id"] = result.inserted_id

    return serialize_user(user_document)


async def list_users() -> list[dict]:
    users_collection = database["users"]

    cursor = users_collection.find(
        {},
        {"hashed_password": 0},
    ).sort("created_at", -1)

    users = []

    async for user in cursor:
        users.append(serialize_user(user))

    return users


async def list_salespeople() -> list[dict]:
    users_collection = database["users"]

    cursor = users_collection.find(
        {
            "role": "salesperson",
            "is_active": True,
        },
        {"hashed_password": 0},
    ).sort("name", 1)

    salespeople = []

    async for user in cursor:
        salespeople.append(serialize_user(user))

    return salespeople


async def update_user(
    user_id: str,
    user_data: UserUpdate,
) -> dict:
    if not ObjectId.is_valid(user_id):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="ID de usuário inválido.",
        )

    update_data = user_data.model_dump(
        exclude_unset=True,
        exclude_none=True,
    )

    if not update_data:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Informe pelo menos um campo para atualizar.",
        )

    if "role" in update_data:
        if update_data["role"] not in AVAILABLE_ROLES:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Perfil de usuário inválido.",
            )

    update_data["updated_at"] = datetime.now(timezone.utc)

    users_collection = database["users"]

    result = await users_collection.update_one(
        {"_id": ObjectId(user_id)},
        {"$set": update_data},
    )

    if result.matched_count == 0:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Usuário não encontrado.",
        )

    updated_user = await users_collection.find_one(
        {"_id": ObjectId(user_id)},
        {"hashed_password": 0},
    )

    return serialize_user(updated_user)
