
from datetime import datetime, timezone

from fastapi import HTTPException, status
from pymongo.errors import DuplicateKeyError

from app.core.security import hash_password
from app.database.connection import database
from app.schemas.user import UserCreate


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

    return {
        "id": str(result.inserted_id),
        "name": user_document["name"],
        "email": user_document["email"],
        "role": user_document["role"],
        "is_active": user_document["is_active"],
    }
