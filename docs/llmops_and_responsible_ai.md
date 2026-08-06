# LLMOps and Responsible AI Plan

## Prompt Versioning

- Track prompt templates in source control under backend services.
- Record prompt version in release notes when changing tool selection or grounding behavior.
- Include the model deployment name and API version in environment records.

## Evaluation Set

- Store baseline checks in [data/evaluation_set.json](../data/evaluation_set.json).
- Run the set against chat, recommendation, and comparison workflows before merge.
- Verify source citations are present and aligned with answers.

## Feedback Loop

- Capture end-user feedback via `POST /api/v1/feedback`.
- Aggregate with `GET /api/v1/feedback/summary` for weekly quality review.
- Use low-rated patterns to refine prompts, retrieval filters, and category rules.

## Monitoring Strategy

- API middleware logs method, route, status code, and latency.
- Workflow logs include source IDs and selected product IDs.
- Track failed searches and empty recommendation cases for retrieval tuning.
- Add token/cost telemetry in production using provider SDK usage metadata.

## Responsible AI Controls

- Synthetic data only: product catalog, FAQ, and customer interactions.
- Grounded answers with source references in chat responses.
- Fallback behavior for weak retrieval or missing confidence.
- Privacy: avoid storing personal identifiers in analytics outputs.
- Human review required for high-risk policy or legal claims.