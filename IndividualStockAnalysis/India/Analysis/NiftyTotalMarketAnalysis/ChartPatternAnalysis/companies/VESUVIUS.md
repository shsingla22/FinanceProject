# VESUVIUS — VESUVIUS INDIA LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-02-20 over the pivot ₹537.00 on volume +20633.1% vs normal; last close ₹359.55, -33.0% from the pivot — since fallen below the base's last low.** Does not qualify — fails clear uptrend, on top.

![weekly chart with the general market](../charts/VESUVIUS.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 657). Its size segment is the Nifty Microcap 250. Over the last year: the stock -25.2%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹359.55 | ₹607.90 | ₹338.00 | 40.8% | ₹378.88 | ₹421.78 | 879,290 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2025-11-03 | ₹503.55 |
| top +7% | 2025-11-03 | ₹535.00 |
| 2nd base low | 2026-01-21 | ₹436.65 |
| Pivot | 2026-02-10 | ₹537.00 |
| Breakout | 2026-02-20 | ₹556.55 |
| Last close | 2026-12-07 | ₹359.55 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2025-09-19): the left peak is 15.6% under the year's high ₹646.00 (2025-06-10) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2025-09-19): up 53.0% from ₹356.13 (2025-02-19) to ₹545.00 (2025-09-19) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.8%; the stock's usual weekly range 6.3%); ranges 4.7%, 6.1%, 15.0%, 11.9%, 8.9%, 21.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2025-12-19) traded 65.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-02-20); 1 such down week(s) (2026-02-13) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2025-11-03 over ₹498.30 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +7.4% over that pivot, to ₹535.00 on 2025-11-03 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹436.65 is 12.4% under the first base's pivot ₹498.30 | ❌ **fail** |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 76 sessions (15.2 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 5 new three-month low(s) during the second base (the last on 2026-02-01) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-02-20 the stock did not close at a 52-week high; the Nifty 500 stood 2.9% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +20633.1% against the 50-day average on 2026-02-20 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹556.55, +3.6% over the pivot, in the lower half of the day's range | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2025-11-03 | Breakout on 2026-02-10 over the pivot ₹520.00 on volume +455.5% vs normal; last close ₹359.55, -30.9% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, rounded, shakeout, upper half, above 10wk, no wedge, handle drop |
| Double bottom | 2025-11-03 | Breakout on 2026-01-30 over the pivot ₹491.85 on volume +1.6% vs normal; last close ₹359.55, -26.9% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, upper half, above 10wk, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
