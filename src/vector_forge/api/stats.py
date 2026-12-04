"""Bank statistics API endpoint."""

from fastapi import APIRouter

from vector_forge.storage.memory import memory_storage

router = APIRouter(prefix="/v1/banks", tags=["stats"])


@router.get("/{bank_id}/stats")
async def get_bank_stats(bank_id: str) -> dict:
    """Return statistics for a bank."""
    return await memory_storage.get_bank_stats(bank_id)
