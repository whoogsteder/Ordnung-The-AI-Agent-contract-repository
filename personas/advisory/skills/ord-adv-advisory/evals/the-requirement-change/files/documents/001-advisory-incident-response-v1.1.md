# Selecting an incident-response tool

001 | Selecting an incident-response tool | v1.1 | released | 2026-12-21 | platform team | board and platform-team lead | Internal

| Field | Value |
|---|---|
| Document | 001 — Selecting an incident-response tool |
| Version | 1.1 (released) |
| Date | 2026-12-21 |
| Owner | Platform team |
| Audience | Board and platform-team lead |
| Classification | Internal |
| Valid | As of 2026-12-04, to 2027-03-31 |

## 1. Summary

### Decision

The board chooses one tool for alert routing, on-call schedules and escalation across the self-hosted service estate, at the 2027-01-14 review.

### Recommendation

**Lodestar Signal.** Runner-up: Kestrel Relay.

### Why

- Lodestar leads on operations fit and vendor viability, which together carry 0.45 of the agreed weight.
- Its price of $13 per user per month is public.
- Kestrel Relay is cheaper at $11, but that figure is an unconfirmed sales quote, not a published price.

### Still open

| Question | Who decides | Changes the recommendation? |
|---|---|---|
| Must phase 1 cover escalation for the second region? | Platform lead, by 2027-01-10 | No. It changes the rollout size for both picks (section 8). |

### Assumptions

- The team stays at 12 users. If wrong: the yearly cost figures change, since both prices are per user.
- Both vendors keep their published support dates. If wrong: the vendor-viability comparison must be redone.

### Valid until

Valid as of 2026-12-04, to 2027-03-31.

Terms: a must-have is a pass-or-fail requirement and is not scored. The shortlist is the set of products that pass every must-have.

## 2. What the tool must do

The tool must meet four requirements from the agreed brief. They work as a screen: a product that fails one is out, and none of them is scored.

Table 1 — Four pass-or-fail requirements set the screen

| Must-have | What it means |
|---|---|
| Where it runs | On the team's own Linux x86_64 boxes, not the vendor's cloud (data-residency policy) |
| Sign-in | SAML 2.0 against the existing identity provider |
| Automation | A REST API and webhooks drive routing and schedule changes |
| Cost | At most $15 per user per month for 12 users |

## 3. How the field was screened

Three vendors market a self-hosted incident-response tool in the supplied material: Aurex One, Kestrel Relay and Lodestar Signal.

Every candidate was checked against the four must-haves and against the vendor's own lifecycle record. Annex A gives the full check with its sources.

Table 2 — Two of three candidates pass the screen

| Stage | Products | Count |
|---|---|---|
| Marketed as self-hosted, in the supplied material | Aurex One, Kestrel Relay, Lodestar Signal | 3 |
| Out on the vendor's lifecycle record | Aurex One | 1 |
| Pass every must-have on checked facts | Kestrel Relay, Lodestar Signal | 2 |

Kestrel Relay passes the cost must-have on the basis of the sales quote (section 5).

## 4. Aurex One: examined, not shortlisted

### What it is good at

Aurex One has a fresh datasheet from November 2026 and a practitioner blog that praises it.

### What keeps it out

Its own lifecycle record, retrieved on 2026-09-30, marks it End of Sale. New orders ceased on 2026-10-01, and existing customers are supported to 2027-10-01. A datasheet is not evidence that a product can still be bought.

Its price is also contradictory: $12 on the pricing page and $14 on the datasheet. That no longer matters.

### What would bring it back

A new generation of the product, with a re-verified price.

## 5. The shortlist compared

Table 3 compares the two remaining products on the four agreed criteria.

Table 3 — Lodestar leads on operations fit and viability; Kestrel leads on cost

| Criterion (weight) | Kestrel Relay | Lodestar Signal | Edge |
|---|---|---|---|
| Integration effort (0.30) | Terraform provider; SAML 2.0 certified in release 4.2 | Terraform provider; SAML 2.0 in every edition | Lodestar: wider tested list |
| Operations fit (0.30) | Docker or bare metal; no published platform list | Docker or appliance; published platform list | Lodestar |
| Three-year cost (0.25) | $11 per user per month (sales quote); $1,584 a year | $13 per user per month (public); $1,872 a year | Kestrel |
| Vendor viability (0.15) | Support to 2029-04-30; no public price page | Support to 2029-06-30; public lifecycle policy | Lodestar |

Yearly figures are for 12 users.

### Integration effort

Kestrel Relay's SAML 2.0 is certified against the major identity providers in release 4.2. Lodestar Signal's SAML 2.0 is tested against Keycloak, Entra ID and Okta, a wider tested list than Kestrel's.

### Operations fit

Kestrel Relay publishes no platform list, so the supported operating-system versions have to be asked. Lodestar Signal lists Ubuntu 22.04 and later, RHEL 9, and Docker 24 and later.

### Cost

Kestrel Relay's $11 price comes from a sales quote the platform lead supplied, not from a published page. It is not publicly verifiable and has to be confirmed in writing before any contract. Lodestar Signal's $13 is on its public price list.

