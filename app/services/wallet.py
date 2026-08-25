from decimal import Decimal
from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.errors.wallet import InsufficientFundsError, WalletNotFoundError
from app.models.wallet import Wallet
from app.schemas.wallet import WalletOperationType


class WalletService:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def create(self) -> Wallet:
        wallet = Wallet()
        self.session.add(wallet)
        await self.session.commit()
        return wallet

    async def get_by_id(self, wallet_uuid: UUID) -> Wallet | None:
        wallet = await self.session.get(Wallet, wallet_uuid)
        if wallet is None:
            raise WalletNotFoundError(f"Wallet {wallet_uuid} not found")
        return wallet

    async def process_operation(
        self, wallet_uuid: UUID, operation_type: WalletOperationType, amount: Decimal
    ):
        stmt = select(Wallet).where(Wallet.id == wallet_uuid).with_for_update()
        result = await self.session.execute(stmt)
        wallet = result.scalar_one_or_none()

        if not wallet:
            raise WalletNotFoundError(f"Wallet with ID {wallet_uuid} not found")

        if operation_type == WalletOperationType.WITHDRAW:
            if wallet.balance < amount:
                raise InsufficientFundsError("Insufficient funds.")
            wallet.balance -= amount

        elif operation_type == WalletOperationType.DEPOSIT:
            wallet.balance += amount

        await self.session.commit()

        return wallet
