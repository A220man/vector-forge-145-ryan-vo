"""Tests for bank statistics endpoint."""

import pytest
from httpx import ASGITransport, AsyncClient

from vector_forge.main import app


@pytest.mark.asyncio
async def test_stats_empty_bank():
    """A bank with no memories reports zero count."""
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        response = await client.get("/v1/banks/empty-bank/stats")
    assert response.status_code == 200
    data = response.json()
    assert data["bank_id"] == "empty-bank"
    assert data["memory_count"] == 0


@pytest.mark.asyncio
async def test_stats_after_retain():
    """Retaining two items makes the count reflect them."""
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        retain = await client.post(
            "/v1/banks/stats-bank/retain",
            json={
                "bank_id": "stats-bank",
                "items": [{"text": "first memory"}, {"text": "second memory"}],
            },
        )
        assert retain.status_code == 200
        response = await client.get("/v1/banks/stats-bank/stats")
    assert response.status_code == 200
    data = response.json()
    assert data["bank_id"] == "stats-bank"
    assert data["memory_count"] == 2

@pytest.mark.asyncio
async def test_stats_whitespace_bank_id_rejected():
    """A whitespace-only bank_id is rejected with HTTP 400."""
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        response = await client.get("/v1/banks/   /stats")
    assert response.status_code == 400
    data = response.json()
    assert "bank_id must not be empty or whitespace-only" in data["detail"]
