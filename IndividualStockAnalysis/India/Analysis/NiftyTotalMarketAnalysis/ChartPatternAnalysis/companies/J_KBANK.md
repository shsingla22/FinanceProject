# J&KBANK — Jammu & Kashmir Bank Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-07-10 over the pivot ₹171.00 on volume +378.1% vs normal; last close ₹145.84, -14.7% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules).** Does not qualify — fails second length, market new lows.

![weekly chart with the general market](../charts/J_KBANK.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +36.1%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹145.84 | ₹201.75 | ₹97.35 | 27.7% | ₹137.71 | ₹149.84 | 3,948,280 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-06-03 | ₹148.65 |
| top +13% | 2026-06-15 | ₹163.49 |
| 2nd base low | 2026-07-01 | ₹150.68 |
| Pivot | 2026-07-08 | ₹171.00 |
| Breakout | 2026-07-10 | ₹192.65 |
| Last close | 2026-12-07 | ₹145.84 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-05-07): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-05-07): up 66.1% from ₹87.30 (2025-05-09) to ₹145.00 (2026-05-07) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 3.5%; the stock's usual weekly range 5.8%); ranges 5.8%, 5.3%, 9.6%, 20.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-03) traded 101.8% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-07-10); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-06-03 over ₹145.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +12.8% over that pivot, to ₹163.49 on 2026-06-15 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹150.68 is 3.9% above the first base's pivot ₹145.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 18 sessions (3.6 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-07-10 the stock closed at a 52-week high; the Nifty 500 stood 3.1% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +378.1% against the 50-day average on 2026-07-10 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹192.65, +12.7% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-05-07 | Breakout on 2026-06-03 over the pivot ₹145.00 on volume +155.7% vs normal; last close ₹145.84, +0.6% from the pivot | no | flat length |
| Base on top of base | 2026-04-16 | Breakout on 2026-05-07 over the pivot ₹138.64 on volume +78.7% vs normal; last close ₹145.84, +5.2% from the pivot | no | second length, market new lows |
| Base on top of base | 2026-03-12 | Breakout on 2026-04-16 over the pivot ₹129.70 on volume +14.4% vs normal; last close ₹145.84, +12.4% from the pivot (the same base also meets the flat base rules) | no | prior uptrend, short advance, breakout volume |
| Cup with handle | 2026-03-12 | Breakout on 2026-04-08 over the pivot ₹119.70 on volume -19.3% vs normal; last close ₹145.84, +21.8% from the pivot | no | vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge, breakout volume |
| Double bottom | 2025-07-01 | Breakout on 2026-02-24 over the pivot ₹110.00 on volume +1008.4% vs normal; last close ₹145.84, +32.6% from the pivot | no | vs market, base length, second bottom, handle length, upper half, above 10wk |
| Base on top of base | 2026-01-22 | Breakout on 2026-02-24 over the pivot ₹109.80 on volume +1008.4% vs normal; last close ₹145.84, +32.8% from the pivot (the same base also meets the flat base rules) | no | prior uptrend |
| Cup with handle | 2026-01-22 | Breakout on 2026-02-23 over the pivot ₹106.53 on volume +92.8% vs normal; last close ₹145.84, +36.9% from the pivot | no | prior uptrend, depth, vs market, rounded, base length, upper half, above 10wk, no wedge |
| Double bottom | 2026-01-22 | Breakout on 2026-02-23 over the pivot ₹106.53 on volume +92.8% vs normal; last close ₹145.84, +36.9% from the pivot | no | prior uptrend, depth, vs market, base length, second bottom |
| Cup with handle | 2025-10-23 | Breakout on 2026-01-22 over the pivot ₹106.15 on volume +333.6% vs normal; last close ₹145.84, +37.4% from the pivot | no | prior uptrend, depth, vs market, rounded, upper half, above 10wk |
| Double bottom | 2025-10-23 | Breakout on 2026-01-22 over the pivot ₹106.15 on volume +333.6% vs normal; last close ₹145.84, +37.4% from the pivot | no | prior uptrend, depth, vs market, second bottom |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
