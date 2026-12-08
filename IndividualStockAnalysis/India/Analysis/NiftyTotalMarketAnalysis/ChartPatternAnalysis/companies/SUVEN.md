# SUVEN — SUVEN LIFE SCIENCES LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-07-03 over the pivot ₹305.50 on volume +458.9% vs normal; last close ₹296.35, -3.0% from the pivot (the same base also meets the high tight flag rules).** Does not qualify — fails clear uptrend, short advance, market new lows.

![weekly chart with the general market](../charts/SUVEN.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 599). Its size segment is the Nifty Microcap 250. Over the last year: the stock +71.8%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹296.35 | ₹403.35 | ₹124.11 | 26.5% | ₹278.39 | ₹304.05 | 606,023 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-05-18 | ₹252.57 |
| top +20% | 2026-05-19 | ₹276.00 |
| 2nd base low | 2026-06-08 | ₹230.60 |
| Pivot | 2026-07-02 | ₹305.50 |
| Breakout | 2026-07-03 | ₹327.60 |
| Last close | 2026-12-07 | ₹296.35 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2025-09-22): the left peak is 21.4% under the year's high ₹299.99 (2025-07-15) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2025-09-22): up 129.9% from ₹102.50 (2025-02-28) to ₹235.67 (2025-09-22) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 6.3%; the stock's usual weekly range 10.5%); ranges 11.0%, 26.5%, 16.1%, 8.5%, 9.2%, 21.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-06-12) traded 63.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-05-22, 2026-07-03); 1 such down week(s) (2026-06-05) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a saucer with handle broke out on 2026-05-18 over ₹229.69 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +20.2% over that pivot, to ₹276.00 on 2026-05-19 | ❌ **fail** |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹230.60 is 0.4% above the first base's pivot ₹229.69 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 31 sessions (6.2 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-07-03 the stock closed at a 52-week high; the Nifty 500 stood 3.3% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +458.9% against the 50-day average on 2026-07-03 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹327.60, +7.2% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Saucer with handle | 2025-09-22 | Breakout on 2026-05-18 over the pivot ₹229.69 on volume +3015.6% vs normal; last close ₹296.35, +29.0% from the pivot | no | clear uptrend, saucer shallow, vs market |
| Base on top of base | 2026-04-20 | Breakout on 2026-05-18 over the pivot ₹229.69 on volume +3015.6% vs normal; last close ₹296.35, +29.0% from the pivot | no | clear uptrend, short advance, second length, market new lows |
| Double bottom | 2025-12-15 | Breakout on 2026-04-09 over the pivot ₹176.02 on volume +56.1% vs normal; last close ₹296.35, +68.4% from the pivot | no | clear uptrend |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
