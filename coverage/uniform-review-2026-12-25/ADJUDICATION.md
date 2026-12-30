# Adjudication rules (2026-12-25)

Companion to PROTOCOL.md 1.2. Written while blind coding was still running (batches u01-u10 finished) and before any comparison between the new coding and the previous version. At this point the only results seen by half were effort counts, closure states and the number of reasons per record.

The coders reported wording they found unclear. These rules settle those points for the final layer. They apply to every record and do not mention its date. The blind coding is kept as delivered and is not rewritten.

## Points settled
1. First announced figure and date stay. Later revisions go in `alternatives`.
2. A count limited to one state, site or country can fill `laid_off` only when no company-wide figure exists, and `coverage` must say so.
3. A figure supplied by the tracker, or a supplied percentage, that no read source confirms is `tracker_only`. Any sourced figure replaces it.
4. Arithmetic made by a journalist is `press_reported` and `approximate`. We never do that arithmetic ourselves.
5. Closure of the whole company: `pct` is 1 by definition. The number of people stays null unless someone states it.
6. Figures net of transfers, vacancies or new roles go in `alternatives`. The net or annual total of a `period_total` record is never counted.
7. Several records for one announcement: one is `include` and carries the figure; the others are `part_of_another`.
8. Tranche of an earlier plan: `include` if that tranche was first communicated in 2026; `not_2026` if it had already been communicated before. A cut communicated to staff before 2026 and only disclosed in 2026 accounts is `not_2026`.
9. Voluntary programs are dated at launch.
10. Primary source `quoted_by_press` needs a verbatim quote, or the figures of a legal notice, in a report that was read. A paraphrase alone does not qualify, although the reason can still be `company_stated`.
11. An aggregator is not an independent report for closing a record.
12. Text seen only in search results is never shown as a quotation from the source. Each reason gets `evidence_basis`: `page_read`, `page_partial` or `search_text_only`. The adjudicator tries to support the last kind with a readable page.
13. A denial without an identifiable speaker is kept with speaker `unidentified`.
14. All pages were consulted on December 25, 2026, unless the record says otherwise.

Rules 10 and 11 are applied by script to every record, and closure is recomputed from them. Before and after are both reported.

## Deviations by coders
Extra searches and more than six new pages are kept, logged per record and counted per half. The number of `useful` results per search was counted differently by each coder and is not used in any comparison.

## Checks on the coding itself
- Quotes are matched against the text of the page that was read.
- Declared queries are matched against the queries each coder actually ran.
- Reasons supported only by search text are counted per half.

## Unsettled items (added 2026-12-25, after the first adjudication batch and before any count of outcomes)
An item no readable page can settle is not closed with either version. A reason stays out of the final reasons and is listed in the record as unresolved, with both versions, so results can be recomputed with it. A figure or percentage falls back to the tracker's number as `tracker_only`, or to null if there is none. A date falls back to the tracker's date. Functions and denials keep only what both versions share. The same applies to every record.
