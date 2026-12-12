# BAJAJHFL — Bajaj Housing Finance Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 23 sessions; pivot ₹83.75 is 7.5% above the last close ₹77.94.** Does not qualify — fails clear uptrend, prior uptrend, rounded, upper half, above 10wk, rs recovery, rs outperform.

![weekly chart with the general market](../charts/BAJAJHFL.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock -19.7%, Nifty 500 +2.0%, Nifty Midcap 150 +2.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2024-09-16 (2.2 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.72x the average day of the 10 weeks before them — lighter — week by week 0.69x → 0.55x → 1.20x (mixed), while the price went -4.9%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (3,691,652 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 2,552,706 | 0.69x | -2.3% |
| 2026-12-04 | 5 | 2,025,690 | 0.55x | -0.6% |
| 2026-12-08 (in progress) | 2 | 4,444,732 | 1.20x | -2.1% |
| **The 3 weeks** | 11 | 2,657,158 | **0.72x** | **-4.9%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹77.94 | ₹99.19 | ₹72.65 | 21.4% | ₹80.25 | ₹83.66 | 3,519,323 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹88.40 | 2026-08-04 | ₹88.40 |
| cup low −14% ₹76.00 | 2026-10-26 | ₹76.00 |
| Pivot | 2026-11-05 | ₹83.75 |
| Last close | 2026-12-08 | ₹77.94 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 25.9% under the year's high ₹119.35 (2025-07-25) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 21.7% from ₹72.65 (2026-03-30) to ₹88.40 (2026-08-04) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 2.4%; the stock's usual weekly range 4.0%); ranges 7.5%, 3.6%, 3.1%, 3.5%, 2.3%, 3.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 100.4% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 14.0% from the left peak ₹88.40 (2026-08-04) to the low ₹76.00 (2026-10-26) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 14.0% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 14.0% against the Nifty 500's 9.8% over the same weeks: 1.4x | ✅ pass |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 2 of the cup's 14 weekly closes (14.3%) in its lower third (≤ ₹80.13) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 4.1 months, 2026-08-04 to 2026-12-08 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 23 sessions (4.6 weeks) from 2026-11-05 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹77.80 on 2026-12-08, 2.5% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 55.5% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹77.80 against the base's midpoint ₹82.20 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹77.80 against the 10-week average ₹80.25 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 7.1% from the pivot ₹83.75 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹83.75 is 5.3% below the left peak ₹88.40 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 14.0% down from the top, 2.7 months from the start (2026-08-04) to the low (2026-10-26) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 17.4 weeks, 2026-08-04 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 101 then 93 (first third = 100); -11.3% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 20.3% over 51 weeks (2025-12-19 → 2026-12-08) and has improved for 0 weeks since; still 20.3% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock -5.6%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -9.2% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-07-03 | Right side of the W forming for 109 sessions; pivot ₹86.45 is 10.9% above the last close ₹77.94 | no | clear uptrend, prior uptrend, vs market, handle length, upper half, above 10wk, handle drop, rs recovery, rs outperform |
| Double bottom | 2026-08-04 | Right side of the W forming for 87 sessions; pivot ₹83.75 is 7.5% above the last close ₹77.94 | no | clear uptrend, prior uptrend, second bottom, rs recovery, rs outperform |
| Base on top of base | 2026-07-06 | Second base forming for 108 sessions; pivot ₹91.85 is 17.8% above the last close ₹77.94 | no | clear uptrend, prior uptrend, on top, rs recovery, rs outperform |
| Double bottom | 2026-04-28 | Breakout on 2026-07-06 over the pivot ₹89.20 on volume +2.6% vs normal; last close ₹77.94, -12.6% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, second bottom, breakout volume, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
