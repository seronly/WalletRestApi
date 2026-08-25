from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.db import get_session
from app.errors.wallet import InsufficientFundsError, WalletNotFoundError
from app.schemas.wallet import (
    WalletBalance,
    WalletCreateResponse,
    WalletOperationRequest,
)
from app.services.wallet import WalletService

router = APIRouter(prefix="/api/v1/wallets", tags=["wallets"])


def get_wallet_service(session: Annotated[AsyncSession, Depends(get_session)]):
    wallet_service = WalletService(session)
    return wallet_service


@router.post("/create", response_model=WalletCreateResponse)
async def create_wallet(
    wallet_service: Annotated[WalletService, Depends(get_wallet_service)],
):
    wallet = await wallet_service.create()

    return WalletCreateResponse.model_validate(wallet)


@router.get("/{wallet_uuid}", response_model=WalletBalance)
async def get_wallet_balance(
    wallet_uuid: UUID,
    wallet_service: Annotated[WalletService, Depends(get_wallet_service)],
):
    try:
        wallet = await wallet_service.get_by_id(wallet_uuid)
    except WalletNotFoundError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e),
        )

    return WalletBalance.model_validate(wallet)


@router.post("/{wallet_uuid}/operation", response_model=WalletBalance)
async def change_wallet_balance(
    wallet_uuid: UUID,
    wallet_operation: WalletOperationRequest,
    wallet_service: Annotated[WalletService, Depends(get_wallet_service)],
):
    try:
        updated_wallet = await wallet_service.process_operation(
            wallet_uuid=wallet_uuid,
            operation_type=wallet_operation.operation_type,
            amount=wallet_operation.amount,
        )
    except WalletNotFoundError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e),
        )
    except InsufficientFundsError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e),
        )
    return WalletBalance.model_validate(updated_wallet)
