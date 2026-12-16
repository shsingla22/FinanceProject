# BOROLTD — BOROSIL LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 6 sessions; pivot ₹338.60 is 6.4% above the last close ₹318.35.** Does not qualify — fails vs market, rounded, base length, upper half, rs in base.

![weekly chart with the general market](../charts/BOROLTD.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 999). It ranks 999 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +3.7%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2020-07-22 (6.4 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings). It made its 52-week low ₹213.73 on 2026-03-23, with the Nifty 500 in a correction, and is +48.9% off it, above a rising 10-week average: a newcomer bouncing back (§12).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.18x the average day of the 10 weeks before them — lighter — week by week 0.18x → 0.21x → 0.09x (mixed), while the price went +2.4%: **rising on lighter volume**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (998,865 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 177,912 | 0.18x | +2.9% |
| 2026-12-11 | 5 | 211,245 | 0.21x | -0.7% |
| 2026-12-15 (in progress) | 2 | 91,733 | 0.09x | +0.2% |
| **The 3 weeks** | 12 | 177,437 | **0.18x** | **+2.4%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹318.35 | ₹346.95 | ₹213.73 | 8.2% | ₹301.08 | ₹263.12 | 858,417 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹346.95 | 2026-11-16 | ₹346.95 |
| cup low −13% ₹302.60 | 2026-11-30 | ₹302.60 |
| Pivot | 2026-12-08 | ₹338.60 |
| Last close | 2026-12-15 | ₹318.35 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 0.8% under the year's high ₹349.80 (2025-11-11); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 62.3% from ₹213.73 (2026-03-23) to ₹346.95 (2026-11-16) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 3 (range ≤ 4.8%; the stock's usual weekly range 8.0%); ranges 7.2%, 9.4%, 3.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 28.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 12.8% from the left peak ₹346.95 (2026-11-16) to the low ₹302.60 (2026-11-30) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 12.8% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 12.8% against the Nifty 500's 1.4% over the same weeks: 9.0x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 1 of the cup's 3 weekly closes (33.3%) in its lower third (≤ ₹317.38) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 1.0 months, 2026-11-16 to 2026-12-15 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 6 sessions (1.2 weeks) from 2026-12-08 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹308.65 on 2026-12-11, 1.1% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 11.9% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹308.65 against the base's midpoint ₹324.77 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹308.65 against the 10-week average ₹296.27 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 8.8% from the pivot ₹338.60 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹338.60 is 2.4% below the left peak ₹346.95 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 12.8% down from the top, 0.5 months from the start (2026-11-16) to the low (2026-11-30) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.2 weeks, 2026-11-16 to 2026-12-15 — a square box (4–7 weeks, 12.8% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-27), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 99 then 99 (first third = 100); -3.1% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 3.1% under its 52-week high (2026-11-20) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +40.8%, the Nifty 500 +5.7% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -1.0% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-11-16 | Right side of the W forming for 21 sessions; pivot ₹338.60 is 6.4% above the last close ₹318.35 | no | depth, vs market, base length, rs in base |
| Base on top of base | 2026-11-16 | Second base forming for 21 sessions; pivot ₹346.95 is 9.0% above the last close ₹318.35 (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, market new lows, rs in base |
| Saucer with handle | 2025-11-04 | Breakout on 2026-11-16 over the pivot ₹334.00 on volume +467.0% vs normal; last close ₹318.35, -4.7% from the pivot | no | clear uptrend, prior uptrend, saucer shallow, vs market, shakeout, rs recovery |
| Base on top of base | 2026-07-13 | Breakout on 2026-09-30 over the pivot ₹289.00 on volume +69.2% vs normal; last close ₹318.35, +10.2% from the pivot (the same base also meets the base on top of base and flat base rules) | no | clear uptrend, prior uptrend, on top, rs recovery |
| Cup with handle | 2026-08-25 | Breakout on 2026-09-28 over the pivot ₹274.86 on volume +142.4% vs normal; last close ₹318.35, +15.8% from the pivot | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, no wedge, handle drop, consolidation, rs recovery |
| Double bottom | 2026-08-25 | Breakout on 2026-09-28 over the pivot ₹274.86 on volume +142.4% vs normal; last close ₹318.35, +15.8% from the pivot | no | clear uptrend, vs market, base length, second bottom, consolidation, rs recovery |
| Ascending base | 2026-04-01 | Breakout on 2026-09-23 over the pivot ₹266.00 on volume -69.7% vs normal; last close ₹318.35, +19.7% from the pivot | no | clear uptrend, prior uptrend, market pullbacks, breakout volume, rs recovery |
| Cup with handle | 2026-07-13 | Breakout on 2026-08-20 over the pivot ₹255.00 on volume +103.3% vs normal; last close ₹318.35, +24.8% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, upper half, above 10wk, no wedge, rs recovery, rs outperform |
| Double bottom | 2026-07-13 | Breakout on 2026-08-20 over the pivot ₹255.00 on volume +103.3% vs normal; last close ₹318.35, +24.8% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, second bottom, rs recovery, rs outperform |
| Cup with handle | 2026-04-17 | Breakout on 2026-07-13 over the pivot ₹252.00 on volume +468.3% vs normal; last close ₹318.35, +26.3% from the pivot | no | clear uptrend, prior uptrend, vs market, upper half, above 10wk, rs recovery, rs outperform |
| Double bottom | 2026-04-17 | Breakout on 2026-07-13 over the pivot ₹252.00 on volume +468.3% vs normal; last close ₹318.35, +26.3% from the pivot | no | clear uptrend, prior uptrend, vs market, upper half, above 10wk, rs recovery, rs outperform |
| Flat base | 2026-03-11 | Breakout on 2026-04-16 over the pivot ₹264.00 on volume -51.7% vs normal; last close ₹318.35, +20.6% from the pivot | no | clear uptrend, prior uptrend, flat length, flat depth, breakout volume, consolidation, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
