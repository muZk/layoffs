# Layoffs 2026 — schema v2

One causal vocabulary. The first 235 records were reviewed on 2026-09-17; 256 were added on 2026-12-23 (see the last section). The previous
competing AI axes are archived in `2026-legacy-classifications.json`. They must not be
joined back into current causal counts. No `ai_cause` versus `ai_observation` axis exists.

`causes` means reasons **attributed by the cited source**, with their level of detail. It is not
an independent determination of what caused the layoffs. Multiple causes can coexist.
An empty array means the available evidence does not identify an event-specific reason; it does not
mean there was no cause or no AI contribution.

## Explore these fields

| Field | Meaning |
|---|---|
| `coverage_source` | Where present, tracker name, retrieval date and tracker date for the coverage extension. |
| `record_id` | Stable ID, independent of corrections to dates. |
| `company`, `date` | Name and recorded announcement/report date. Date issues remain flagged where unresolved. |
| `record_type` | `announcement`, `historical_report`, or `annual_workforce_change`. |
| `causes` | Overlapping list of attributed reasons; filter by specificity for concrete mechanisms. |
| `cause_details` | One entry per cause: `summary`, `attribution`, `scope`, `source_url`, `specificity`; optional `evidence_access`. |
| `cause_status` | `specified` (at least one concrete mechanism), `generic` (only generic reasons), `unspecified` (no event-specific explanation identified in reviewed material), `unresolved` (limited evidence), `unavailable`. |
| `context` | Separate facts that do not establish an event-level mechanism. Kind, short summary and source. Not an exhaustive fact inventory or second AI classification. |
| `denials` | Exact target, speaker, summary and source. No generic “denies AI” boolean. |
| `review` | Review date, status, individual assessment, source URLs and remaining issues. |
| `laid_off`, `pct` | Recorded announced headcount and fraction; unknown is null. Neither means completed layoffs. Check scope and issues before summing. |
| `headcount_scope` | Distinguishes event, multi-year plan, multi-round report, derived residual and uncertain figures. |
| `reported_workforce_change` | Preserved numbers that must not be treated as the event's gross layoffs, including annual net reductions. |
| `industry`, `stage` | Original descriptive categories. `stage=Unknown` is unknown, not private. Acquired entities are not classified as public merely because the parent is listed. |
| `country`, `location_hq`, `raised_mm` | Retained source descriptors; not used in this analysis. |
| `source_url`, `source_used` | Original reference and alternate reference. Original reference can be wrong; follow cause-level sources and review issues. |
| `reason` | Concise reviewed synopsis. Use structured causes for counting. |

## Cause vocabulary

| Cause | Inclusion rule |
|---|---|
| `ai_substitution` | Source links AI, alone or with other automation, to performing or eliminating the work of affected roles. Mixed automation is disclosed; no assumption that all jobs are replaced by AI alone. |
| `ai_productivity` | Source links a smaller workforce to AI-enabled output or capacity. Expected gains count as an attribution, not measured results. |
| `ai_work_redesign` | Specific AI-related changes in role requirements, team structure or workflows are linked to cuts. Generic AI-first branding is insufficient. |
| `ai_investment_reallocation` | Explicit reallocation of resources from cuts toward AI roles, products or infrastructure. Not all investment is capex. |
| `ai_market_disruption` | AI changes demand, distribution or viability of the firm's product and that change is linked to cuts. Selling AI products or entering an AI market is insufficient. |
| `cost_cutting` | Explicit lower costs, margin, profitability or cash-savings objective. |
| `organizational_consolidation` | Specified duplication, merging of functions/sites or removal of management layers. |
| `strategic_pivot` | Specified change in product, customer segment, business model, or explicitly discontinued workstreams. |
| `m_and_a` | Acquisition integration or duplicate roles explicitly linked to cuts; timing alone is insufficient. |
| `financial_distress` | Financing, solvency or business-viability constraint linked to cuts/closure. Weak results alone are insufficient. |
| `demand_decline` | Lower demand or engagement explicitly linked to the reduction. Renamed from `demand_collapse` to avoid exaggerating magnitude. |
| `shutdown` | Closure of the company/business as a whole. |
| `unit_closure` | Closure of a particular unit or site. |
| `work_relocation` | Work moves elsewhere; not automatically lower-cost offshoring. |
| `market_exit` | Company withdraws from a customer market; reducing employment locations while still serving customers is relocation. |
| `lost_contract` | Loss of specific customer work linked to the reduction. |
| `regulatory` | Specified regulatory change linked to cuts. |
| `ipo_prep` | Source explicitly links cuts to listing preparation; proximity alone is insufficient. |
| `performance_cull` | Source identifies performance reviews as the selection mechanism; this does not verify individual performance. |
| `overhiring_correction` | Explicit event-specific attribution to excess hiring. First assigned in December 2026 (Pump.fun, Redwood Materials, Nothing, Vanta); workforce growth alone is insufficient. |

