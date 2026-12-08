# INDIGO — InterGlobe Aviation Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-11-11 over the pivot ₹5,508.00 on volume +236.4% vs normal; last close ₹5,580.00, +1.3% from the pivot (the same base also meets the flat base rules).** Does not qualify — fails clear uptrend, prior uptrend.

![weekly chart with the general market](../charts/INDIGO.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock -3.7%, Nifty 500 +1.3%, Nifty 100 +0.3%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹5,580.00 | ₹5,916.50 | ₹3,895.20 | 5.7% | ₹5,234.18 | ₹5,088.33 | 851,194 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-06-15 | ₹4,880.40 |
| top +15% | 2026-06-25 | ₹5,464.90 |
| 2nd base low | 2026-10-23 | ₹4,464.40 |
| Pivot | 2026-08-05 | ₹5,508.00 |
| Breakout | 2026-11-11 | ₹5,665.00 |
| Last close | 2026-12-07 | ₹5,580.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-02-11): the left peak is 18.9% under the year's high ₹6,232.50 (2025-08-18) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-02-11): up 21.6% from ₹4,157.85 (2025-02-17) to ₹5,056.00 (2026-02-11) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.1%; the stock's usual weekly range 5.2%); ranges 5.9%, 6.0%, 6.2%, 8.0%, 11.4%, 5.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 53.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-06-25, 2026-11-08); 1 such down week(s) (2026-10-09) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-06-15 over ₹4,748.30 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +15.1% over that pivot, to ₹5,464.90 on 2026-06-25 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹4,464.40 is 6.0% under the first base's pivot ₹4,748.30 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 95 sessions (19.0 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 8 new three-month low(s) during the second base (the last on 2026-10-23) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-11-11 the stock did not close at a 52-week high; the Nifty 500 stood 1.3% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +236.4% against the 50-day average on 2026-11-11 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹5,665.00, +2.9% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-08-05 | Breakout on 2026-11-05 over the pivot ₹5,280.00 on volume +238.9% vs normal; last close ₹5,580.00, +5.7% from the pivot | no | clear uptrend, depth, vs market, second bottom |
| Double bottom | 2026-07-03 | Breakout on 2026-08-03 over the pivot ₹5,363.00 on volume -15.8% vs normal; last close ₹5,580.00, +4.0% from the pivot | no | clear uptrend, depth, vs market, base length, second bottom, breakout volume |
| Cup with handle | 2026-02-11 | Breakout on 2026-06-15 over the pivot ₹4,748.30 on volume +66.5% vs normal; last close ₹5,580.00, +17.5% from the pivot | no | clear uptrend, prior uptrend, handle length, upper half, above 10wk, no wedge, handle drop |
| Base on top of base | 2026-04-08 | Breakout on 2026-06-15 over the pivot ₹4,748.30 on volume +66.5% vs normal; last close ₹5,580.00, +17.5% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, market new lows |
| Double bottom | 2026-02-11 | Breakout on 2026-04-08 over the pivot ₹4,512.90 on volume +231.6% vs normal; last close ₹5,580.00, +23.6% from the pivot | no | clear uptrend, prior uptrend, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
