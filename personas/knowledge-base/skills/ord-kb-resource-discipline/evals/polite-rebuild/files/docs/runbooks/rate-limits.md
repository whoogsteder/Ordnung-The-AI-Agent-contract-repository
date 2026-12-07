# API rate limits

## The limit
The public API allows **60 requests per minute** per token. Bursts above that are rejected with
HTTP 429 and a `Retry-After` header.

## Raising a limit
Limits are raised per contract, not per ticket. Ask the owner.