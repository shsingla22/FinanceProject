# NPST — NETWORK PEOPLE SRV TECH L

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 43 sessions; pivot ₹1,903.60 is 8.2% above the last close ₹1,759.60.** Does not qualify — fails clear uptrend, vs market, rounded, base length, handle length, upper half, above 10wk, handle drop, rs in base.

![weekly chart with the general market](../charts/NPST.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 940). It ranks 940 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +14.5%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2025-04-30 (1.6 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.15x the average day of the 10 weeks before them — lighter — week by week 0.19x → 0.15x → 0.09x (falling), while the price went +1.7%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (124,697 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 23,106 | 0.19x | +2.4% |
| 2026-12-04 | 5 | 18,286 | 0.15x | -1.2% |
| 2026-12-08 (in progress) | 2 | 11,665 | 0.09x | +0.5% |
| **The 3 weeks** | 11 | 18,835 | **0.15x** | **+1.7%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,759.60 | ₹1,934.00 | ₹846.60 | 9.0% | ₹1,739.63 | ₹1,632.87 | 37,564 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹1,934.00 | 2026-09-16 | ₹1,934.00 |
| cup low −21% ₹1,524.00 | 2026-09-29 | ₹1,524.00 |
| Pivot | 2026-10-07 | ₹1,903.60 |
| Last close | 2026-12-08 | ₹1,759.60 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 12.1% under the year's high ₹2,199.80 (2025-09-11) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 128.4% from ₹846.60 (2026-03-16) to ₹1,934.00 (2026-09-16) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 3 tight week(s) of the last 6 (range ≤ 6.1%; the stock's usual weekly range 10.2%); ranges 14.7%, 6.0%, 11.7%, 7.8%, 6.0%, 3.4% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-01) traded 34.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 21.2% from the left peak ₹1,934.00 (2026-09-16) to the low ₹1,524.00 (2026-09-29) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 21.2% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 21.2% against the Nifty 500's 3.6% over the same weeks: 5.8x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 0 of the cup's 3 weekly closes (0.0%) in its lower third (≤ ₹1,660.67) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 2.7 months, 2026-09-16 to 2026-12-08 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 43 sessions (8.6 weeks) from 2026-10-07 | ❌ **fail** |
| Handle · core | The handle has a downward shakeout. | low ₹1,527.40 on 2026-10-23, 9.7% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 9.3% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹1,527.40 against the base's midpoint ₹1,729.00 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹1,527.40 against the 10-week average ₹1,732.99 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows rising, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 19.8% from the pivot ₹1,903.60 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹1,903.60 is 1.6% below the left peak ₹1,934.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 21.2% down from the top, 0.4 months from the start (2026-09-16) to the low (2026-09-29) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 11.4 weeks, 2026-09-16 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-01), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 93 then 90 (first third = 100); -9.5% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 12.5% under its 52-week high (2026-10-16) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +19.8%, the Nifty 500 +9.5% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -0.9% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-11-16 | Handle forming for 6 sessions; pivot ₹1,845.00 is 4.9% above the last close ₹1,759.60 | no | depth, vs market, rounded, base length, upper half, above 10wk, consolidation |
| Double bottom | 2026-09-16 | Right side of the W forming for 57 sessions; pivot ₹1,874.80 is 6.5% above the last close ₹1,759.60 | no | clear uptrend, base length, second bottom, handle length, upper half, above 10wk, no wedge, handle drop, rs in base |
| Flat base | 2026-11-16 | Flat base forming for 16 sessions; pivot ₹1,855.00 is 5.4% above the last close ₹1,759.60 | no | flat length, consolidation |
| Base on top of base | 2026-09-16 | Second base forming for 57 sessions; pivot ₹1,934.00 is 9.9% above the last close ₹1,759.60 | no | clear uptrend, on top, rs in base |
| High tight flag | 2026-07-06 | Breakout on 2026-09-16 over the pivot ₹1,785.00 on volume +6485.7% vs normal; last close ₹1,759.60, -1.4% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, pole gain |
| Base on top of base | 2026-08-28 | Breakout on 2026-09-16 over the pivot ₹1,775.00 on volume +6485.7% vs normal; last close ₹1,759.60, -0.9% from the pivot | no | clear uptrend, second length, consolidation |
| Double bottom | 2026-07-06 | Breakout on 2026-08-28 over the pivot ₹1,666.00 on volume +34.0% vs normal; last close ₹1,759.60, +5.6% from the pivot | no | clear uptrend, vs market, base length, breakout volume, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