Do not automatically assign both productivity and substitution to the same statement.
Use the mechanism actually described. Multiple AI mechanisms require distinct evidence.

Attribution: `company_stated`, `press_reported`, `worker_reported`,
`reported_inference`, or `company_and_worker_reported`. A company statement quoted by
a newspaper is still company attribution. Anonymous reporting is not company attribution.
These labels describe provenance, not truth scores.

Scope: normally `event`; also `announced_plan`, `multi_year_plan`, `multi_round_period`,
`year_to_date`, `historical_period`, or `annual_period`. An announced multi-year plan
can be analyzed as an announcement; its headcount must not be presented as completed H1 cuts.
Broad plan facts without attribution to the specific event belong in context (Oracle).

Review status: `source_reviewed` means relevant source material was inspected, not that
every number was independently corroborated; `partial` means previews/secondary summaries
or restricted originals limit assessment; `unavailable` means no usable causal source.
A record can have a supported cause and still have partial source access.

## Counting and matrix

These counts describe the first-half edition. There were 233 H1 records. Five concern period-level departures or annual net changes
(Multiverse, GoCardless, Dell, Oracle annual report, SoundThinking quarterly report), leaving 228 announcement records. These are not guaranteed
to be 228 unique independent rounds: possible overlaps remain flagged for Expedia, Meta
and Vimeo. Two July records remain in the dataset but outside H1 counts.

Cross **non-AI mechanisms × AI mechanisms**, deriving both from `causes`. Include a
“No other specified cause” row and “No AI mechanism specified” column so every retained
announcement has a place. The latter is not a no-AI verdict. Show unresolved evidence and
context in drill-down. Cause-pair co-occurrence is also valid; it is descriptive, not proof
of statistical association or causal effect. Never cross AI cause against a duplicate AI
narrative label and call it correlation. Display unique-record denominators and warn that
rows and columns overlap.

CSV encodes nested values as JSON. Null scalar values export as empty cells. Archived
classifications and old charts/notebooks are historical and require migration before reuse.


## Affected work (reviewed 2026-09-17)

All 228 H1 announcement records have `affected_work`. `status` is `identified` (62),
`unit_only` (8), or `not_identified` (158). `functions` uses the 12 keys in
`research/functions/taxonomy.json`; multiple functions may apply. `details` supplies
source URL, attribution, summary and `evidence_access` (`full`, `partial`, or
`prior_review`). Four identified records rely on partial extracts; seven retain
prior-review evidence. `units` records business units separately; `levels` records
seniority, not occupations. `review` records date, method, sources and limitations.
No function identified means no explicit affected occupation found in reviewed
material, not proof that no information exists. Industry, AI use, hiring destinations
and business-unit names are not evidence of eliminated occupations.

Function × cause cells count records, never jobs. Function rows overlap. The four
explanation groups partition each row; individual-cause columns overlap. The unknown
function row includes both unit_only and not_identified (166 records in the January-June edition).
`related_records` flags Credit Karma as a reported subset of Intuit's plan.
`headcount_accounts` retains disputed or multi-notice counts without treating them
as a settled event size. Review outcomes are retained in each record and the audit chain in `coverage/`.


## Specificity of attributed explanations

`causes` is the single collection of attributed reasons, including general reasons.
Every `cause_details` entry has `specificity: concrete | generic`; this describes
explanatory detail, not confidence, truth or source access. Concrete mechanisms
describe an operating change or an explicit causal constraint; they do not require
measured effects or an independently proven causal link. Generic reasons retain
meaningful attributed language without inventing a specific mechanism.

Generic taxonomy: organizational_realignment, strategic_priorities, operational_efficiency,
market_conditions, ai_transition. Event-specific AI transition language is different
from background AI products or investment. The latter stays in context. Transferred
AI claims are removed from ai_link_unspecified context to avoid duplicate axes.

