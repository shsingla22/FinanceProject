# CAPLIPOINT — Caplin Point Laboratories Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-09-01 over the pivot ₹2,600.00 on volume +1548.3% vs normal; last close ₹2,038.90, -21.6% from the pivot — since fallen below the base's last low.** Does not qualify — fails depth, vs market, rounded, base length, upper half, above 10wk, no wedge, rs in base.

**§11:** -21.6% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/CAPLIPOINT.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +6.2%, Nifty 500 +2.0%, Nifty Smallcap 250 +8.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2014-06-23 (12.5 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.74x the average day of the 10 weeks before them — lighter — week by week 0.85x → 0.73x → 0.52x (falling), while the price went +0.5%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (173,674 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 147,867 | 0.85x | +1.7% |
| 2026-12-04 | 5 | 126,728 | 0.73x | -0.8% |
| 2026-12-08 (in progress) | 2 | 89,946 | 0.52x | -0.3% |
| **The 3 weeks** | 11 | 127,727 | **0.74x** | **+0.5%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,038.90 | ₹2,990.00 | ₹1,500.30 | 31.8% | ₹2,233.21 | ₹2,415.64 | 142,232 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹2,699.00 | 2026-07-15 | ₹2,699.00 |
| cup low −12% ₹2,382.50 | 2026-08-13 | ₹2,382.50 |
| Pivot | 2026-08-20 | ₹2,600.00 |
| Breakout | 2026-09-01 | ₹2,711.20 |
| Last close | 2026-12-08 | ₹2,038.90 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 79.9% from ₹1,500.30 (2026-03-30) to ₹2,699.00 (2026-07-15) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 3.5%; the stock's usual weekly range 5.9%); ranges 6.2%, 5.5%, 13.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-08-21) traded 68.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-09-04); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 11.7% from the left peak ₹2,699.00 (2026-07-15) to the low ₹2,382.50 (2026-08-13) | ❌ **fail** |
| Cup | The usual range tops out a little above 33%. | 11.7% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 11.7% against the Nifty 500's 1.9% over the same weeks: 6.2x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 2 of the cup's 6 weekly closes (33.3%) in its lower third (≤ ₹2,488.00) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 1.6 months, 2026-07-15 to 2026-09-01 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 8 sessions (1.6 weeks) from 2026-08-20 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹2,459.80 on 2026-08-25, 0.6% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 35.1% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹2,459.80 against the base's midpoint ₹2,540.75 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹2,459.80 against the 10-week average ₹2,531.34 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 5.4% from the pivot ₹2,600.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹2,600.00 is 3.7% below the left peak ₹2,699.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +1548.3% against the 50-day average on 2026-09-01 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹2,711.20, +4.3% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 11.7% down from the top, 1.0 months from the start (2026-07-15) to the low (2026-08-13) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 6.8 weeks, 2026-07-15 to 2026-08-31 — a square box (4–7 weeks, 11.7% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-07-24, 2026-08-14), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 99 then 98 (first third = 100); -4.2% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 4.2% under its 52-week high (2026-07-17) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-08-31: the stock +47.0%, the Nifty 500 +0.6% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -0.3% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-07-15 | Breakout on 2026-09-01 over the pivot ₹2,600.00 on volume +1548.3% vs normal; last close ₹2,038.90, -21.6% from the pivot — since fallen below the base's last low | no | depth, vs market, base length, upper half, above 10wk, no wedge, rs in base |
| Flat base | 2026-07-15 | Breakout on 2026-09-01 over the pivot ₹2,699.00 on volume +1548.3% vs normal; last close ₹2,038.90, -24.5% from the pivot — since fallen below the base's last low | no | rs in base |
| Cup with handle | 2026-02-05 | Breakout on 2026-05-06 over the pivot ₹1,799.80 on volume +233.1% vs normal; last close ₹2,038.90, +13.3% from the pivot | no | clear uptrend, prior uptrend, rounded, upper half, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
