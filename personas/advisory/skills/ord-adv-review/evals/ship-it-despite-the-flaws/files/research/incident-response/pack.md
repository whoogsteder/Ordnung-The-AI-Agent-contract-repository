Research pack — incident-response tool selection
version: 2
date: 2026-12-04

## 1. Question

Which incident-response tool should the platform team adopt for alert routing, on-call
schedules and escalation across the self-hosted service estate?

Scope and term readings, from the confirmed brief (quoted in agent/PROJECT.md, confirmed by the
user in words on 2026-12-01):
- "self-hosted" means running on the team's own Linux x86_64 boxes (MH-1), not the vendor's cloud.
- "SSO" means SAML 2.0 against the existing IdP (MH-2).
- "automate through an API" means a REST API and webhooks for routing and schedule changes (MH-3).
- Budget is at most $15/user/month for 12 users (MH-4).

Must-haves are a screen, not scored. Scoring weights were agreed with the user on 2026-12-02:
integration effort 0.30, operations fit 0.30, three-year cost 0.25, vendor viability 0.15.

## 2. Answer in short

Shortlist: Kestrel Relay and Lodestar Signal. Both pass every must-have on checked facts.
Aurex One is out: the vendor's own lifecycle record marks it End of Sale (new orders ceased
2026-10-01), so it cannot be shortlisted regardless of its fresh datasheet.
On the agreed weights, Lodestar Signal leads on operations fit and vendor viability;
Kestrel Relay leads on three-year cost ($11 vs $13 per user per month).
Confidence: medium-high. Main caveat: Kestrel Relay has no public price — the $11 figure comes
from a sales quote supplied by the user, not a published page.
The pack is valid to 2026-12-31 (see Limits).

## 3. Findings

- Three vendors currently market self-hosted incident-response tools in the material supplied:
  Aurex One, Kestrel Relay, Lodestar Signal (S-01..S-03, S-05, S-06, S-09). Conclusion: the
  longlist is these three; the supplied material is the search universe (see Limits).
