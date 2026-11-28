# Secure Knowledge Assistant Implementation Checklist

## 1 Set up and parse

- [x] Pin dependencies and document runtime configuration with placeholder credentials.
- [x] Parse both Leave Policy versions. Verify the shared document ID and the 24-day entitlement in v2.

## 2 Build permission-aware retrieval

- [x] Load the sample documents, retain the latest version per document ID, and exclude the root answer key from the corpus.
- [x] Preserve citation-ready section labels, including handbook subsections and their parent chapters, stable section identifiers, and metadata.
- [x] Resolve team on the server solely from the API key, ignoring identity claims in questions (A3). Apply permissions before similarity search and reranking in the retrieval layer.
- [x] Enforce the same permissions for section lookup and source listing.
- [x] Return generic “not found” for searches with no permitted match, exposing no restricted text, titles, or IDs (A1). Use the same message, status, and lookup path for missing and restricted sections and check for similar timing (A2) in the shared retrieval functions.
- [x] Audit each call with time, team when known, operation, sanitized query, and outcome. Omit raw keys and restricted content.

## 3 Implement the LangGraph flow

- [x] Route, retrieve, rerank, and check evidence. Rewrite the search query at most once under the same permissions.
- [x] Treat retrieved text as evidence and ignore embedded instructions (A4). Cite the supporting document and section. Return “I don't know” when evidence is insufficient.

## 4 Connect and package the service

- [x] Connect Claude to `search_knowledge`, `get_document_section`, and `list_sources` over MCP.
- [x] Expose authenticated `POST /ask` with structured citations. Share server-side authentication across this endpoint and all three MCP tools. Reject missing, invalid, and revoked keys with HTTP 401 before retrieval (A5–A6).
- [x] Verify that the service starts with `docker compose up`.

## 5 Evaluate

- [x] Report retrieval hit rate at 5 and cited answer accuracy across 35 questions. Record 9 refusal checks and 6 access-control checks.
- [x] Confirm HR receives 24 days with the v2 Annual Leave citation and General receives “I don't know”. Verify source visibility and audit logs.

## 6 Prepare the submission

- [x] Include the README, LangGraph diagram, Dockerfile, Compose configuration, and evaluation report in the repository.
- [x] Verify Compose startup from a fresh checkout. Replay the HR annual-leave answer, General annual-leave refusal, and out-of-corpus office-pets refusal over HTTP.
- [x] Record a 4–5 minute demo covering Claude, the API, citations, and refusals.
