
from fastapi import APIRouter, Depends, HTTPException, status

from app.core.security import get_current_user, require_roles
from app.schemas.user import UserCreate, UserResponse, UserUpdate
from app.services.user_service import (
    create_user,
    list_users,
    list_salespeople,
    update_user,
)


router = APIRouter(
    prefix="/users",
    tags=["Users"],
)


@router.post(
    "/",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED,
)
async def register_user(
    user_data: UserCreate,
    current_user: dict = Depends(require_roles("admin")),
):
    return await create_user(user_data)


@router.get(
    "/",
    response_model=list[UserResponse],
    dependencies=[Depends(require_roles("admin"))],
)
async def get_users():
    return await list_users()


@router.get(
    "/salespeople",
    response_model=list[UserResponse],
    dependencies=[Depends(require_roles("admin", "manager"))],
)
async def get_salespeople():
    return await list_salespeople()


@router.patch(
    "/{user_id}",
    response_model=UserResponse,
)
async def edit_user(
    user_id: str,
    user_data: UserUpdate,
    current_user: dict = Depends(require_roles("admin")),
):
    if (
        user_id == str(current_user["_id"])
        and user_data.role is not None
        and user_data.role != current_user.get("role")
    ):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Você não pode alterar o próprio perfil.",
        )

    return await update_user(user_id, user_data)


@router.get("/me")
async def read_current_user(
    current_user: dict = Depends(get_current_user),
):
    return {
        "id": str(current_user["_id"]),
        "name": current_user["name"],
        "email": current_user["email"],
        "role": current_user["role"],
        "is_active": current_user["is_active"],
    }
