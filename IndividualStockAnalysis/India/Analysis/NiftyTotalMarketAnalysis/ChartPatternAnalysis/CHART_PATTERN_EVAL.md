# Chart patterns — evaluation

*The scan of 2026-12-11 and the price store behind it.*

| Check | Result |
|---|---|
| E1 Coverage | 1254 companies; 604 trading days (2024-07-08 → 2026-12-11); 208 listed after the first day; 4 with a suspension or no-trade stretch; 6 with gaps |
| E2 NSE vs BSE closes | 681,660 of 686,742 same-day pairs within 1% (99.26%); 146 more than 5% apart |
| E3 Corporate actions | 190 in NSE's files or read from the price; 186 applied, 184 borne out by the ex-date's price; 22 demergers at the market's own ratio; 8 read from the price; 4 set aside; 0 large overnight moves with no action |
| E4 Second source (Yahoo, fetched to 2026-10-01) | 1238 of 1239 companies' adjusted closes within 1% of it (median of the common days; Yahoo does not adjust for demergers or for actions after it was fetched, so those are taken out first); 1 differ |
| E5 No lookahead | 5580 of 5580 breakouts, every pattern, found forming with the same start and pivot on the bars of the day before (double bottom 1605/1605; flat base 1049/1049; base on base 1499/1499; ascending base 225/225; cup with handle 1032/1032; saucer with handle 109/109; high tight flag 61/61) |

**Hard failures:** none.

## E6 — what the breakouts of the year did afterwards

Every breakout of the year at least a month old, by pattern and by whether it passes every core rule. Descriptive only — a year of one market is a small sample.

| Pattern · breakouts | Count | Median last close vs pivot | Above the pivot today | Rose 20%+ above it | Fell 8%+ below it |
|---|---:|---:|---:|---:|---:|
| Ascending base · fails one core rule | 4 | +16.4% | 75.0% | 50.0% | 50.0% |
| Ascending base · fails two or more | 211 | +1.0% | 52.6% | 52.6% | 63.0% |
| Base on top of base · fails one core rule | 159 | +5.8% | 61.0% | 49.1% | 56.0% |
| Base on top of base · fails two or more | 1169 | -0.2% | 49.6% | 44.9% | 65.0% |
| Base on top of base · qualifies | 52 | +11.2% | 73.1% | 44.2% | 51.9% |
| Cup with handle · fails one core rule | 5 | +4.8% | 60.0% | 60.0% | 60.0% |
| Cup with handle · fails two or more | 913 | +1.3% | 52.8% | 48.0% | 65.1% |
| Cup with handle · qualifies | 2 | -2.5% | 50.0% | 50.0% | 50.0% |
| Double bottom · fails one core rule | 19 | +1.4% | 52.6% | 57.9% | 42.1% |
| Double bottom · fails two or more | 1478 | +0.4% | 50.9% | 48.3% | 62.6% |
| Flat base · fails one core rule | 115 | +3.4% | 58.3% | 50.4% | 60.0% |
| Flat base · fails two or more | 801 | +0.6% | 51.4% | 51.7% | 62.7% |
| Flat base · qualifies | 33 | +7.0% | 63.6% | 54.5% | 48.5% |
| High tight flag · fails one core rule | 22 | +5.9% | 59.1% | 63.6% | 59.1% |
| High tight flag · fails two or more | 34 | -4.4% | 41.2% | 47.1% | 64.7% |
| High tight flag · qualifies | 3 | +2.3% | 66.7% | 100.0% | 66.7% |
| Saucer with handle · fails one core rule | 1 | -3.4% | 0.0% | 0.0% | 100.0% |
| Saucer with handle · fails two or more | 102 | -2.6% | 48.0% | 47.1% | 59.8% |

## E3 — corporate actions