H1 coverage in version 1 (`data/editions/v1-2026-12-23`): 163 announcements with at least one concrete mechanism,
43 with generic reasons only, 11 with no reason identified, 9 with insufficient
causal evidence and 2 without a recovered causal source (228 total).
Generic-only counts cover those 43 records; generic language is not exhaustively
coded alongside previously concrete explanations across the whole collection.

In version 1, concrete AI mechanisms occur in 74 records; the other 34 AI-linked records have only a general AI attribution. All-explanation mode counts 108 AI-attributed records, including 11 whose general link is retained from the tracker without separate mechanism corroboration. Neither measure counts verified replacement. Hiring comparisons use all attributed reasons.

`generic_review` documents the follow-up of all 46 announcements initially carrying
only generic reasons: `outcome` = mechanism_recovered (5),
published_reason_remains_general (38), or investigation_limited (3).
It stores the review date, Spanish assessment and open question, search scope and
consulted source URLs. This is research provenance, not another causal category.
Access limits in Aleph Alpha, Snowflake and MRI do not erase their already available
generic attribution or move them into the unrelated evidence-limited cause_status.
An available statement and an inaccessible potentially richer original can coexist.

Reproduction: run `scripts/validate_causes.py`, `scripts/build_normalized.py`,
then `scripts/build_notebooks.py`. Historical before/after reviews remain in
`coverage/`; the old one-time curation scripts are not needed for analysis.

## AI consistency rule — 2026-09-28

An event-linked attribution is sufficient; independently measured replacement is not required. Explicit redirection of people or investment toward AI qualifies as `ai_investment_reallocation`, including mixed investment programs. A source linking this reduction to an AI-oriented organizational or product transition qualifies as `ai_transition` when no more specific mechanism is established. Our own additions require a documented attribution; AI product ownership alone is insufficient. Existing tracker event labels are retained under the tracker-first policy below, while a documented different-event explanation can justify an exception. Company denials do not erase a separately documented attribution; preserve both with their respective scope.

A product pivot can also have an AI reason when the same source explicitly connects the staffing decision to that AI direction. These are overlapping descriptions of one decision, not independent causes or a count of twice as many affected people. The September 28 consistency screen adds 16 such missing attributions, retaining all headcounts and population exclusions. See `research/ai-tracker-comparison/consistency-review.json` and the before/after audit in `coverage/ai-consistency-2026-09-28.json`.


## Tracker-first AI attribution policy (September 28, 2026)

Layoffs.fyi’s event-level AI classifications are the baseline. Lack of access to its linked source, lack of company confirmation, or a more general corporate explanation is not enough to remove a classification. We preserve additional AI attributions documented in other sources, and diverge only for a documented event or scope mismatch, correction, or later clarification. A later publication must concern the same event.

Eleven general AI links are retained from the tracker without independently corroborating its detailed mechanism. They use `ai_transition`, `reported_inference`, and the tracker as `source_url`; summaries explicitly identify this provenance. Full access to the tracker is not full access to its underlying article. These cases are counted as attributed AI links, not confirmed replacement or company statements. Seven other additions have additional source or plan-level context. Verily remains excluded from AI classification because the tracker names a devices closure announced in August 2025 for a June 2026 notice. The 17 additional AI announcements absent from the tracker remain included. See `coverage/ai-tracker-baseline-2026-09-28.json`.

## Evidence follow-up (2026-09-29)

`evidence_followup` records the latest targeted investigation, its outcome, remaining limit and research-log path. It does not independently change a cause or a source-access status. Historical `generic_review` notes describe their dated investigation; consult this newer field for current follow-up. Fourteen records were reviewed. The before/after chain is stored in `coverage/evidence-followup-2026-09-29.json`.


## Full-year extension (2026-12-23)

253 tracker events were added: July 1 to December 21, plus first-half events recovered after September 17. Three verified events absent from the tracker were also recorded.

| Field | Meaning |
|---|---|
| `exclusion` | Why an announcement is not counted in the year: `part_of_another_announcement` (with `counted_in`), `not_a_layoff`, `no_layoff_reported`, `unconfirmed_plan`, `not_a_2026_event` or `not_in_tracker` (verified, reported separately). |
| `edition_note` | `added_after_h1_edition`: first-half event counted only in the full year. |
| `cause_details.*.quote` | Short passage supporting the reason, compared with the retrieved page where it was readable. |
| `coverage_source.tracker_ai_label` | Layoffs.fyi AI label at retrieval. |

