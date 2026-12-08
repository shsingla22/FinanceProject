# MMFL — MM FORGINGS LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-08-06 over the pivot ₹576.00 on volume +321.1% vs normal; last close ₹682.05, +18.4% from the pivot.** Does not qualify — fails second length, market new lows.

![weekly chart with the general market](../charts/MMFL.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,018). It ranks 1,018 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +109.2%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹682.05 | ₹703.00 | ₹323.05 | 3.0% | ₹603.28 | ₹566.93 | 265,525 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-07-21 | ₹555.75 |
| top +4% | 2026-07-21 | ₹559.00 |
| 2nd base low | 2026-07-30 | ₹532.50 |
| Pivot | 2026-08-05 | ₹576.00 |
| Breakout | 2026-08-06 | ₹603.55 |
| Last close | 2026-12-07 | ₹682.05 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-04-22): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-04-22): up 82.9% from ₹288.10 (2025-10-21) to ₹526.95 (2026-04-22) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 4.9%; the stock's usual weekly range 8.1%); ranges 8.9%, 5.9%, 15.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-31) traded 36.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-08-07); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-07-21 over ₹538.40 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +3.8% over that pivot, to ₹559.00 on 2026-07-21 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹532.50 is 1.1% under the first base's pivot ₹538.40 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 12 sessions (2.4 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-08-06 the stock closed at a 52-week high; the Nifty 500 stood 1.5% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +321.1% against the 50-day average on 2026-08-06 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹603.55, +4.8% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-04-22 | Breakout on 2026-07-21 over the pivot ₹538.40 on volume +67.2% vs normal; last close ₹682.05, +26.7% from the pivot | no | flat depth |
| Base on top of base | 2026-06-15 | Breakout on 2026-07-02 over the pivot ₹481.90 on volume +831.2% vs normal; last close ₹682.05, +41.5% from the pivot | no | second length, market new lows |
| Double bottom | 2026-04-22 | Breakout on 2026-06-15 over the pivot ₹462.90 on volume +79.8% vs normal; last close ₹682.05, +47.3% from the pivot | no | vs market, base length, upper half, above 10wk |
| Flat base | 2026-01-05 | Breakout on 2026-02-03 over the pivot ₹439.20 on volume +14.8% vs normal; last close ₹682.05, +55.3% from the pivot | no | clear uptrend, flat length, flat depth, breakout volume |
| Base on top of base | 2025-12-17 | Breakout on 2026-01-02 over the pivot ₹384.95 on volume +331.4% vs normal; last close ₹682.05, +77.2% from the pivot | no | clear uptrend, prior uptrend, second length, market new lows |
| Base on top of base | 2025-12-02 | Breakout on 2025-12-17 over the pivot ₹367.95 on volume +189.0% vs normal; last close ₹682.05, +85.4% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, second length, market new lows |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
