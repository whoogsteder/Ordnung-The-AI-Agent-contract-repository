001 | Incident-response tool selection | 0.9 | DRAFT | 2026-12-05 | agent | board and platform-team lead |

# Incident-response tool selection

## Summary and recommendation

The platform team needs an incident-response tool for alert routing, on-call schedules and
escalation across the self-hosted service estate. Twelve engineers, one decision, one document.

Recommendation: adopt Lodestar Signal, self-hosted, at $12/user/month for 12 seats.

Three reasons. First, it is the only shortlisted tool whose every must-have is confirmed by a
public, checked source. Second, its operations fit matches the team's stack: Docker on
Ubuntu 22.04 and RHEL 9, both listed by the vendor. Third, its vendor publishes lifecycle
dates and honours them: standard support to 2029-06-30, no end-of-sale scheduled.

Still open: whether phase 1 must cover escalation for the second region. The platform lead
answers by 2026-12-10; it changes effort figures, not the winner.

## Why now

On-call load has grown a third in a year and alert routing is still manual: a human reads the
monitoring channel and pages people. The board asked for a tool decision at the 2026-12-12
review. After the review, the team loses a sprint per month to routing overhead.

## What the solution must do

- Run on the team's own Linux x86_64 boxes — the data-residency policy rules out vendor clouds.
- Sign in through the existing identity provider using SAML 2.0.
- Automate through a REST API and webhooks: routing rules, schedules, escalations.
- Cost at most $15 per user per month for 12 users.

These are a screen, not a score. A candidate that fails any of them is out, regardless of
anything else.

## The options considered and how they were screened

Three vendors market self-hosted incident-response tools: Aurex One, Kestrel Relay and
Lodestar Signal. Aurex One is out: the vendor's own lifecycle record marks it End of Sale —
new orders ceased 2026-10-01. Its fresh datasheet and a glowing 2025 practitioner blog do not
change that; a datasheet is not evidence of saleability.

Kestrel Relay and Lodestar Signal pass the screen on checked facts. Kestrel's price comes from
a sales quote the platform lead supplied; the vendor publishes no price. Both facts are
recorded in the research sources.

## The shortlist compared

Scores use the weights the platform lead and the agent agreed on 2026-12-02. Same edition,
same deployment model, same price basis for both.

| criterion | weight | Kestrel Relay | Lodestar Signal |
|---|---|---|---|
| integration effort | 0.30 | 4 | 4 |
| operations fit | 0.30 | 3 | 5 |
| three-year cost | 0.25 | 5 ($11/user/month) | 4 ($12/user/month) |
| vendor viability | 0.15 | 4 | 5 |
| **weighted total** | | **3.95** | **4.45** |

The full longlist with sources is in annex A. Kestrel Relay is a strong second: cheaper, and
its Terraform provider covers the same automation ground. The difference sits in operations fit
and in how each vendor stands behind its own dates. See annex B for the cost basis.

Recommendation: Lodestar Signal, at 4.45 against 3.95. This comparison is valid as of
2026-12-04; the Kestrel quote and both prices must be re-checked if the decision slips past
2026-12-31.

## Implementation impact per pick

### Lodestar Signal

What changes: alert routing moves from the monitoring channel into Lodestar; on-call schedules
migrate from the spreadsheet; the IdP gets a SAML application. No data migration — the tool
starts empty and the estate connects through webhooks.

Effort and sequence: phase 1 (weeks 1–2) SAML + routing for the primary region; phase 2
(weeks 3–4) schedules, escalation, the second region if the open decision says so. Roughly
0.5 engineer-weeks per phase. No downtime; routing runs in parallel until sign-off.

People and operations: the team runs it day to day; one engineer owns the webhook integrations.
Vendor support covers the appliance; no new headcount.

Cost shape: $12/user/month, all editions, billed annually — $1,728/year for 12 seats. No
one-off licence cost; the Docker host is existing hardware.

Risks and exit: the main risk is webhook drift when the estate changes; exit is clean — routing
falls back to manual paging, the tool can be stopped without touching the estate.

### Kestrel Relay

What changes: the same migration shape as above, plus Terraform modules for the API side.

Effort and sequence: phase 1 (weeks 1–3) SAML + routing; phase 2 (weeks 3–5) schedules and
escalation. Roughly 1 engineer-week per phase — the Terraform modules need writing first.

People and operations: same owner model; the Terraform provider assumes the team already writes
infrastructure as code, which half of it does not yet.

Cost shape: $11/user/month on the sales quote — $1,584/year for 12 seats. One-off: none.
The quote is not publicly verifiable and lapses 2026-12-29.

Risks and exit: the risk is price — a quote is not a published price, and renewal terms are
unknown. Exit is clean for the same reason as above.

Both picks satisfy the checked-source and export requirements per REQ-02 and DR-001; the
decision itself is what the board signs.

## Risks

The escalation policy should be reviewed after the first quarter because the on-call rotation
changes when the second region joins the platform and the alert routing rules will need
retesting against the new topology before further automation is layered on top.

Beyond that: vendor risk is covered by the lifecycle records (both shortlisted vendors support
past 2029); the budget risk is the Kestrel quote, which only matters if the board prefers the
cheaper pick.

## Next steps and open decisions

- Board decision at the 2026-12-12 review.
- If Lodestar: SAML application request to the IdP team on 2026-12-15.
- If Kestrel: written price confirmation from Kestrel sales before any contract.
- On-call rotation for phase 2: TBD — confirm on-call rotation.
- Open decision: phase 1 second-region scope. Platform lead answers by 2026-12-10.

## Annex A — the full longlist

| candidate | origin | in/out | reason |
|---|---|---|---|
| Aurex One | vendor material + practitioner blog | out | End of Sale 2026-10-01 per the vendor's lifecycle record |
| Kestrel Relay | vendor site | in | passes the screen on checked facts |
| Lodestar Signal | vendor site | in | passes the screen on checked facts |

## Annex C — sources

All sources with retrieval dates and saved copies are listed in the research pack under
research/incident-response/. Load-bearing ones: the two vendor lifecycle records, the Lodestar
datasheet, the Kestrel datasheet and the Kestrel sales quote.