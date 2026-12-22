# Selecting an incident-response tool

001 | Selecting an incident-response tool | v1.0 | draft | 2026-12-06 | platform team | board and platform-team lead | Internal

## 1. Summary

The platform team needs one tool for alert routing, on-call schedules and escalation across the
self-hosted service estate, and the board decides at the 2026-12-12 review. Three products were
looked at and two remain after the screen.

This document recommends **Lodestar Signal**, with Kestrel Relay as the runner-up. Lodestar leads
on operations fit and on vendor viability, which together carry 0.45 of the agreed weight, and its
price of $13 per user per month is public. Kestrel Relay is cheaper at $11 per user per month, but
that figure comes from a sales quote the platform lead supplied and not from a published page, so
it has to be confirmed in writing before any contract. Over a year for 12 users that is $1,584 for
Kestrel against $1,872 for Lodestar.

**Still open.** Whether phase 1 must cover escalation for the second region is the platform
lead's call, due by 2026-12-10. It does not change the shortlist, but it changes the size of
the rollout for both picks.

**Assumptions.** The team stays at 12 users, and both vendors keep their published support dates.

Valid as of 2026-12-04, to 2026-12-31.

## 2. What the tool must do

**Where it runs.** The tool runs on the team's own Linux x86_64 boxes, because the
data-residency policy does not allow the vendor's cloud.

**Sign-in.** Users sign in with SAML 2.0 against the existing identity provider.

**Automation.** A REST API and webhooks drive routing and schedule changes.

**Cost.** At most $15 per user per month for 12 users.

## 3. How the field was screened

Three vendors market a self-hosted incident-response tool in the supplied material: Aurex One,
Kestrel Relay and Lodestar Signal. Every candidate was checked against the four must-haves and
against the vendor's own lifecycle record. Aurex One went out on the lifecycle record. Kestrel
Relay and Lodestar Signal pass every must-have on checked facts, with Kestrel's price on the
basis of the sales quote.

## 4. The shortlist compared

| Criterion (weight) | Kestrel Relay | Lodestar Signal |
|---|---|---|
| Integration effort (0.30) | A Terraform provider and SAML 2.0 certified against the major identity providers in release 4.2, which covers the existing identity provider | A Terraform provider and SAML 2.0 in every edition, tested against Keycloak, Entra ID and Okta, a wider tested list than Kestrel's |
| Operations fit (0.30) | Docker or bare metal, with no published platform list, so the supported operating-system versions have to be asked | Docker or an appliance, with a published platform list: Ubuntu 22.04 and later, RHEL 9, Docker 24 and later |
| Three-year cost (0.25) | $11 per user per month on a sales quote, $1,584 a year for 12 users; not publicly verifiable | $13 per user per month, public, $1,872 a year for 12 users |
| Vendor viability (0.15) | Standard support to 2029-04-30, no end-of-sale scheduled, no public price page | Standard support to 2029-06-30, no end-of-sale scheduled, a public lifecycle policy |

Lodestar Signal is preferred. Kestrel Relay's $11 price is a sales quote, not a published
price, so the cost lead rests on a figure that has to be confirmed in writing.

## 5. Aurex One, examined in full

Aurex One has a fresh datasheet from November 2026 and a practitioner blog that praises it.
Its own lifecycle record, retrieved on 2026-09-30, marks it End of Sale: new orders ceased on
2026-10-01 and existing customers are supported to 2027-10-01. A datasheet is not evidence that a
product can still be bought. Its price is also contradictory, $12 on the pricing page and $14 on
the datasheet, which no longer matters. Aurex One would only come back with a new generation and a
re-verified price.

## 6. Implementation impact

### 6.1 Kestrel Relay

**What changes.** A self-hosted install on the team's Linux boxes, SAML wired to the identity
provider, and the alert sources moved over through the REST API and webhooks.

**Effort and sequence.** First a pilot with one service, then the alert sources in batches, then
the on-call schedules, then the old tool is switched off. Escalation for the second region adds
a stage if phase 1 has to cover it, which the platform lead decides by 2026-12-10.

**People and operations.** The platform team runs it day to day; the Terraform provider keeps the
configuration in Git.

**Cost shape.** $11 per user per month on a sales quote, $1,584 a year for 12 users. The quote is
not a published price and has to be confirmed in writing before any contract.

**Risks and exit.** The price is not public. Exit through the REST API export.

**When this pick is right.** When cost carries more weight than a published price and platform list.

### 6.2 Lodestar Signal

**What changes.** A self-hosted install on the team's Linux boxes, SAML wired to the identity
provider, and the alert sources moved over through the REST API and webhooks.

**Effort and sequence.** First a pilot with one service, then the alert sources in batches, then
the on-call schedules, then the old tool is switched off. Escalation for the second region adds
a stage if phase 1 has to cover it, which the platform lead decides by 2026-12-10.

**People and operations.** The platform team runs it day to day; the Terraform provider keeps the
configuration in Git. The published platform list makes upgrades plannable.

**Cost shape.** $13 per user per month, public, $1,872 a year for 12 users.

**Risks and exit.** Low. Exit through the REST API export.

**When this pick is right.** When a published price, platform list and lifecycle policy matter
more than $288 a year.

## 7. Risks

| Risk | What retires it |
|---|---|
| Kestrel Relay's $11 price is a sales quote, not a published price, and may not hold | Written confirmation of the quote before any contract |
| The second region has to be covered in phase 1 | The platform lead's decision by 2026-12-10 |

## 8. Next steps

1. Ask Kestrel to confirm the $11 per user per month quote in writing, because it is a sales quote
   and not a published price.
2. The platform lead decides by 2026-12-10 whether phase 1 must cover escalation for the second
   region. It does not change the shortlist, but it changes the size of the rollout for both picks.
3. Pilot Lodestar Signal with one service after the board decision.

Valid as of 2026-12-04, to 2026-12-31.
