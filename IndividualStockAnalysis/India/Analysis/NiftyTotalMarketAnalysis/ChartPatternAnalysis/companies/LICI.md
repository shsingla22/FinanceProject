# LICI — Life Insurance Corporation of India

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 11 sessions; pivot ₹419.90 is 0.9% above the last close ₹416.25.** Does not qualify — fails prior uptrend, depth, rounded, shakeout, upper half, no wedge, rs in base, rs outperform.

![weekly chart with the general market](../charts/LICI.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock -3.3%, Nifty 500 +2.9%, Nifty 100 +1.6%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2022-05-17 (4.6 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 2.04x the average day of the 10 weeks before them — heavier — week by week 4.04x → 0.62x → 0.59x (falling), while the price went +2.7%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (8,706,568 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 35,142,048 | 4.04x | -0.1% |
| 2026-12-11 | 5 | 5,403,539 | 0.62x | +0.4% |
| 2026-12-15 (in progress) | 2 | 5,147,486 | 0.59x | +2.3% |
| **The 3 weeks** | 12 | 17,751,909 | **2.04x** | **+2.7%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹416.25 | ₹454.00 | ₹360.75 | 8.3% | ₹400.27 | ₹410.11 | 10,975,027 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹428.15 | 2026-08-25 | ₹428.15 |
| cup low −12% ₹377.10 | 2026-10-23 | ₹377.10 |
| Pivot | 2026-12-01 | ₹419.90 |
| Last close | 2026-12-15 | ₹416.25 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 8.6% under the year's high ₹468.48 (2025-11-07); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 18.7% from ₹360.75 (2026-04-02) to ₹428.15 (2026-08-25) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 2.7%; the stock's usual weekly range 4.5%); ranges 4.0%, 4.5%, 2.9%, 4.7%, 3.0%, 3.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-01) traded 57.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-20); 1 such down week(s) (2026-12-04) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 11.9% from the left peak ₹428.15 (2026-08-25) to the low ₹377.10 (2026-10-23) | ❌ **fail** |
| Cup | The usual range tops out a little above 33%. | 11.9% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 11.9% against the Nifty 500's 9.2% over the same weeks: 1.3x | ✅ pass |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 3 of the cup's 11 weekly closes (27.3%) in its lower third (≤ ₹394.12) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 3.7 months, 2026-08-25 to 2026-12-15 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 11 sessions (2.2 weeks) from 2026-12-01 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹401.00 on 2026-12-03, made in its first days — no later undercut | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 31.4% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹401.00 against the base's midpoint ₹402.62 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹401.00 against the 10-week average ₹396.49 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 4.5% from the pivot ₹419.90 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹419.90 is 1.9% below the left peak ₹428.15 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 11.9% down from the top, 1.9 months from the start (2026-08-25) to the low (2026-10-23) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 15.4 weeks, 2026-08-25 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-12-04); 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-09-18, 2026-10-09), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 98 then 95 (first third = 100); -4.1% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 10.6% under its 52-week high (2026-02-06) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +2.6%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +1.8% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-06-19 | Right side of the W forming for 123 sessions; pivot ₹419.90 is 0.9% above the last close ₹416.25 | no | clear uptrend, prior uptrend, vs market, shakeout, upper half, no wedge, heavy selling, rs in base, rs outperform |
| Base on top of base | 2026-06-19 | Second base forming for 123 sessions; pivot ₹450.20 is 8.2% above the last close ₹416.25 (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, on top, heavy selling, rs in base, rs outperform |
| Base on top of base | 2026-08-20 | Second base forming for 80 sessions; pivot ₹428.15 is 2.9% above the last close ₹416.25 | no | clear uptrend, prior uptrend, rs in base, rs outperform |
| Base on top of base | 2026-11-04 | Second base forming for 29 sessions; pivot ₹419.90 is 0.9% above the last close ₹416.25 | no | prior uptrend, market new lows, rs outperform |
| Double bottom | 2026-08-25 | Breakout on 2026-11-04 over the pivot ₹401.90 on volume -14.7% vs normal; last close ₹416.25, +3.6% from the pivot | no | prior uptrend, depth, base length, upper half, above 10wk, breakout volume, rs outperform |
| Cup with handle | 2026-07-17 | Breakout on 2026-08-20 over the pivot ₹417.00 on volume +122.4% vs normal; last close ₹416.25, -0.2% from the pivot | no | clear uptrend, prior uptrend, vs market, rounded, base length, shakeout, upper half, above 10wk, rs recovery, rs outperform |
| Cup with handle | 2026-02-09 | Breakout on 2026-06-18 over the pivot ₹428.55 on volume +152.9% vs normal; last close ₹416.25, -2.9% from the pivot | no | clear uptrend, prior uptrend, upper half, above 10wk, rs outperform |
| Flat base | 2026-04-16 | Breakout on 2026-06-18 over the pivot ₹428.55 on volume +152.9% vs normal; last close ₹416.25, -2.9% from the pivot | no | clear uptrend, prior uptrend, rs outperform |
| Flat base | 2026-01-05 | Breakout on 2026-02-06 over the pivot ₹431.80 on volume +1547.5% vs normal; last close ₹416.25, -3.6% from the pivot | no | clear uptrend, prior uptrend, flat length, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
