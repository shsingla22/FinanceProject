# VARROC — Varroc Engineering Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 15 sessions; pivot ₹872.45 is 4.6% above the last close ₹834.15.** Does not qualify — fails vs market, base length, upper half, above 10wk, no wedge, rs in base.

![weekly chart with the general market](../charts/VARROC.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +25.5%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2018-07-06 (8.4 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings). It made its 52-week low ₹462.00 on 2026-03-30, with the Nifty 500 in a correction, and is +80.5% off it, above a rising 10-week average: a newcomer bouncing back (§12).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.70x the average day of the 10 weeks before them — lighter — week by week 0.42x → 0.64x → 1.42x (rising), while the price went +4.4%: **rising on lighter volume**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (236,692 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 98,632 | 0.42x | -2.0% |
| 2026-12-04 | 5 | 150,694 | 0.64x | +5.7% |
| 2026-12-08 (in progress) | 2 | 335,196 | 1.42x | +0.8% |
| **The 3 weeks** | 11 | 165,308 | **0.70x** | **+4.4%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹834.15 | ₹912.20 | ₹462.00 | 8.6% | ₹801.24 | ₹744.79 | 205,834 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹912.20 | 2026-09-22 | ₹912.20 |
| cup low −18% ₹743.70 | 2026-10-26 | ₹743.70 |
| Pivot | 2026-11-17 | ₹872.45 |
| Last close | 2026-12-08 | ₹834.15 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 97.4% from ₹462.00 (2026-03-30) to ₹912.20 (2026-09-22) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 4.2%; the stock's usual weekly range 7.0%); ranges 7.3%, 9.4%, 4.1%, 6.8%, 6.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 62.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 18.5% from the left peak ₹912.20 (2026-09-22) to the low ₹743.70 (2026-10-26) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 18.5% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 18.5% against the Nifty 500's 6.6% over the same weeks: 2.8x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 4 of the cup's 8 weekly closes (50.0%) in its lower third (≤ ₹799.87) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 2.5 months, 2026-09-22 to 2026-12-08 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 15 sessions (3.0 weeks) from 2026-11-17 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹771.20 on 2026-11-27, 5.5% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 41.1% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹771.20 against the base's midpoint ₹827.95 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹771.20 against the 10-week average ₹801.58 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 11.6% from the pivot ₹872.45 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹872.45 is 4.4% below the left peak ₹912.20 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 18.5% down from the top, 1.1 months from the start (2026-09-22) to the low (2026-10-26) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 10.6 weeks, 2026-09-22 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-09), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 94 then 91 (first third = 100); -7.0% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 9.9% under its 52-week high (2026-09-11) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +46.1%, the Nifty 500 +9.5% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -1.9% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-09-22 | Right side of the W forming for 53 sessions; pivot ₹872.45 is 4.6% above the last close ₹834.15 | no | base length, second bottom, upper half, above 10wk, no wedge, rs in base |
| Flat base | 2026-09-01 | Flat base forming for 67 sessions; pivot ₹912.20 is 9.4% above the last close ₹834.15 | no | flat depth, rs in base |
| Base on top of base | 2026-08-11 | Breakout on 2026-09-01 over the pivot ₹874.85 on volume +51.8% vs normal; last close ₹834.15, -4.7% from the pivot | no | clear uptrend, short advance, second length, market new lows, consolidation |
| Flat base | 2026-07-06 | Breakout on 2026-08-05 over the pivot ₹706.95 on volume +661.1% vs normal; last close ₹834.15, +18.0% from the pivot | no | clear uptrend, flat length |
| Base on top of base | 2026-06-16 | Breakout on 2026-07-02 over the pivot ₹654.05 on volume +95.3% vs normal; last close ₹834.15, +27.5% from the pivot | no | second length, market new lows, consolidation |
| Cup with handle | 2026-02-04 | Breakout on 2026-06-16 over the pivot ₹606.55 on volume +314.7% vs normal; last close ₹834.15, +37.5% from the pivot | no | rs recovery, rs outperform |
| Ascending base | 2026-03-18 | Breakout on 2026-06-16 over the pivot ₹601.80 on volume +314.7% vs normal; last close ₹834.15, +38.6% from the pivot | no | clear uptrend, three pullbacks, market pullbacks, rs recovery, rs outperform |
| Base on top of base | 2026-04-15 | Breakout on 2026-05-04 over the pivot ₹545.90 on volume +3.7% vs normal; last close ₹834.15, +52.8% from the pivot | no | clear uptrend, second length, market new lows, breakout volume, consolidation, rs recovery, rs outperform |
| Flat base | 2026-03-18 | Breakout on 2026-04-15 over the pivot ₹535.85 on volume -26.9% vs normal; last close ₹834.15, +55.7% from the pivot | no | clear uptrend, flat length, breakout volume, consolidation, rs recovery, rs outperform |
| Ascending base | 2025-01-29 | Breakout on 2026-02-04 over the pivot ₹611.40 on volume +175.3% vs normal; last close ₹834.15, +36.4% from the pivot | no | clear uptrend, prior uptrend, market pullbacks |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
