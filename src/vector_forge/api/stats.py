"""Bank statistics API endpoint."""

from fastapi import APIRouter, HTTPException

from vector_forge.storage.memory import memory_storage

router = APIRouter(prefix="/v1/banks", tags=["stats"])


@router.get("/{bank_id}/stats")
async def get_bank_stats(bank_id: str) -> dict:
    """Return statistics for a bank."""
    bank_id_stripped = bank_id.strip()
    if not bank_id_stripped:
        raise HTTPException(
            status_code=400,
            detail="bank_id must not be empty or whitespace-only",
        )
    return await memory_storage.get_bank_stats(bank_id_stripped)