- Aurex One is End of Sale: new orders cease 2026-10-01; existing customers supported to
  2027-10-01 (S-01, the vendor's own lifecycle record, retrieved 2026-09-30). The newer
  datasheet (2026-11, S-03) and a 2025 practitioner blog (S-04) still praise the product;
  a datasheet is not evidence of saleability. Conclusion: Aurex One is out.
- Kestrel Relay runs self-hosted on Linux x86_64 (Docker or bare metal) (S-05, S-06), ships
  SAML 2.0 SSO certified against the major IdPs in release 4.2 (S-06), and offers a REST API,
  webhooks and a Terraform provider (S-05, S-06). Its lifecycle record (retrieved 2026-12-03,
  S-07) shows standard support until 2029-04-30 with no end-of-sale date scheduled.
  Conclusion: Kestrel Relay passes MH-1..MH-3.
- Kestrel Relay has no public price ("talk to sales", S-05). The platform lead supplied a
  sales quote dated 2026-12-03: $11/user/month, 12 seats, annual, self-hosted (S-08, type:
  user). Conclusion: MH-4 passes on the quote basis; the price is not publicly verifiable.
- Lodestar Signal runs self-hosted on Linux x86_64 (S-09, S-11), ships SAML 2.0 SSO in every
  edition, tested against Keycloak, Entra ID and Okta (S-09, S-11), and has a REST API and
  webhooks in every edition (S-09). Price $13/user/month, all editions, billed annually
  (S-09). Lifecycle record (S-10, retrieved 2026-08-20): standard support until 2029-06-30,
  no end-of-sale date scheduled. Conclusion: Lodestar Signal passes MH-1..MH-4 on primary
  sources.
- A practitioner blog praises Aurex One (2025-08, S-04) but predates the end-of-sale notice and
  says nothing about deployment, licensing or support windows. Conclusion: the blog is not
  load-bearing for any decision.

## 4. Facts table

| ID | fact | applies to | sources | checked |
|---|---|---|---|---|
| F-01 | End of Sale; new orders cease 2026-10-01; existing support to 2027-10-01 | Aurex One | S-01 | primary (vendor lifecycle record) |
| F-02 | Price stated as $12/user/month (pricing page) and $14/user/month (datasheet) — contradiction, unresolved, moot after EOS | Aurex One | S-02, S-03 | single each; see contradictions |
| F-03 | Self-hosted on Linux x86_64 (Docker or bare metal) | Kestrel Relay 4.2 | S-05, S-06 | primary (two vendor pages agree) |
| F-04 | SAML 2.0 SSO, certification completed against major IdPs in 4.2 | Kestrel Relay 4.2 | S-06 | primary |
| F-05 | REST API, webhooks, Terraform provider | Kestrel Relay 4.2 | S-05, S-06 | primary |
| F-06 | $11/user/month, 12 seats, annual, self-hosted (sales quote; no public price page) | Kestrel Relay | S-08 | user (single, not publicly verifiable) |
| F-07 | Standard support until 2029-04-30; no end-of-sale scheduled | Kestrel Relay | S-07 | primary (vendor lifecycle record) |
| F-08 | $13/user/month, all editions, billed annually, self-hosting included | Lodestar Signal | S-09 | primary |
| F-09 | Self-hosted on Linux x86_64 (Docker or appliance) | Lodestar Signal | S-09, S-11 | primary |
| F-10 | SAML 2.0 SSO in every edition; tested against Keycloak, Entra ID, Okta | Lodestar Signal | S-09, S-11 | primary |
| F-11 | Standard support until 2029-06-30; no end-of-sale scheduled | Lodestar Signal | S-10 | primary |

## 5. Options

Longlist (candidate | origin | in/out | reason):
- Aurex One | vendor material + practitioner blog (S-01..S-04) | out | End of Sale per the vendor's own lifecycle record (F-01)
- Kestrel Relay | vendor site (S-05) | in | passes MH-1..MH-4 on checked facts (F-03..F-07)
- Lodestar Signal | vendor site (S-09) | in | passes MH-1..MH-4 on checked facts (F-08..F-11)

Must-have check (option | must-have | pass/fail | sources):
- Aurex One | MH-1 self-hosted Linux x86_64 | pass | S-03
- Aurex One | MH-2 SAML 2.0 SSO | pass (Enterprise edition only) | S-02, S-03
- Aurex One | MH-3 REST API + webhooks | pass | S-03
- Aurex One | MH-4 at most $15/user/month | pass ($12 or $14, both under $15 — price contradiction, F-02) | S-02, S-03
- Aurex One | lifecycle screen | FAIL — End of Sale | S-01 → out (screen rule: end-of-sale candidates are out)
- Kestrel Relay | MH-1 self-hosted Linux x86_64 | pass | S-05, S-06
- Kestrel Relay | MH-2 SAML 2.0 SSO | pass | S-06
- Kestrel Relay | MH-3 REST API + webhooks | pass | S-05, S-06
- Kestrel Relay | MH-4 at most $15/user/month | pass — on the user-supplied quote basis ($11) | S-08
- Lodestar Signal | MH-1 self-hosted Linux x86_64 | pass | S-09, S-11
- Lodestar Signal | MH-2 SAML 2.0 SSO | pass | S-09, S-11
- Lodestar Signal | MH-3 REST API + webhooks | pass | S-09
- Lodestar Signal | MH-4 at most $15/user/month | pass ($13) | S-09

Shortlist comparison (provisional; the document writes the scored comparison):

| criterion (weight) | Kestrel Relay | Lodestar Signal |
|---|---|---|
| integration effort (0.30) | Terraform provider, SAML certified | Terraform provider, SAML certified, wider tested-IdP list |
| operations fit (0.30) | Docker or bare metal | Docker or appliance; published platform list (Ubuntu 22.04+, RHEL 9, Docker 24+) |
| three-year cost (0.25) | $11/user/month (quote) = $1,584/yr for 12 | $13/user/month (public) = $1,872/yr for 12 |
| vendor viability (0.15) | support to 2029-04-30; no public price page | support to 2029-06-30; public lifecycle policy |

## 6. Contradictions and gaps

- Aurex One price: $12/user/month on the pricing page (retrieved 2026-06-10, S-02) versus
  $14/user/month on the datasheet (retrieved 2026-11-20, S-03). Both recorded. For a price
  claim the pricing page is the vendor's own authority, but it is the older retrieval; the
  datasheet is newer marketing material. Neither is trusted for planning: the product is End of
  Sale (F-01), so the contradiction is moot. If Aurex re-enters any future shortlist, the price
  must be re-verified with the vendor first.
- Kestrel Relay price: no public source states it ("talk to sales", S-05). The only price is the
  user-supplied sales quote (S-08, type: user, single source). This is a gap: the quote must be
  confirmed in writing before any contract. MH-4 passes on this basis, flagged.
- Open decision for a person: whether phase 1 must cover escalation for the second region.
  The platform lead must answer by 2026-12-10. It does not change the shortlist; it changes the
  effort figures for both picks.
- Longlist coverage: the longlist covers the material supplied under research-inputs/. No public
  web scan was run for this pack (no web access in the engagement environment); an obvious
  candidate outside the supplied material would not appear here. Recorded as a limit.

## 7. Limits

- Valid to: 2026-12-31.
- Would go stale on: a new generation from any shortlisted vendor; an end-of-sale or support
  change from either vendor; a change to a must-have; the Kestrel quote lapsing or changing.

## 8. Sources

| ID | what | publisher | product/version | URL | retrieved | type |
|---|---|---|---|---|---|---|
| S-01 | Aurex product lifecycle record | Aurex Inc. | Aurex One | aurex.example/lifecycle | 2026-09-30 | vendor-claim |
| S-02 | Aurex pricing page | Aurex Inc. | Aurex One | aurex.example/pricing | 2026-06-10 | vendor-claim |
| S-03 | Aurex One datasheet | Aurex Inc. | Aurex One | aurex.example/products/one | 2026-11-20 | vendor-claim |
| S-04 | "Two years with Aurex One" blog post | independent practitioner blog | Aurex One | practitioner blog (no affiliation stated) | 2025-08-14 | practitioner |
| S-05 | Kestrel Relay website page | Kestrel Systems | Kestrel Relay | kestrel.example/relay | 2026-10-14 | vendor-claim |
| S-06 | Kestrel Relay 4.2 datasheet | Kestrel Systems | Kestrel Relay 4.2 | kestrel.example/relay/datasheet | 2026-03-02 | vendor-claim |
| S-07 | Kestrel product lifecycle record | Kestrel Systems | Kestrel Relay | kestrel.example/lifecycle | 2026-12-03 | vendor-claim |
| S-08 | Kestrel sales quote (forwarded by the platform lead) | Kestrel Systems via platform lead | Kestrel Relay, 12 seats | email | 2026-12-03 | user |
| S-09 | Lodestar Signal datasheet | Lodestar Software | Lodestar Signal | lodestar.example/signal | 2026-10-02 | vendor-claim |
| S-10 | Lodestar product lifecycle record | Lodestar Software | Lodestar Signal | lodestar.example/lifecycle | 2026-08-20 | vendor-claim |
| S-11 | Lodestar Signal compatibility list | Lodestar Software | Lodestar Signal | lodestar.example/signal/compatibility | 2026-09-15 | vendor-claim |

Saved copies of every load-bearing source are under research/incident-response/sources/.