**Read from the price (NSE's file silent; BSE showed the same move):** AVL 2024-08-27 x0.1; MOTISONS 2024-11-08 x0.1; RPEL 2024-11-29 x0.5; SHRIRAMFIN 2025-01-10 x0.2; AGIIL 2025-02-07 x0.5; SHUKRAMED 2025-03-21 x0.1; BCG 2025-07-14 x2.0; GENESYS 2026-08-06 x0.666667

**Demergers, applied at the ex-date's open over the last close (NSE states no ratio):** RAYMOND 2024-07-11 DEMERGER; AJMERA 2024-08-02 DEMERGER; CCAVENUE 2024-09-11 DEMERGER; STAR 2024-12-06 DEMERGER; ITC 2025-01-06 DEMERGER; SIEMENS 2025-04-07 DEMERGER; QUESS 2025-04-15 DEMERGER; STLTECH 2025-04-24 DEMERGER; RAYMOND 2025-05-14 DEMERGER; ABFRL 2025-05-22 DEMERGER; DBREALTY 2025-07-18 DEMERGER; TMPV 2025-10-14 DEMERGER; SKFINDIA 2025-10-15 DEMERGER; HINDUNILVR 2025-12-05 DEMERGER; GENUSPOWER 2026-02-06 DEMERGER; VEDL 2026-04-30 DEMERGER; GUJENERGY 2026-07-02 DEMERGER; TRIVENI 2026-07-22 DEMERGER; INOXGREEN 2026-07-31 DEMERGER; INDIAGLYCO 2026-09-02 DEMERGER; HEGAM 2026-09-07 DEMERGER; VERANDA 2026-10-06 DEMERGER

**Set aside:** VSTIND 2024-08-30 BONUS 10:1 — NOT APPLIED: the price did not move — a superseded ex-date; POWERMECH 2024-09-27 BONUS 1:1 — NOT APPLIED: the price did not move — a superseded ex-date; AJMERA 2026-01-16 FVSPLT FRM RS 10 TO RS 2 (stated ex-date 2026-01-15; first trade after it) — NOT APPLIED: the price did not move — a superseded ex-date; BOSCHLTD 2026-12-23 FVSPLT FRM RS 10 TO RS 2 — ex-date after the last day on file

**Large overnight moves (beyond 0.65x / 1.5x) with no action:** none.

## E4 — companies whose adjusted closes differ from the second source

Yahoo restates earlier prices for later splits as it learns of them; a difference usually means a split Yahoo had not applied when it was fetched, or one this store does not know.

| Company | Median gap | Days compared | Reviewed |
|---|---:|---:|---|
| GENESYS | 50.0% | 246 | Read 2026-12-08: NSE and BSE both open about two-thirds lower on 6 Aug 2026 (a 2-for-3 ratio, read from the price; NSE's file is silent) and trade normally after. Yahoo's own closes show the same step from late July on, but its older rows were fetched before it applied it — a stitched second source, not an error here. |

## E1 — suspensions and stretches with no trades (one or two unbroken runs of days, not lost data)

- CCAVENUE: 4 sessions in 1 run(s), 2026-10-13 → 2026-10-16
- KICL: 7 sessions in 1 run(s), 2026-10-30 → 2026-11-08
- NSIL: 2 sessions in 1 run(s), 2026-10-30 → 2026-11-02
- PILANIINVS: 3 sessions in 2 run(s), 2024-10-28 → 2026-11-02

## E1 — gaps

- EMBDL: 12 trading days missing between 2024-07-08 and 2026-12-11 — *reviewed:* Read 2026-12-07: from 10 April to 5 May 2026 the stock traded once a week (Mondays 13, 20, 27 April and 4 May) — the exchange's weekly call-auction surveillance; the other days had no trades, not lost data.
- BCG: 227 trading days missing between 2024-07-08 and 2026-12-11 — *reviewed:* Read 2026-12-08: the missing days fall in weeks it traded exactly once (98 of 227) or not at all (27 weeks) — NSE's weekly call-auction surveillance and a no-trade stretch, not lost data.
- IBULLSLTD: 57 trading days missing between 2024-07-08 and 2026-12-11 — *reviewed:* Read 2026-12-08: 53 of the 57 missing days fall in weeks it traded exactly once (Dec 2024 → Dec 2025) — NSE's weekly call-auction surveillance, not lost data.
- RELINFRA: 79 trading days missing between 2024-07-08 and 2026-12-11 — *reviewed:* Read 2026-12-08: 71 of the 79 missing days fall in weeks it traded exactly once (Jan → Jul 2026) — NSE's weekly call-auction surveillance, not lost data.
- SWANDEF: 188 trading days missing between 2025-01-21 and 2026-12-11 — *reviewed:* Read 2026-12-08: relisted 21 Jan 2025 in the BE series; 168 of the 188 missing days fall in weeks it traded exactly once (Feb 2025 → Feb 2026) — weekly call-auction surveillance, not lost data.
- UEL: 259 trading days missing between 2024-07-08 and 2026-12-11 — *reviewed:* Read 2026-12-08: 231 of the 259 missing days fall in weeks it traded exactly once (Jul 2024 → Jan 2026) — NSE's weekly call-auction surveillance, not lost data.
