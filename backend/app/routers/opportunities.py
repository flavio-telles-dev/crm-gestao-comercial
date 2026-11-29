
from fastapi import APIRouter, Depends, status

from app.core.security import get_current_user
from app.schemas.opportunity import (
    OpportunityCreate,
    OpportunityResponse,
    OpportunityUpdate,
)
from app.services.opportunity_service import (
    create_opportunity,
    list_opportunities,
    get_opportunity,
    update_opportunity,
)


router = APIRouter(
    prefix="/opportunities",
    tags=["Opportunities"],
)


@router.post(
    "/",
    response_model=OpportunityResponse,
    status_code=status.HTTP_201_CREATED,
)
async def register_opportunity(
    opportunity_data: OpportunityCreate,
    current_user: dict = Depends(get_current_user),
):
    return await create_opportunity(
        opportunity_data,
        current_user,
    )


@router.get(
    "/",
    response_model=list[OpportunityResponse],
)
async def read_opportunities(
    current_user: dict = Depends(get_current_user),
):
    return await list_opportunities(current_user)


@router.get(
    "/{opportunity_id}",
    response_model=OpportunityResponse,
)
async def read_opportunity(
    opportunity_id: str,
    current_user: dict = Depends(get_current_user),
):
    return await get_opportunity(
        opportunity_id,
        current_user,
    )


@router.patch(
    "/{opportunity_id}",
    response_model=OpportunityResponse,
)
async def edit_opportunity(
    opportunity_id: str,
    opportunity_data: OpportunityUpdate,
    current_user: dict = Depends(get_current_user),
):
    return await update_opportunity(
        opportunity_id,
        opportunity_data,
        current_user,
    )
