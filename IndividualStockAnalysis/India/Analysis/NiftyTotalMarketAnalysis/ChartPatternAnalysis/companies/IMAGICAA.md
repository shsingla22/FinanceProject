# IMAGICAA — IMAGICAAWORLD ENT LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-08-27 over the pivot ₹52.97 on volume +2857.9% vs normal; last close ₹38.41, -27.5% from the pivot — since fallen below the base's last low (the same base also meets the base on top of base and flat base rules).** Does not qualify — fails clear uptrend, market new lows.

![weekly chart with the general market](../charts/IMAGICAA.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,021). It ranks 1,021 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -22.1%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹38.41 | ₹62.00 | ₹36.84 | 38.0% | ₹41.55 | ₹46.30 | 498,592 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-06-22 | ₹47.99 |
| top +12% | 2026-06-24 | ₹52.69 |
| 2nd base low | 2026-07-08 | ₹43.51 |
| Pivot | 2026-08-07 | ₹52.97 |
| Breakout | 2026-08-27 | ₹60.21 |
| Last close | 2026-12-07 | ₹38.41 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-04-20): the left peak is 32.5% under the year's high ₹75.55 (2025-06-02) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-04-20): up 38.4% from ₹36.84 (2026-03-27) to ₹51.00 (2026-04-20) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 4.9%; the stock's usual weekly range 8.1%); ranges 8.5%, 5.7%, 11.1%, 13.8%, 9.3%, 23.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-31) traded 38.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-06-25, 2026-08-28); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-06-22 over ₹46.95 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +12.2% over that pivot, to ₹52.69 on 2026-06-24 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹43.51 is 7.3% under the first base's pivot ₹46.95 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 45 sessions (9.0 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-08-27 the stock closed at a 52-week high; the Nifty 500 stood 2.6% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +2857.9% against the 50-day average on 2026-08-27 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹60.21, +13.7% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-06-24 | Breakout on 2026-08-03 over the pivot ₹48.98 on volume +13.9% vs normal; last close ₹38.41, -21.6% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, base length, upper half, above 10wk, breakout volume |
| Double bottom | 2026-04-20 | Breakout on 2026-06-22 over the pivot ₹46.95 on volume +527.8% vs normal; last close ₹38.41, -18.2% from the pivot | no | clear uptrend, vs market, base length, second bottom |
| Flat base | 2026-06-01 | Breakout on 2026-06-22 over the pivot ₹47.29 on volume +527.8% vs normal; last close ₹38.41, -18.8% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, flat length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
