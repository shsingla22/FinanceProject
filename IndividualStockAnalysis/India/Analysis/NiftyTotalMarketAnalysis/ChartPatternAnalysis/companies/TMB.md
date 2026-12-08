# TMB — Tamilnad Mercantile Bank Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-01-29 over the pivot ₹580.75 on volume +305.4% vs normal; last close ₹760.80, +31.0% from the pivot (the same base also meets the flat base rules).** Qualifies — every core rule passes.

![weekly chart with the general market](../charts/TMB.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +42.2%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹760.80 | ₹954.20 | ₹491.50 | 20.3% | ₹832.32 | ₹824.71 | 191,204 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2025-12-01 | ₹535.20 |
| top +6% | 2025-12-01 | ₹557.00 |
| 2nd base low | 2025-12-12 | ₹491.50 |
| Pivot | 2026-01-23 | ₹580.75 |
| Breakout | 2026-01-29 | ₹606.45 |
| Last close | 2026-12-07 | ₹760.80 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2025-11-10): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2025-11-10): up 31.4% from ₹401.00 (2025-04-07) to ₹527.00 (2025-11-10) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 2.6%; the stock's usual weekly range 4.3%); ranges 3.4%, 6.9%, 8.2%, 2.7%, 8.7%, 12.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2025-12-26) traded 33.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2025-12-05, 2026-01-09, 2026-02-01); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2025-12-01 over ₹527.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +5.7% over that pivot, to ₹557.00 on 2025-12-01 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹491.50 is 6.7% under the first base's pivot ₹527.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 40 sessions (8.0 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 4 new three-month low(s) during the second base (the last on 2026-01-23) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-01-29 the stock closed at a 52-week high; the Nifty 500 stood 4.0% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +305.4% against the 50-day average on 2026-01-29 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹606.45, +4.4% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-07-27 | Breakout on 2026-08-31 over the pivot ₹917.00 on volume +87.2% vs normal; last close ₹760.80, -17.0% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | market new lows |
| Double bottom | 2026-07-27 | Breakout on 2026-08-26 over the pivot ₹895.65 on volume -49.0% vs normal; last close ₹760.80, -15.1% from the pivot | no | depth, vs market, base length, breakout volume |
| Base on top of base | 2026-04-28 | Breakout on 2026-07-10 over the pivot ₹799.40 on volume -15.5% vs normal; last close ₹760.80, -4.8% from the pivot (the same base also meets the flat base rules) | no | market new lows, breakout volume |
| Base on top of base | 2026-02-10 | Breakout on 2026-04-28 over the pivot ₹725.00 on volume +871.4% vs normal; last close ₹760.80, +4.9% from the pivot | no | short advance |
| Cup with handle | 2026-02-23 | Breakout on 2026-04-27 over the pivot ₹693.95 on volume +2272.3% vs normal; last close ₹760.80, +9.6% from the pivot | no | base length, upper half, above 10wk |
| Double bottom | 2026-02-23 | Breakout on 2026-04-08 over the pivot ₹650.50 on volume +7.5% vs normal; last close ₹760.80, +17.0% from the pivot | no | base length, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
