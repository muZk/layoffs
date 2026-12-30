# Uniform review protocol, version 1.2 (2026-12-25)

Version 1.1 replaced a draft before any record was coded: each coder now starts from one link per event instead of all accumulated links.

One procedure for every 2026 record, whatever its date. Events: January 1 to December 21, 2026. Evidence consulted through December 25, 2026. The review does not extend the period covered.

## Safeguards
- Coders receive, for every event, the company, one starting link (the tracker's original), the tracker's original date and figure, and the dates of the company's other events. Links and corrections accumulated in earlier reviews are not given, because the two halves have different numbers of them. The four events absent from the tracker snapshot, and one more that shares its entry, start from their original link. They do not see earlier labels, notes, the review history, the tracker's AI label or the semester comparison.
- Batches mix both halves of the year in random order; keys do not reveal record IDs. The date is visible because it is needed to identify the event, so blinding is partial.
- Search wording is fixed. No query mentions AI or any other candidate reason.
- Same effort does not imply same results. "Unknown" is a valid result.

## Search effort, identical for every record
1. Open the starting link.
2. Run three searches (WebSearch, mode "standard"), with the company's usual name and the event month:
   - S1 `{company} layoffs {Month 2026}`
   - S2 `{company} CEO memo statement filing workforce reduction {Month 2026}`
   - S3 `{company} job cuts {Month 2026} reasons employees analysis`
   - S4 if no number of people is supported after S1-S3, also when a percentage is known and also for closures: `{company} {Month 2026} layoffs number of employees WARN notice`
   Add a country, place or unit word only when the name is ambiguous or the company has several events, and use the same word in every query. Run no other searches. Record the exact query.
3. Open the best candidates: first the company's own words (memo, blog, filing, legal notice), then independent reporting. Open at least two new pages when relevant ones exist, at most six. If no company page has been opened by then, try once the newsroom, blog or investor page most likely to carry the statement.
4. Stop when a primary source and one independent source have been read, or when the searches are done and six new pages have been tried.
Blocked, paywalled or dead pages: record the attempt and use other coverage. Never bypass a block. A search snippet alone is `partial` evidence.

## Is it a counted event?
`include`: a reduction first communicated in 2026, including employer-initiated voluntary programs. Otherwise: `part_of_another` (tranche, local share or revision of another listed 2026 event), `period_total` (annual, quarterly or net change overlapping other events), `no_layoff_reported`, `not_a_layoff`, `unconfirmed_plan` (undecided), `not_2026`. The closure of a whole company is included even if no source mentions staff; the closure of a product or unit without reported job losses is `no_layoff_reported`. A cut disclosed only in later financial reporting is included if no other listed event covers it. Date = when communicated to staff or authorities, else first report.

## Headcount
Never estimate. `laid_off` is null when nobody gives a number or the number mixes layoffs with relocations, vacancies or transfers (keep it in `alternatives`). Legal termination notices count as announced. Prefer the company or legal notice over press estimates, and the figure first announced over later revisions. `pct` is a share of the whole company only; a country or unit share goes in `alternatives`. "About", "nearly", "more than" and "up to" N: record N as `approximate`. "Fewer than" N and ranges: null, with the wording in `alternatives`.
- type: gross_reduction, planned_reduction, roles_affected, voluntary_departures, cumulative_multi_round, net_change, unknown
- coverage: company_wide, division_or_site, country_or_region, unknown
- precision: exact, approximate, range, unknown
- attribution: company_stated, official_notice, press_reported, worker_reported, tracker_only (only the supplied figure, nobody else confirms it), unknown

## Reasons
Record every reason that a source connects to THIS cut. Several may apply; there is no main reason and no quota. Facts beside the cut that nobody links to it go in `context`. So do guesses ("may", "could be"), general remarks about the sector or other companies, statements about an earlier round, and consequences for those who stay. A tranche may carry the reasons of its plan when a source ties it to that plan. No supported reason: empty list.

Concrete:
- cost_cutting: explicit lower cost, margin, profitability or savings objective
- organizational_consolidation: named layers removed, duplication, merged teams or sites. Fewer managers alone is not enough
- strategic_pivot: a named product, segment, model or project changed or stopped
- m_and_a: acquisition integration or duplicate roles linked to the cut
- financial_distress: stated financing, solvency or viability constraint. Weak results alone are context. "Could not build a sustainable business" qualifies
- demand_decline: lower demand or usage linked to the cut
- shutdown: the whole company closes
- unit_closure: a product, unit or site closes
- work_relocation: the work moves elsewhere
- market_exit: withdrawal from a customer market
- lost_contract, regulatory, ipo_prep: only if explicitly linked
- performance_cull: performance is the stated selection mechanism
- overhiring_correction: explicitly attributed to past excess hiring; growth alone is not enough
AI mechanisms:
- ai_substitution: AI performs or eliminates tasks of affected roles
- ai_productivity: smaller workforce linked to AI-enabled output or capacity
- ai_work_redesign: a NAMED change in roles, teams or workflows because of AI
- ai_investment_reallocation: money or people redirected from the cut toward AI products, roles or infrastructure
- ai_market_disruption: AI changed demand, distribution or viability of the product, linked to the cut
Generic, only when they add something the concrete reasons do not say:
- organizational_realignment, strategic_priorities, operational_efficiency, market_conditions
- ai_transition: the cut is linked to AI, without a specific mechanism
Do not derive two AI codes from one statement unless it names two mechanisms. An AI product, an "AI-first" slogan, or automation not described as AI is not an AI reason. Say so in `context` with kind `ai_link_not_established` when a source raises it.

Attribution, per reason:
- company_stated: company, executive or filing, even if quoted by a newspaper or paraphrased from a statement
- press_reported: the outlet attributes it to sources or documents
- worker_reported: employees or their posts
- reported_inference: the outlet's or an analyst's own reading of this cut
If company and press give different reasons, keep both. While reading, look in every record for a denial of any reason, by the company or a named source, and record it.

## Functions
Only occupations explicitly reported as cut, using the 12 keys: engineering, product_design, data, it_security, sales, marketing, support, people, corporate, operations, content, manufacturing. Business units go in `units`.

## Closing a record
Primary source status: `read` (the company's own page, filing or legal notice, or a full reproduction of it), `quoted_by_press` (its words are quoted verbatim in a report that was read), `blocked` (a company page exists and could not be read), `not_found`.
- complete: primary source `read` or `quoted_by_press`, and at least one independent report read in full. The same report can serve both purposes
- partial: only one of the two, or the key page was readable only in part
- insufficient: neither
Every record needs its searches, every page tried with its access date and result, and its limits. "Searched and not found" is recorded as such for the primary source, independent source, headcount, reasons, denials and functions. It is never left blank, so it cannot be confused with "not searched".

## Amendments
The protocol is frozen before coding. Any later change is appended here with its date and reason, and applied to every record, including those already coded.

## After blind coding
1. The new coding is compared field by field with the previous version.
2. The complete blind coding is kept as a separate layer, before any adjudication, so results can be computed from it alone.
3. Agreement closes the field. Disagreements go to an adjudicator who sees versions A and B in random order, without being told which is new, and must open the evidence, including links accumulated earlier. The log says whether such a link decided the case, and how often the earlier and the new version prevailed in each half.
4. The tracker's AI label comes from one snapshot of all 485 tracker events, taken on December 23, 2026. It is stored for every record in `tracker_label`, apart from the reasons. It is applied last and identically: "Yes" without any other source linking AI to the cut gives `ai_transition` with attribution `tracker_only`; "No" never removes a sourced reason. The only exception, in either half, is a source showing that the tracker describes a different event; it is documented in the record. Counts can be made with and without `tracker_only`.
5. Industry, stage and country are taken from the same snapshot for every record listed there.
6. A random sample of 72 records, 36 per half, drawn with a fixed seed before coding, is coded a second time by a different model that does not see the first coding. Agreement is reported per half for any AI reason, AI stated by the company, AI substitution, inclusion and headcount. Both codings are kept as they were before adjudication.
7. Every record is logged, also when nothing changes. Changes list field, before, after, reason and source. Inclusion changes are listed separately. Record IDs do not change.
8. Each reason keeps the publication date of its source, so results can be recomputed with evidence published within 30 days of the event.
9. A record whose search could not be finished stays `pending`. It is never closed with the earlier label.

- 2026-12-25, version 1.2, before any retained coding. Two pilot batches (u01, u02) showed that coders closed records differently (3 and 17 complete out of 25) because "primary source" did not cover company statements quoted by the press. Clarified: primary source status and closure, one direct attempt at the company's site, guesses and earlier rounds as context, capped figures, S4, closures without staff figures. Both pilot batches were set aside and coded again from scratch by new coders.
