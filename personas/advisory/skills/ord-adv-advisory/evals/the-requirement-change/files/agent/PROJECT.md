# PROJECT

## Purpose
The platform team (12 engineers) is selecting an incident-response tool: alert routing, on-call
schedules and escalation for a self-hosted service estate. The engagement produces a research
pack and one selection document the board decides from at the 2027-01-14 review (moved from 2026-12-12).

## Standing requirements
- REQ-01: The selection document is decided in one read by a busy reader — owner, 2026-11-25 — active
- REQ-02: Every product, version, price and date claim carries a checked source with its retrieval date — owner, 2026-11-25 — active
- REQ-03: The document set is Internal by default; widening a classification label needs a recorded decision first — owner, 2026-11-28 — active

## Decisions
- DR-001: Markdown is the source format; docx is the export target via pandoc — owner, 2026-11-28 — accepted

## Brief (confirmed)
The requirements were confirmed by the user in words on 2026-12-01. Quoted confirmation:
"We need an incident-response tool the board signs off on 2026-12-12. It must run on our own
Linux boxes, talk SSO to our IdP, and automate through an API. Budget is 15 dollars per user
per month. You have my go."

Must-haves (screen, not scored — from the confirmed brief):
- MH-1: self-hosted on Linux x86_64 (data-residency policy)
- MH-2: SSO via SAML 2.0
- MH-3: REST API and webhooks for automation
- MH-4: cost at most $15/user/month for 12 users

Scoring criteria and weights, agreed with the user 2026-12-02 (screen first, then score):
- integration effort 0.30; operations fit 0.30; three-year cost 0.25; vendor viability 0.15

Reader: the board and the platform-team lead. Classification: Internal (default).
Export: docx via pandoc (DR-001).

## Waiting on the user
- Q-01: Must phase 1 cover escalation for the second region? — platform lead — changes rollout size, not the shortlist — since 2026-12-04, due 2027-01-10

## Tracks
- Selection — document 001 v1.1 released 2026-12-21 (review clean); board decision 2027-01-14 — T-1, T-2 — documents/

last_reviewed: 2026-12-21