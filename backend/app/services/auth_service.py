
from fastapi import HTTPException, status

from app.core.security import (
    create_access_token,
    verify_password,
)
from app.database.connection import database


async def authenticate_user(email: str, password: str) -> dict:
    user = await database["users"].find_one(
        {"email": email}
    )

    if not user or not verify_password(
        password,
        user["hashed_password"],
    ):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="E-mail ou senha inválidos.",
        )

    if not user.get("is_active", False):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Usuário inativo.",
        )

    access_token = create_access_token(str(user["_id"]))

    return {
        "access_token": access_token,
        "token_type": "bearer",
    }
