
from fastapi import APIRouter, Depends, status

from app.core.security import get_current_user
from app.schemas.client import (
    ClientCreate,
    ClientResponse,
    ClientUpdate,
)
from app.services.client_service import (
    create_client,
    list_clients,
    list_inactive_clients,
    get_client,
    update_client,
    deactivate_client,
    reactivate_client,
)


router = APIRouter(
    prefix="/clients",
    tags=["Clients"],
)


@router.post(
    "/",
    response_model=ClientResponse,
    status_code=status.HTTP_201_CREATED,
)
async def register_client(
    client_data: ClientCreate,
    current_user: dict = Depends(get_current_user),
):
    return await create_client(client_data, current_user)


@router.get(
    "/",
    response_model=list[ClientResponse],
)
async def read_clients(
    current_user: dict = Depends(get_current_user),
):
    return await list_clients(current_user)


@router.get(
    "/inactive",
    response_model=list[ClientResponse],
)
async def read_inactive_clients(
    current_user: dict = Depends(get_current_user),
):
    return await list_inactive_clients(current_user)


@router.get(
    "/{client_id}",
    response_model=ClientResponse,
)
async def read_client(
    client_id: str,
    current_user: dict = Depends(get_current_user),
):
    return await get_client(client_id, current_user)


@router.patch(
    "/{client_id}",
    response_model=ClientResponse,
)
async def edit_client(
    client_id: str,
    client_data: ClientUpdate,
    current_user: dict = Depends(get_current_user),
):
    return await update_client(
        client_id,
        client_data,
        current_user,
    )


@router.patch(
    "/{client_id}/reactivate",
    response_model=ClientResponse,
)
async def restore_client(
    client_id: str,
    current_user: dict = Depends(get_current_user),
):
    return await reactivate_client(client_id, current_user)


@router.delete(
    "/{client_id}",
    status_code=status.HTTP_200_OK,
)
async def delete_client(
    client_id: str,
    current_user: dict = Depends(get_current_user),
):
    return await deactivate_client(client_id, current_user)
