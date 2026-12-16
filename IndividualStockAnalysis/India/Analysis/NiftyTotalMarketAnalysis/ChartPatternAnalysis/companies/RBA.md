# RBA — Restaurant Brands Asia Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 32 sessions; pivot ₹101.00 is 5.3% above the last close ₹95.96.** Does not qualify — fails vs market, handle length, shakeout, upper half, above 10wk, no wedge, handle drop, rs in base, rs recovery.

![weekly chart with the general market](../charts/RBA.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +50.7%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2020-12-14 (6.0 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings). It made its 52-week low ₹57.15 on 2026-03-30, with the Nifty 500 in a correction, and is +67.9% off it, above a rising 10-week average: a newcomer bouncing back (§12).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.02x the average day of the 10 weeks before them — about the same — week by week 0.60x → 1.39x → 1.12x (mixed), while the price went +8.7%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (3,681,404 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 2,207,088 | 0.60x | +2.3% |
| 2026-12-11 | 5 | 5,126,036 | 1.39x | +5.6% |
| 2026-12-15 (in progress) | 2 | 4,111,132 | 1.12x | +0.5% |
| **The 3 weeks** | 12 | 3,740,657 | **1.02x** | **+8.7%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹95.96 | ₹111.15 | ₹57.15 | 13.7% | ₹90.82 | ₹86.01 | 3,881,225 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹111.15 | 2026-08-24 | ₹111.15 |
| cup low −24% ₹84.06 | 2026-10-23 | ₹84.06 |
| Pivot | 2026-10-30 | ₹101.00 |
| Last close | 2026-12-15 | ₹95.96 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 94.5% from ₹57.15 (2026-03-30) to ₹111.15 (2026-08-24) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.9%; the stock's usual weekly range 6.5%); ranges 4.7%, 6.3%, 4.5%, 5.6%, 9.5%, 8.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-01) traded 60.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08, 2026-12-11); 1 such down week(s) (2026-10-30) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 24.4% from the left peak ₹111.15 (2026-08-24) to the low ₹84.06 (2026-10-23) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 24.4% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 24.4% against the Nifty 500's 9.2% over the same weeks: 2.6x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 6 of the cup's 10 weekly closes (60.0%) in its lower third (≤ ₹93.09) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 3.7 months, 2026-08-24 to 2026-12-15 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 32 sessions (6.4 weeks) from 2026-10-30 | ❌ **fail** |
| Handle · core | The handle has a downward shakeout. | low ₹85.50 on 2026-11-03, made in its first days — no later undercut | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 42.4% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹85.50 against the base's midpoint ₹97.61 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹85.50 against the 10-week average ₹92.32 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 15.3% from the pivot ₹101.00 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹101.00 is 9.1% below the left peak ₹111.15 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 24.4% down from the top, 2.0 months from the start (2026-08-24) to the low (2026-10-23) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 15.6 weeks, 2026-08-24 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-09-25), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 95 then 91 (first third = 100); -7.6% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 16.8% over 14 weeks (2026-08-21 → 2026-11-27) and has improved for 3 weeks since; still 10.5% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +38.9%, the Nifty 500 +5.7% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +3.7% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-08-24 | Right side of the W forming for 78 sessions; pivot ₹101.00 is 5.3% above the last close ₹95.96 | no | second bottom, rs in base, rs recovery |
| Flat base | 2026-10-30 | Flat base forming for 32 sessions; pivot ₹101.00 is 5.3% above the last close ₹95.96 | no | flat depth, rs recovery |
| Double bottom | 2026-10-30 | Breakout on 2026-12-09 over the pivot ₹96.21 on volume +30.0% vs normal; last close ₹95.96, -0.3% from the pivot | no | vs market, base length, breakout volume, consolidation, rs recovery |
| Saucer with handle | 2025-09-18 | Breakout on 2026-08-04 over the pivot ₹81.90 on volume +1561.6% vs normal; last close ₹95.96, +17.2% from the pivot | no | clear uptrend, saucer shallow, upper half, above 10wk, handle drop |
| Base on top of base | 2026-06-22 | Breakout on 2026-08-04 over the pivot ₹81.90 on volume +1561.6% vs normal; last close ₹95.96, +17.2% from the pivot | no | clear uptrend, prior uptrend, market new lows, consolidation |
| Flat base | 2026-05-27 | Breakout on 2026-06-18 over the pivot ₹69.68 on volume +264.4% vs normal; last close ₹95.96, +37.7% from the pivot | no | clear uptrend, prior uptrend, flat length, consolidation |
| Cup with handle | 2025-12-12 | Breakout on 2026-01-14 over the pivot ₹68.25 on volume +14.7% vs normal; last close ₹95.96, +40.6% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length, upper half, above 10wk, no wedge, breakout volume, heavy selling, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