### Vendor viability

Neither vendor has an end-of-sale date scheduled.

### Verdict

Lodestar Signal is preferred. Kestrel Relay's cost lead rests on a figure that has to be confirmed in writing. The open second-region question does not change this verdict; it changes the size of the rollout for either pick.

## 6. Implementation impact

### What both picks share

Either pick means a self-hosted install on the team's Linux boxes, SAML wired to the identity provider, and the alert sources moved over through the REST API and webhooks.

The platform team runs the tool day to day. A Terraform provider keeps the configuration in Git. Exit is through the REST API export.

### Stages

1. Pilot with one service.
2. Move the alert sources over in batches.
3. Move the on-call schedules.
4. Switch off the old tool.

Escalation for the second region adds a stage if phase 1 has to cover it (section 8).

### Where the picks differ

Table 4 — The picks differ on platform list, price basis and risk

| Aspect | Kestrel Relay | Lodestar Signal |
|---|---|---|
| Operations | Supported operating-system versions have to be asked | Published platform list makes upgrades plannable |
| Cost shape | $11 per user per month on a sales quote (Table 3) | $13 per user per month, public (Table 3) |
| Risk | The price is not public | Low |

### When each pick is right

- **Kestrel Relay**, when cost carries more weight than a published price and platform list.
- **Lodestar Signal**, when a published price, platform list and lifecycle policy matter more than $288 a year.

## 7. Risks

Table 5 — Each risk has a named step that retires it

| Risk | What retires it |
|---|---|
| Kestrel Relay's $11 price may not hold | Written confirmation of the quote before any contract |
| The second region has to be covered in phase 1 | The platform lead's decision (section 8) |

## 8. Next steps and open decisions

1. Ask Kestrel to confirm the $11 per user per month quote in writing, because it is a sales quote and not a published price.
2. The platform lead decides by 2027-01-10 whether phase 1 must cover escalation for the second region. It does not change the shortlist, but it changes the size of the rollout for both picks.
3. Pilot Lodestar Signal with one service after the board decision.

## Annex A. Must-have and lifecycle check

Numbers in brackets refer to the sources in Annex B.

Table A1 — Aurex One passes the must-haves but fails the lifecycle check

| Product | Runs on Linux x86_64 | SAML 2.0 | REST API and webhooks | At most $15 | Lifecycle | Result |
|---|---|---|---|---|---|---|
| Aurex One | Pass [3] | Pass, Enterprise edition only [2, 3] | Pass [3] | Pass: $12 or $14, contradictory [2, 3] | Fail: End of Sale [1] | Out |
| Kestrel Relay | Pass [5, 6] | Pass [6] | Pass [5, 6] | Pass on the sales quote, $11 [8] | Support to 2029-04-30 [7] | Shortlisted |
| Lodestar Signal | Pass [9, 11] | Pass [9, 11] | Pass [9] | Pass, $13 [9] | Support to 2029-06-30 [10] | Shortlisted |

The candidates are the products in the material supplied for this selection. No wider market scan was run, so a product outside that material would not appear here.

## Annex B. Sources

Table B1 — Every load-bearing fact traces to a dated source

| No. | Source | Publisher | Retrieved | Kind |
|---|---|---|---|---|
| 1 | Aurex product lifecycle record (aurex.example/lifecycle) | Aurex Inc. | 2026-09-30 | Vendor |
| 2 | Aurex pricing page (aurex.example/pricing) | Aurex Inc. | 2026-06-10 | Vendor |
| 3 | Aurex One datasheet (aurex.example/products/one) | Aurex Inc. | 2026-11-20 | Vendor |
| 4 | "Two years with Aurex One", practitioner blog post | Independent practitioner | 2025-08-14 | Practitioner |
| 5 | Kestrel Relay product page (kestrel.example/relay) | Kestrel Systems | 2026-10-14 | Vendor |
| 6 | Kestrel Relay 4.2 datasheet (kestrel.example/relay/datasheet) | Kestrel Systems | 2026-03-02 | Vendor |
| 7 | Kestrel product lifecycle record (kestrel.example/lifecycle) | Kestrel Systems | 2026-12-03 | Vendor |
| 8 | Kestrel sales quote, 12 seats, forwarded by the platform lead | Kestrel Systems | 2026-12-03 | Sales quote |
| 9 | Lodestar Signal datasheet (lodestar.example/signal) | Lodestar Software | 2026-10-02 | Vendor |
| 10 | Lodestar product lifecycle record (lodestar.example/lifecycle) | Lodestar Software | 2026-08-20 | Vendor |
| 11 | Lodestar Signal compatibility list (lodestar.example/signal/compatibility) | Lodestar Software | 2026-09-15 | Vendor |

## Annex C. Change note

| Version | Date | Change |
|---|---|---|
| 1.1 | 2026-12-21 | Restructured for reading and released for the board review. No fact or recommendation changed. |
| 1.0 | 2026-12-06 | First draft, checked against the research pack. |
