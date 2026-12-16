# JINDALSTEL — Jindal Steel Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 24 sessions; pivot ₹1,175.50 is 7.9% above the last close ₹1,089.70.** Does not qualify — fails prior uptrend, vs market, base length, upper half, above 10wk, rs in base, rs outperform.

![weekly chart with the general market](../charts/JINDALSTEL.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +8.7%, Nifty 500 +2.9%, Nifty 100 +1.6%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1999-12-29 (27.0 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.63x the average day of the 10 weeks before them — lighter — week by week 0.53x → 0.85x → 0.36x (mixed), while the price went -4.3%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,233,204 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 649,576 | 0.53x | -3.6% |
| 2026-12-11 | 5 | 1,048,322 | 0.85x | +1.0% |
| 2026-12-15 (in progress) | 2 | 438,910 | 0.36x | -1.7% |
| **The 3 weeks** | 12 | 780,609 | **0.63x** | **-4.3%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,089.70 | ₹1,306.20 | ₹977.10 | 16.6% | ₹1,100.24 | ₹1,106.45 | 1,186,624 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹1,187.40 | 2026-09-23 | ₹1,187.40 |
| cup low −16% ₹1,000.80 | 2026-10-22 | ₹1,000.80 |
| Pivot | 2026-11-11 | ₹1,175.50 |
| Last close | 2026-12-15 | ₹1,089.70 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 9.1% under the year's high ₹1,306.20 (2026-04-21); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 21.5% from ₹977.10 (2025-12-09) to ₹1,187.40 (2026-09-23) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.3%; the stock's usual weekly range 5.4%); ranges 3.7%, 7.0%, 3.9%, 6.1%, 5.7%, 3.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 61.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 15.7% from the left peak ₹1,187.40 (2026-09-23) to the low ₹1,000.80 (2026-10-22) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 15.7% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 15.7% against the Nifty 500's 5.8% over the same weeks: 2.7x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 4 of the cup's 7 weekly closes (57.1%) in its lower third (≤ ₹1,063.00) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 2.7 months, 2026-09-23 to 2026-12-15 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 24 sessions (4.8 weeks) from 2026-11-11 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹1,082.20 on 2026-11-20, 5.6% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 48.2% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹1,082.20 against the base's midpoint ₹1,094.10 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹1,082.20 against the 10-week average ₹1,096.85 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 7.9% from the pivot ₹1,175.50 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹1,175.50 is 1.0% below the left peak ₹1,187.40 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 15.7% down from the top, 1.0 months from the start (2026-09-23) to the low (2026-10-22) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 11.4 weeks, 2026-09-23 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-10-09); 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-09), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 100 then 95 (first third = 100); -12.6% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 21.1% over 12 weeks (2026-04-24 → 2026-07-17) and has improved for 22 weeks since; still 19.1% under its high | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -5.2%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -8.4% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-08-27 | Right side of the W forming for 75 sessions; pivot ₹1,175.50 is 7.9% above the last close ₹1,089.70 (another base of the same kind, from 2026-04-21, forming too) | no | prior uptrend, second bottom, upper half, above 10wk, rs in base, rs outperform |
| Base on top of base | 2026-08-26 | Second base forming for 76 sessions; pivot ₹1,196.40 is 9.8% above the last close ₹1,089.70 (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, on top, rs in base, rs outperform |
| Flat base | 2026-08-03 | Breakout on 2026-08-24 over the pivot ₹1,142.00 on volume -27.7% vs normal; last close ₹1,089.70, -4.6% from the pivot | no | clear uptrend, prior uptrend, flat length, breakout volume, consolidation, rs recovery, rs outperform |
| Base on top of base | 2026-02-25 | Breakout on 2026-04-20 over the pivot ₹1,284.00 on volume +28.1% vs normal; last close ₹1,089.70, -15.1% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | breakout volume |
| Double bottom | 2026-02-26 | Breakout on 2026-04-17 over the pivot ₹1,232.10 on volume +102.9% vs normal; last close ₹1,089.70, -11.6% from the pivot | no | base length |
| Base on top of base | 2026-01-02 | Breakout on 2026-01-28 over the pivot ₹1,104.00 on volume +94.3% vs normal; last close ₹1,089.70, -1.3% from the pivot (the same base also meets the flat base rules) | no | second length, consolidation |
| Double bottom | 2025-11-13 | Breakout on 2025-12-31 over the pivot ₹1,036.50 on volume +240.0% vs normal; last close ₹1,089.70, +5.1% from the pivot | no | depth, vs market, base length, upper half, above 10wk, rs in base |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
