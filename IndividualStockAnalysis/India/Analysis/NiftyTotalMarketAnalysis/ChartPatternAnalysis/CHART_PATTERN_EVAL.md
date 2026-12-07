# Chart patterns — evaluation

*The scan of 2026-12-07 and the price store behind it.*

| Check | Result |
|---|---|
| E1 Coverage | 752 companies; 600 trading days (2024-07-08 → 2026-12-07); 83 listed after the first day; 1 with a suspension or no-trade stretch; 1 with gaps |
| E2 NSE vs BSE closes | 430,130 of 431,347 same-day pairs within 1% (99.72%); 2 more than 5% apart |
| E3 Corporate actions | 116 in NSE's files or read from the price; 115 applied, 115 borne out by the ex-date's price; 18 demergers at the market's own ratio; 1 read from the price; 1 set aside; 0 large overnight moves with no action |
| E4 Second source (Yahoo, fetched to 2026-10-01) | 752 of 752 companies' adjusted closes within 1% of it (median of the common days; Yahoo does not adjust for demergers or for actions after it was fetched, so those are taken out first); 0 differ |
| E5 No lookahead | 719 of 719 breakouts found, handle forming with the same pivot, on the bars of the day before |

**Hard failures:** none.

## E6 — what the breakouts of the year did afterwards

Every cup-with-handle breakout of the year at least a month old, by how many of the document's core rules it passes. Descriptive only — a year of one market is a small sample.

| Breakouts | Count | Median last close vs pivot | Above the pivot today | Rose 20%+ above it | Fell 8%+ below it |
|---|---:|---:|---:|---:|---:|
| qualifies | 2 | +3.2% | 50.0% | 50.0% | 50.0% |
| fails one core rule | 9 | +1.0% | 66.7% | 44.4% | 55.6% |
| fails two or more | 625 | +0.8% | 51.2% | 40.6% | 66.2% |

## E3 — corporate actions

**Read from the price (NSE's file silent; BSE showed the same move):** SHRIRAMFIN 2025-01-10 x0.2

**Demergers, applied at the ex-date's open over the last close (NSE states no ratio):** RAYMOND 2024-07-11 DEMERGER; CCAVENUE 2024-09-11 DEMERGER; STAR 2024-12-06 DEMERGER; ITC 2025-01-06 DEMERGER; SIEMENS 2025-04-07 DEMERGER; QUESS 2025-04-15 DEMERGER; STLTECH 2025-04-24 DEMERGER; RAYMOND 2025-05-14 DEMERGER; ABFRL 2025-05-22 DEMERGER; DBREALTY 2025-07-18 DEMERGER; TMPV 2025-10-14 DEMERGER; SKFINDIA 2025-10-15 DEMERGER; HINDUNILVR 2025-12-05 DEMERGER; VEDL 2026-04-30 DEMERGER; TRIVENI 2026-07-22 DEMERGER; INOXGREEN 2026-07-31 DEMERGER; INDIAGLYCO 2026-09-02 DEMERGER; HEGAM 2026-09-07 DEMERGER

**Set aside:** POWERMECH 2024-09-27 BONUS 1:1 — NOT APPLIED: the price did not move — a superseded ex-date

**Large overnight moves (beyond 0.65x / 1.5x) with no action:** none.


## E1 — suspensions and stretches with no trades (one or two unbroken runs of days, not lost data)

- CCAVENUE: 4 sessions in 1 run(s), 2026-10-13 → 2026-10-16

## E1 — gaps

- EMBDL: 12 trading days missing between 2024-07-08 and 2026-12-07 — *reviewed:* Read 2026-12-07: from 10 April to 5 May 2026 the stock traded once a week (Mondays 13, 20, 27 April and 4 May) — the exchange's weekly call-auction surveillance; the other days had no trades, not lost data.
