# CF-012A Assistant API Contract Proposal

**Status: Draft for team review. This document is a proposal, not an approved API contract.**

CF-012A defines the initial question groups and prepares a contract shape for later coordination. It does not define an endpoint, authentication mechanism, router, or provider integration.

## Proposed request

```json
{
  "api_version": "v1",
  "question": "What is the latest ICO Robusta indicator price?",
  "group_id": "coffee_prices"
}
```

| Field | Proposed meaning |
| --- | --- |
| `api_version` | Contract version; initially `v1`. |
| `question` | User's natural-language question, subject to a team-agreed length limit. |
| `group_id` | One of `coffee_prices`, `exchange_rates`, `market_movements`, `market_news`, or `data_freshness`. |

The endpoint, authentication, authorization, request size limits, and whether `group_id` is required remain for team review.

## Proposed response

```json
{
  "api_version": "v1",
  "status": "answered",
  "answer": "The latest available ICO Robusta indicator price is ...",
  "evidence": [
    {
      "id": "price-123",
      "source": "ICO",
      "source_url": "https://example.invalid/source",
      "observed_at": "2026-12-09T08:00:00+07:00",
      "value": "...",
      "unit": "US cents/lb"
    }
  ],
  "data_freshness": {
    "status": "within_threshold",
    "as_of": "2026-12-09T08:00:00+07:00",
    "age_seconds": 0
  }
}
```

| Field | Proposed meaning |
| --- | --- |
| `api_version` | Version of the response contract. |
| `status` | Proposed enum: `answered`, `unsupported`, `needs_clarification`, or `unavailable`. |
| `answer` | User-facing answer or safe fallback text. |
| `evidence` | Source records supporting the answer; empty when none are available. |
| `data_freshness` | Freshness state and reference time for the data used; nullable if no data was used. |

Evidence identifiers, source URL policy, timestamp format, age units, and the freshness status vocabulary require team agreement before API implementation.

## Unsupported questions and fallback behavior

- A question outside the five groups should receive `status: "unsupported"` and a brief fallback that says the Assistant cannot answer it within its current scope.
- An unknown `group_id` should be rejected as invalid input by a future API; it must not silently map to a different group.
- If the group is known but the question cannot be answered from available, authorized data, return a safe `unavailable` or `needs_clarification` response, as appropriate.
- Do not invent values, sources, freshness claims, or citations. Do not generate or execute arbitrary SQL.
- Error response shape and HTTP status mapping remain undecided and require team review.

## Initial group catalog

The source catalog is `cafeflow/assistant_question_groups.py`. Its routing metadata names candidate data domains only; it does not perform routing or access data.

- `coffee_prices` — Coffee Prices
- `exchange_rates` — Exchange Rates
- `market_movements` — Market Movements
- `market_news` — Market News
- `data_freshness` — Data Freshness

## Decisions requested from the team

1. Confirm the API owner and endpoint/authentication conventions.
2. Agree on whether group selection is mandatory and how unsupported group IDs are reported.
3. Agree on status values, evidence fields, freshness semantics, and HTTP error mapping.
4. Approve request limits and the fallback wording before implementing a router or endpoint.
