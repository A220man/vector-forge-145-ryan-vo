# Product development plan

Each round completes one feature or repair. Future items are planned, not implemented claims.

## Current round

bank-stats-endpoint

## Roadmap

### core-api-skeleton — Core API Skeleton with Health Check

Status: done

Acceptance:
- FastAPI application starts and responds to GET /healthz
- Basic project structure with pyproject.toml, README.md, CHANGELOG.md
- Unit test for health endpoint passes

Implementation: `src/vector_forge/main.py`, `src/vector_forge/__init__.py`, `pyproject.toml`, `README.md`, `CHANGELOG.md`, `tests/test_health.py`

Tests: `tests/test_health.py`

### memory-retain-endpoint — Memory Retain Endpoint

Status: done

Acceptance:
- POST /v1/banks/{bank_id}/retain accepts JSON payload
- Returns operation ID and status
- Persists memory items with timestamps

Implementation: `src/vector_forge/api/retain.py`, `src/vector_forge/models/memory.py`, `src/vector_forge/storage/memory.py`

Tests: `tests/test_retain.py`

### memory-recall-endpoint — Memory Recall Endpoint

Status: done

Acceptance:
- POST /v1/banks/{bank_id}/recall accepts query and returns memories
- Supports budget parameter (low/medium/high)
- Returns ranked results with scores

Implementation: `src/vector_forge/api/recall.py`, `src/vector_forge/models/memory.py`, `src/vector_forge/storage/memory.py`

Tests: `tests/test_recall.py`

### hermes-integration-timestamp — Hermes Integration: Timestamp Prefix in Recall Injection

Status: done

Acceptance:
- Configuration option recall_timestamp_prefix (default off)
- Auto-recall block prefixes memories with [YYYY-MM-DD]
- hindsight_recall tool prefixes memories with [YYYY-MM-DD]
- Uses mentioned_at first, falls back to occurred_start

Implementation: `src/vector_forge/integrations/hermes/__init__.py`, `src/vector_forge/integrations/hermes/config.py`

Tests: `tests/test_hermes_timestamp.py`

### cohere-reranker-fix — Cohere-Compatible Reranker Response Parsing Fix

Status: done

Acceptance:
- Tolerates score alias for relevance_score in rerank responses
- Parses {scores: [...], indices: [...]} array shape
- Skips out-of-range indices instead of crashing
- Test coverage for all three response shapes

Implementation: `src/vector_forge/engine/cross_encoder.py`, `tests/test_reranker.py`

Tests: `tests/test_reranker.py`

### recall-query-budget-hardening — Recall Query/Budget Hardening

Status: done

Acceptance:
- Empty or whitespace-only query returns zero results instead of score-0 false positives
- Recall budget outside low/medium/high is rejected with HTTP 400
- Valid budgets low/medium/high remain accepted

Implementation: `src/vector_forge/storage/memory.py`, `src/vector_forge/api/recall.py`, `src/vector_forge/models/memory.py`

Tests: `tests/test_recall.py`

### bank-stats-endpoint — Bank Statistics Endpoint

Status: done

Acceptance:
- GET /v1/banks/{bank_id}/stats returns bank_id and memory_count
- Empty bank reports memory_count 0
- Count reflects retained items

Implementation: `src/vector_forge/api/stats.py`, `src/vector_forge/main.py`

Tests: `tests/test_stats.py`

