# BBOX — Black Box Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-12-07 over the pivot ₹983.35 on volume +936.8% vs normal; last close ₹1,046.65, +6.4% from the pivot (the same base also meets the flat base rules).** Does not qualify — fails clear uptrend, market new lows.

![weekly chart with the general market](../charts/BBOX.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +93.7%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,046.65 | ₹1,103.00 | ₹444.30 | 5.1% | ₹885.63 | ₹872.32 | 1,404,215 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-10-07 | ₹884.85 |
| top +11% | 2026-10-14 | ₹952.00 |
| 2nd base low | 2026-10-26 | ₹769.55 |
| Pivot | 2026-12-02 | ₹983.35 |
| Breakout | 2026-12-07 | ₹1,046.65 |
| Last close | 2026-12-07 | ₹1,046.65 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-08-13): the left peak is 23.6% under the year's high ₹1,103.00 (2026-06-05) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-08-13): up 93.7% from ₹435.05 (2025-09-05) to ₹842.50 (2026-08-13) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 5.9%; the stock's usual weekly range 9.8%); ranges 7.3%, 12.1%, 15.4%, 7.1%, 7.5%, 13.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 54.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-09, 2026-11-13); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-10-07 over ₹854.60 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +11.4% over that pivot, to ₹952.00 on 2026-10-14 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹769.55 is 10.0% under the first base's pivot ₹854.60 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 36 sessions (7.2 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 1 new three-month low(s) during the second base (the last on 2026-10-23) | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-12-07 the stock did not close at a 52-week high; the Nifty 500 stood 0.6% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +936.8% against the 50-day average on 2026-12-07 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,046.65, +6.4% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-09-21 | Breakout on 2026-10-07 over the pivot ₹854.60 on volume +312.7% vs normal; last close ₹1,046.65, +22.5% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, second length |
| Double bottom | 2026-08-13 | Breakout on 2026-09-21 over the pivot ₹805.90 on volume +151.6% vs normal; last close ₹1,046.65, +29.9% from the pivot | no | clear uptrend, vs market, base length, second bottom |
| Double bottom | 2025-10-07 | Breakout on 2026-02-11 over the pivot ₹579.95 on volume +91.8% vs normal; last close ₹1,046.65, +80.5% from the pivot | no | clear uptrend, vs market |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
