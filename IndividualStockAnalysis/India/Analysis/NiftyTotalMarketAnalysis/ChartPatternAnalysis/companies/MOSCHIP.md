# MOSCHIP — MOSCHIP TECHNOLOGIES LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-07-15 over the pivot ₹246.00 on volume +177.5% vs normal; last close ₹166.18, -32.4% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules).** Does not qualify — fails clear uptrend, market new lows.

![weekly chart with the general market](../charts/MOSCHIP.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 918). It ranks 918 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -22.7%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹166.18 | ₹255.78 | ₹146.80 | 35.0% | ₹168.82 | ₹199.00 | 1,858,638 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-05-07 | ₹228.06 |
| top +10% | 2026-05-07 | ₹235.00 |
| 2nd base low | 2026-05-18 | ₹195.72 |
| Pivot | 2026-07-09 | ₹246.00 |
| Breakout | 2026-07-15 | ₹247.98 |
| Last close | 2026-12-07 | ₹166.18 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-02-23): the left peak is 26.0% under the year's high ₹288.45 (2025-10-08) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-02-23): up 64.2% from ₹129.98 (2025-04-07) to ₹213.40 (2026-02-23) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 6.0%; the stock's usual weekly range 10.1%); ranges 8.5%, 5.2%, 7.1%, 11.6%, 10.1%, 12.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-06-25) traded 33.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-05-08, 2026-07-10, 2026-07-17); 1 such down week(s) (2026-05-15) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-05-07 over ₹213.40 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +10.1% over that pivot, to ₹235.00 on 2026-05-07 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹195.72 is 8.3% under the first base's pivot ₹213.40 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 47 sessions (9.4 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-07-15 the stock did not close at a 52-week high; the Nifty 500 stood 3.5% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +177.5% against the 50-day average on 2026-07-15 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹247.98, +0.8% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-05-08 | Breakout on 2026-07-06 over the pivot ₹229.60 on volume +292.7% vs normal; last close ₹166.18, -27.6% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, handle drop |
| Cup with handle | 2026-06-05 | Breakout on 2026-07-03 over the pivot ₹221.13 on volume +393.6% vs normal; last close ₹166.18, -24.8% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk |
| Double bottom | 2026-06-05 | Breakout on 2026-07-03 over the pivot ₹221.13 on volume +393.6% vs normal; last close ₹166.18, -24.8% from the pivot (another base of the same kind, from 2026-05-08, broke out the same day) | no | clear uptrend, vs market, base length |
| Cup with handle | 2026-02-23 | Breakout on 2026-05-07 over the pivot ₹213.40 on volume +603.6% vs normal; last close ₹166.18, -22.1% from the pivot — since fallen below the base's last low | no | clear uptrend, base length, shakeout, no wedge |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