A local tranche, country share or downward revision of a counted plan is linked and excluded. Credit Karma (part of Intuit's plan) follows this rule in the full year and stays in the first-half edition, which predates it.

An AI reason requires a source linking AI to the specific cut. An AI product, an AI-first slogan or a journalist's background remark goes to `context`; such cases are marked `ai_link_not_established` (12 records). AI labels from the tracker remain the baseline.

Context records facts that complicate the stated reason, such as falling revenue, debt or hiring. They are not counted as reasons unless a source connects them to the cut.

### Consistency rules from the label review

Scope:
- A cut first disclosed in later financial reporting counts when it was not already counted. Its figure is marked `multi_round_period` if it covers several rounds (Fiserv).
- A plan still undecided is excluded as `unconfirmed_plan` (SAP). A cut reported as decided counts even if its execution is unconfirmed, and carries that issue (eToro).
- Voluntary departure programs count when the tracker lists them, with `headcount_scope=voluntary_departures`, so totals can be shown without them.

Labels:
- `press_reported` is for a reason the outlet attributes to sources or documents. `reported_inference` is for the outlet's own reading.
- `financial_distress` needs a stated financing, solvency or viability constraint. Losses or falling revenue alone go to `context`.
- `organizational_consolidation` needs named layers, duplication or merged units.
- `strategic_pivot` needs something that changed or stopped.
- A generic reason is added only when it says something the concrete reasons do not.
- `ai_work_redesign` needs a named change in roles, teams or workflows. Otherwise use `ai_transition`.
- Automation that the source does not describe as AI gets no AI label.

Added after the second review:
- `date` is when the cut was communicated to staff or authorities, when a source gives it. Otherwise it is the date of the first report. An approximate day carries `day_approximate`.
- A headcount that mixes layoffs with relocation offers is unknown in `laid_off` and kept in `headcount_accounts` (Samsung). Termination notices count as announced, even if some workers later transfer (Amazon).
- `shutdown` requires the whole company to close. Closing a product or most operations does not qualify (Billion Hearts, GoHealth).
- A company that says it could not build a sustainable business states a viability constraint, so `financial_distress` applies.
- An outlet's reading that AI explains a cut can support an AI reason as `reported_inference` when it interprets a reason the company gave for that cut, even if the company does not name AI (Vanta). A general remark by the outlet is not enough.

## Uniform review fields (version 2, 2026-12-25)

Present in all 491 records.

- `review.closure`: `complete` (company statement read or quoted verbatim, and an independent report read), `partial`, `insufficient`. `primary_source` and `independent_source` give the state of each. `closure_reported_by_coder` keeps the coder's own judgment before the common rule was applied.
- `review.sources_consulted`: every page tried, with type, publication date, access date and result. `review.searches`: exact queries. `review.limits`: what could not be checked. `review.sought`: whether headcount, reasons, denials and functions were found after searching.
- `review.days_from_event_to_review`: days between the event and December 25, 2026.
- `headcount`: `type`, `coverage`, `precision`, `attribution`, source, quote and `alternatives`. Caps ("fewer than N"), ranges and net figures stay in `alternatives` and `laid_off` is null.
- `cause_details.*`: adds `quote`, `published` (publication date of the source, null if unknown) and `evidence_basis`: `page_read`, `page_partial`, `search_text_only` or `tracker_label`. `other_attributions` lists further attributions of the same reason.
- `tracker_label`: Layoffs.fyi's AI label in the December 23 snapshot, or null when the event is not in it. The attribution `tracker_only` marks an `ai_transition` supported by nothing else.
- `unresolved`: items no readable page could settle, with the version that recorded them.
- `headcount_scope` is now derived from `headcount.type` for announcements. `headcount_accounts` and `related_records` come from version 1 and were not collected uniformly.

`explanation_review`, `generic_review`, `tracker_review`, `consistency_review` and `evidence_followup` exist only in version 1.

`review.updated` and `review.update_reason` appear only in records changed after the uniform review. `review.date` keeps the date of that review. Searches repeated in an update carry its date in their `id`.
