# Changelog

## 1.13.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.12.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.11.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.10.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.9.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.9.0 — work-in-progress checkpoint

### Added
- Bank statistics endpoint: GET /v1/banks/{bank_id}/stats returns bank_id and memory_count
- Wired stats router into the FastAPI app
- Test coverage: tests/test_stats.py (empty bank and post-retain count)

## 1.8.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.7.1 — work-in-progress checkpoint

### Added
- Recall endpoint now validates `limit` parameter: must be a positive integer (rejected with HTTP 400 otherwise)
- Added test coverage for limit validation: `test_recall_invalid_limit_returns_400`, `test_recall_valid_limits_accepted`

## 1.7.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.6.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.5.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.4.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.3.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## [1.2.0] - 2026-11-08

### Added
- Hermes integration timestamp prefix feature (HERMES_RECALL_TIMESTAMP_PREFIX)
- Configurable timestamp prefix for auto-recall block and hindsight_recall tool
- Uses mentioned_at first, falls back to occurred_start
- Test coverage for timestamp formatting (tests/test_hermes_timestamp.py)

## [0.3.0] - 2026-11-05

### Added
- Hermes integration timestamp prefix feature (HERMES_RECALL_TIMESTAMP_PREFIX)
- Configurable timestamp prefix for auto-recall block and hindsight_recall tool
- Uses mentioned_at first, falls back to occurred_start
- Test coverage for timestamp formatting (tests/test_hermes_timestamp.py)

## [0.2.0] - 2026-10-31

### Added
- Memory models (MemoryItem, RetainRequest/Response, RecallRequest/Response/Result)
- In-memory thread-safe storage (MemoryStorage)
- Retain API endpoint (POST /v1/banks/{bank_id}/retain)
- Recall API endpoint (POST /v1/banks/{bank_id}/recall) with word-overlap ranking
- API router modules (retain.py, recall.py)
- Package init files for models, api, storage

## [0.1.0] - 2026-10-26

### Added
- Initial project structure
- FastAPI application skeleton
- Health check endpoint
- Basic test setup
