# IRB — IRB Infrastructure Developers Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 18 sessions; pivot ₹19.17 is 14.5% above the last close ₹16.74.** Does not qualify — fails clear uptrend, prior uptrend, vs market, rounded, upper half, above 10wk, handle drop, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/IRB.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -21.8%, Nifty 500 +2.0%, Nifty Smallcap 250 +8.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2008-02-25 (18.8 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.45x the average day of the 10 weeks before them — lighter — week by week 0.48x → 0.49x → 0.31x (mixed), while the price went -7.3%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (14,529,682 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 6,933,649 | 0.48x | -4.2% |
| 2026-12-04 | 5 | 7,095,083 | 0.49x | -3.1% |
| 2026-12-08 (in progress) | 2 | 4,517,266 | 0.31x | -0.2% |
| **The 3 weeks** | 11 | 6,567,686 | **0.45x** | **-7.3%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹16.74 | ₹23.95 | ₹15.68 | 30.1% | ₹17.21 | ₹19.02 | 12,279,921 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹20.60 | 2026-09-10 | ₹20.60 |
| cup low −24% ₹15.68 | 2026-10-30 | ₹15.68 |
| Pivot | 2026-11-12 | ₹19.17 |
| Last close | 2026-12-08 | ₹16.74 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 14.0% under the year's high ₹23.95 (2026-05-21) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 9.8% from ₹18.76 (2026-08-25) to ₹20.60 (2026-09-10) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 2.9%; the stock's usual weekly range 4.8%); ranges 10.5%, 8.6%, 6.0%, 5.4%, 2.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 47.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-13); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 23.9% from the left peak ₹20.60 (2026-09-10) to the low ₹15.68 (2026-10-30) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 23.9% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 23.9% against the Nifty 500's 6.6% over the same weeks: 3.6x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 3 of the cup's 10 weekly closes (30.0%) in its lower third (≤ ₹17.32) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 2.9 months, 2026-09-10 to 2026-12-08 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 18 sessions (3.6 weeks) from 2026-11-12 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹16.56 on 2026-12-04, 8.3% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 32.0% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹16.56 against the base's midpoint ₹18.14 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹16.56 against the 10-week average ₹17.23 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 13.6% from the pivot ₹19.17 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹19.17 is 6.9% below the left peak ₹20.60 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 23.9% down from the top, 1.6 months from the start (2026-09-10) to the low (2026-10-30) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 12.0 weeks, 2026-09-10 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-01), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 94 then 89 (first third = 100); -19.8% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 33.8% over 36 weeks (2026-04-02 → 2026-12-08) and has improved for 0 weeks since; still 33.8% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock -18.9%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -4.1% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-11-12 | Right side of the W forming for 18 sessions; pivot ₹18.22 is 8.8% above the last close ₹16.74 | no | clear uptrend, prior uptrend, vs market, base length, second bottom, consolidation, rs in base, rs recovery, rs outperform |
| Flat base | 2026-11-12 | Flat base forming for 18 sessions; pivot ₹19.17 is 14.5% above the last close ₹16.74 | no | clear uptrend, prior uptrend, flat length, sideways, consolidation, rs in base, rs recovery, rs outperform |
| Double bottom | 2026-03-30 | Breakout on 2026-05-21 over the pivot ₹22.53 on volume +2243.5% vs normal; last close ₹16.74, -25.7% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, rs in base, rs recovery |
| Base on top of base | 2026-02-10 | Breakout on 2026-05-21 over the pivot ₹22.70 on volume +2243.5% vs normal; last close ₹16.74, -26.3% from the pivot — since fallen below the base's last low (the same base also meets the base on top of base and flat base rules) | no | clear uptrend, prior uptrend, on top, rs recovery |
| Cup with handle | 2026-02-10 | Breakout on 2026-03-30 over the pivot ₹21.48 on volume +531.2% vs normal; last close ₹16.74, -22.1% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, vs market, rounded, base length, upper half, above 10wk, rs recovery |
| Double bottom | 2025-11-17 | Breakout on 2026-02-09 over the pivot ₹21.68 on volume +49.4% vs normal; last close ₹16.74, -22.8% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, depth, vs market, second bottom, upper half, above 10wk, no wedge, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
