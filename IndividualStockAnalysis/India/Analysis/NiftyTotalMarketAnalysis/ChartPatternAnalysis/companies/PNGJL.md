# PNGJL — P N Gadgil Jewellers Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 24 sessions; pivot ₹639.10 is 10.6% above the last close ₹578.05.** Does not qualify — fails clear uptrend, rounded, upper half, above 10wk, handle drop, rs outperform.

![weekly chart with the general market](../charts/PNGJL.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -3.7%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2024-09-17 (2.2 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.38x the average day of the 10 weeks before them — lighter — week by week 0.41x → 0.37x → 0.33x (falling), while the price went +1.2%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (535,895 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 222,109 | 0.41x | -0.4% |
| 2026-12-11 | 5 | 200,936 | 0.37x | +1.7% |
| 2026-12-15 (in progress) | 2 | 175,178 | 0.33x | -0.1% |
| **The 3 weeks** | 12 | 205,465 | **0.38x** | **+1.2%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹578.05 | ₹736.40 | ₹503.00 | 21.5% | ₹583.05 | ₹590.58 | 474,951 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹717.00 | 2026-07-29 | ₹717.00 |
| cup low −24% ₹542.15 | 2026-10-30 | ₹542.15 |
| Pivot | 2026-11-11 | ₹639.10 |
| Last close | 2026-12-15 | ₹578.05 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 2.6% under the year's high ₹736.40 (2026-05-08); the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 42.5% from ₹503.00 (2026-03-04) to ₹717.00 (2026-07-29) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 4.3%; the stock's usual weekly range 7.2%); ranges 6.7%, 12.9%, 4.5%, 3.5%, 5.3%, 2.7% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-01) traded 64.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 24.4% from the left peak ₹717.00 (2026-07-29) to the low ₹542.15 (2026-10-30) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 24.4% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 24.4% against the Nifty 500's 10.0% over the same weeks: 2.4x | ✅ pass |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 5 of the cup's 16 weekly closes (31.2%) in its lower third (≤ ₹600.43) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 4.6 months, 2026-07-29 to 2026-12-15 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 24 sessions (4.8 weeks) from 2026-11-11 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹548.05 on 2026-11-20, 10.5% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 30.7% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹548.05 against the base's midpoint ₹629.58 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹548.05 against the 10-week average ₹592.61 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 14.2% from the pivot ₹639.10 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹639.10 is 10.9% below the left peak ₹717.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 24.4% down from the top, 3.1 months from the start (2026-07-29) to the low (2026-10-30) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 19.2 weeks, 2026-07-29 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-08-28), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 101 then 92 (first third = 100); -16.4% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 26.8% over 7 weeks (2026-05-08 → 2026-06-25) and has improved for 25 weeks since; still 24.1% under its high | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +3.1%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -7.4% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-11-11 | Handle forming for 5 sessions; pivot ₹598.25 is 3.5% above the last close ₹578.05 | no | clear uptrend, prior uptrend, vs market, base length, upper half, above 10wk, rs outperform |
| Double bottom | 2026-07-29 | Right side of the W forming for 96 sessions; pivot ₹639.10 is 10.6% above the last close ₹578.05 | no | clear uptrend, upper half, above 10wk, handle drop, rs outperform |
| Base on top of base | 2026-07-27 | Second base forming for 98 sessions; pivot ₹717.00 is 24.0% above the last close ₹578.05 | no | clear uptrend, prior uptrend, on top, rs outperform |
| Base on top of base | 2026-11-11 | Second base forming for 24 sessions; pivot ₹639.10 is 10.6% above the last close ₹578.05 (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, on top, market new lows, rs outperform |
| Double bottom | 2026-09-07 | Breakout on 2026-11-11 over the pivot ₹618.90 on volume +76.6% vs normal; last close ₹578.05, -6.6% from the pivot | no | clear uptrend, prior uptrend, base length, second bottom, rs outperform |
| Flat base | 2026-06-05 | Breakout on 2026-07-22 over the pivot ₹611.00 on volume +500.5% vs normal; last close ₹578.05, -5.4% from the pivot | no | clear uptrend, prior uptrend, rs recovery |
| Base on top of base | 2026-04-13 | Breakout on 2026-05-05 over the pivot ₹688.90 on volume +40.2% vs normal; last close ₹578.05, -16.1% from the pivot — since fallen below the base's last low | no | second length, market new lows, consolidation |
| Flat base | 2026-02-10 | Breakout on 2026-04-13 over the pivot ₹641.00 on volume +223.3% vs normal; last close ₹578.05, -9.8% from the pivot | no | clear uptrend, flat depth |
| Double bottom | 2026-01-08 | Breakout on 2026-04-10 over the pivot ₹624.00 on volume +83.7% vs normal; last close ₹578.05, -7.4% from the pivot | no | vs market, second bottom |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
