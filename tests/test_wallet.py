from decimal import Decimal
from uuid import uuid4

import pytest
from httpx import AsyncClient


@pytest.mark.asyncio
async def test_create_wallet(client):
    response = await client.post("/api/v1/wallets/create")
    assert response.status_code == 200
    data = response.json()
    assert "id" in data
    assert "created_at" in data


@pytest.mark.asyncio
async def test_create_wallet_persists_with_zero_balance(client: AsyncClient):
    response = await client.post("/api/v1/wallets/create")
    wallet_uuid = response.json()["id"]

    response = await client.get(f"/api/v1/wallets/{wallet_uuid}")
    assert response.status_code == 200

    wallet_balance = response.json()["balance"]

    assert Decimal(str(wallet_balance)) == Decimal("0.00")


@pytest.mark.asyncio
async def test_get_wallet_balance_not_found(client):
    temp_id = uuid4()
    response = await client.get(f"/api/v1/wallets/{temp_id}")
    assert response.status_code == 404


@pytest.mark.asyncio
async def test_wallet_deposit(client):
    response = await client.post("/api/v1/wallets/create")
    wallet_id = response.json()["id"]

    operation_data = {"operation_type": "DEPOSIT", "amount": 100.50}
    response = await client.post(
        f"/api/v1/wallets/{wallet_id}/operation", json=operation_data
    )

    assert response.status_code == 200
    data = response.json()
    assert Decimal(data["balance"]) == Decimal("100.50")


@pytest.mark.asyncio
async def test_wallet_withdraw(client):
    response = await client.post("/api/v1/wallets/create")
    wallet_id = response.json()["id"]

    await client.post(
        f"/api/v1/wallets/{wallet_id}/operation",
        json={"operation_type": "DEPOSIT", "amount": 200},
    )

    operation_data = {"operation_type": "WITHDRAW", "amount": 50.25}
    response = await client.post(
        f"/api/v1/wallets/{wallet_id}/operation", json=operation_data
    )

    assert response.status_code == 200
    data = response.json()
    assert Decimal(data["balance"]) == Decimal("149.75")


@pytest.mark.asyncio
async def test_wallet_withdraw_insufficient_funds(client):
    response = await client.post("/api/v1/wallets/create")
    wallet_id = response.json()["id"]

    await client.post(
        f"/api/v1/wallets/{wallet_id}/operation",
        json={"operation_type": "DEPOSIT", "amount": 10},
    )

    operation_data = {"operation_type": "WITHDRAW", "amount": 20}
    response = await client.post(
        f"/api/v1/wallets/{wallet_id}/operation", json=operation_data
    )

    assert response.status_code == 400
    assert "Insufficient funds" in response.json()["detail"]


@pytest.mark.asyncio
async def test_wallet_operation_not_found(client):
    temp_id = uuid4()
    operation_data = {"operation_type": "DEPOSIT", "amount": 100}
    response = await client.post(
        f"/api/v1/wallets/{temp_id}/operation", json=operation_data
    )
    assert response.status_code == 404


@pytest.mark.asyncio
async def test_wallet_operation_invalid_amount(client):
    response = await client.post("/api/v1/wallets/create")
    wallet_id = response.json()["id"]

    operation_data = {"operation_type": "DEPOSIT", "amount": -10}
    response = await client.post(
        f"/api/v1/wallets/{wallet_id}/operation", json=operation_data
    )
    assert response.status_code == 422


@pytest.mark.asyncio
async def test_wallet_operation_invalid_type(client):
    response = await client.post("/api/v1/wallets/create")
    wallet_id = response.json()["id"]

    operation_data = {"operation_type": "INVALID_TYPE", "amount": 10}
    response = await client.post(
        f"/api/v1/wallets/{wallet_id}/operation", json=operation_data
    )
    assert response.status_code == 422
