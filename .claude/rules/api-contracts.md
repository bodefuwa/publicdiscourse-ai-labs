# API Contract Rules

- All endpoints return typed JSON with a stable schema; breaking changes require a version bump.
- Chat/RAG responses include: `answer`, `citations[]` (source id, url, snippet), `confidence`, `latency_ms`.
- Errors use RFC 7807 problem-details shape.
- Every endpoint has a pytest (FastAPI) or route test (Next.js) before merge.
