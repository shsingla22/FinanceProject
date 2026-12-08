# JGCHEM — J.G.CHEMICALS LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-08-05 over the pivot ₹527.00 on volume +825.4% vs normal; last close ₹506.65, -3.9% from the pivot.** Does not qualify — fails clear uptrend, second length, market new lows.

![weekly chart with the general market](../charts/JGCHEM.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,103). It ranks 1,103 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +27.4%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹506.65 | ₹694.90 | ₹298.40 | 27.1% | ₹564.98 | ₹532.61 | 319,561 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-07-10 | ₹456.35 |
| top +11% | 2026-07-20 | ₹505.00 |
| 2nd base low | 2026-07-24 | ₹467.40 |
| Pivot | 2026-07-28 | ₹527.00 |
| Breakout | 2026-08-05 | ₹548.25 |
| Last close | 2026-12-07 | ₹506.65 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-05-29): the left peak is 18.7% under the year's high ₹558.00 (2025-07-21) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-05-29): up 52.0% from ₹298.40 (2026-01-27) to ₹453.70 (2026-05-29) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 5.4%; the stock's usual weekly range 9.1%); ranges 15.3%, 7.9%, 11.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-24) traded 174.3% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-07-24, 2026-08-07); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-07-10 over ₹455.20 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +10.9% over that pivot, to ₹505.00 on 2026-07-20 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹467.40 is 2.7% above the first base's pivot ₹455.20 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 12 sessions (2.4 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-08-05 the stock closed at a 52-week high; the Nifty 500 stood 1.5% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +825.4% against the 50-day average on 2026-08-05 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹548.25, +4.0% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-05-29 | Breakout on 2026-07-10 over the pivot ₹455.20 on volume +73.0% vs normal; last close ₹506.65, +11.3% from the pivot | no | clear uptrend, depth, vs market, rounded, base length, upper half, above 10wk, no wedge |
| Base on top of base | 2026-05-29 | Breakout on 2026-07-10 over the pivot ₹455.20 on volume +73.0% vs normal; last close ₹506.65, +11.3% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, market new lows |
| Base on top of base | 2026-05-06 | Breakout on 2026-05-29 over the pivot ₹429.35 on volume +786.2% vs normal; last close ₹506.65, +18.0% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, second length, market new lows |
| Cup with handle | 2026-02-12 | Breakout on 2026-05-06 over the pivot ₹417.60 on volume +58.3% vs normal; last close ₹506.65, +21.3% from the pivot | no | clear uptrend, base length, shakeout |
| Double bottom | 2025-10-24 | Breakout on 2026-05-06 over the pivot ₹417.60 on volume +58.3% vs normal; last close ₹506.65, +21.3% from the pivot | no | clear uptrend, vs market, base length, second bottom, shakeout |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
