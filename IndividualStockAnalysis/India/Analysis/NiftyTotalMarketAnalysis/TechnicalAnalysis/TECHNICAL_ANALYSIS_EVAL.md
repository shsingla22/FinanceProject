# Technical analysis — evaluation (2026-12-12)

Checks of the run of 2026-12-12 (prices to 2026-12-08) against things its own code did not decide: the two skills' own scans, the filings, and the arithmetic worked a second time by separate code. A hard check that fails ends with exit code 1.

| Check | What | Result |
|---|---|---|
| T1 coverage | a record, a page and a chart for each of the 1,254 companies | ✅ pass — 1,254 records, 1,254 charts |
| T2 chart patterns | the run's patterns = the ChartPattern skill's last scan | ✅ pass — 7,094 patterns of 1,254 companies compared |
| T3 earnings | the run's earnings verdicts = the EarningsGrowth skill's last scan | ✅ pass — 1,254 companies compared, 27 qualify |
| T4 result dates | each result inside the price history, and how it is dated | 11,590 results: 8,698 results filing, 2,814 board meeting outcome, 67 estimated, 11 board meeting date; 0 outside 1–120 days of the quarter's end, 0 out of order; a named filing and a board meeting's outcome fall on the same day in 9,142 of 9,211 quarters that have both (99.3%) (info) |
| T5 no look-ahead | each pattern is read against earnings announced by its breakout | ✅ pass — 7,094 patterns checked |
| T6 today's view | the earnings as known today = the EarningsGrowth skill's record | ✅ pass — 1,254 companies compared |
| T7 reactions | the price's move on each result, worked again | ✅ pass — 11,511 results re-worked |
| T8 the report | the report's counts and `_technical.csv` = a recount of the records | ✅ pass — 2 qualify on both |
| T9 the two closer looks | sections 3 and 4 list the right companies; the volume a breakout needs, worked again | ✅ pass — 324 breaking out, 27 whose earnings qualify, 77 one rule short; 1,254 volumes re-worked |
| T10 the P/E and the market's low | the P/E on each pattern's day and each stock's change since the market's low, worked again | ✅ pass — 7,094 patterns and 1,109 stocks re-worked |
| T11 ratings | each rating added up again from its parts, its measures scored again, the grades recounted | ✅ pass — 1,254 companies rated: A+ 24, A 104, B+ 139, B 217, C 399, D 303, E 68 |

## T1 — gaps

- none

## T2 — patterns that differ from the ChartPattern skill's scan

- none

## T3 — earnings that differ from the EarningsGrowth skill's scan

- none

## T4 — result dates

Companies with a result inside their price history placed by estimate (16) — NSE's feeds hold no results filing for these quarters (companies that file with BSE only, or quarters before the company's listing):

- ABBOTINDIA, AVL, BAYERCROP, BCG, BETA, EUREKAFORB, FREDUN, JSLL, LLOYDSENT, MCX, NPST, PICCADIL, PROTEAN, SHUKRAMED, SPECTRUM, WAAREERTL

Announcements dated outside 1–120 days after the quarter's end:

- none

Announcements dated before the previous quarter's (a company that filed two quarters together shares one day, which is in order):

- none

## T5 — patterns read against a result not yet announced

- none

## T6 — today's view against the EarningsGrowth record

- none

Not compared — a quarter is on file whose announcement is dated after the last day of prices (0): none.

## T7 — reactions that do not re-work

- none

## T8 — the report against the records

- none

## T9 — the two closer looks against the records and the price files

- none

## T10 — the P/E on a pattern's day and the change since the market's low, worked again

- none

## T11 — ratings that do not add up

- none
