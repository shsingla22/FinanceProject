# INDIASHLTR — India Shelter Finance Corporation Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 34 sessions; pivot ₹690.00 is 15.0% above the last close ₹600.05.** Does not qualify — fails clear uptrend, prior uptrend, base length, handle length, upper half, above 10wk, handle drop, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/INDIASHLTR.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -29.6%, Nifty 500 +1.6%, Nifty Microcap 250 +11.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2023-12-20 (3.0 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.57x the average day of the 10 weeks before them — lighter — week by week 0.37x → 0.74x → 0.55x (mixed), while the price went -6.2%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (101,200 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 37,914 | 0.37x | -0.9% |
| 2026-12-04 | 5 | 75,352 | 0.74x | -4.4% |
| 2026-12-11 | 5 | 55,529 | 0.55x | -1.0% |
| **The 3 weeks** | 14 | 57,576 | **0.57x** | **-6.2%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹600.05 | ₹865.00 | ₹592.40 | 30.6% | ₹623.18 | ₹691.27 | 89,957 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹688.00 | 2026-09-21 | ₹688.00 |
| cup low −14% ₹592.40 | 2026-10-23 | ₹592.40 |
| Pivot | 2026-10-26 | ₹690.00 |
| Last close | 2026-12-11 | ₹600.05 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 25.5% under the year's high ₹924.00 (2025-11-18) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 10.9% from ₹620.15 (2026-09-02) to ₹688.00 (2026-09-21) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.3%; the stock's usual weekly range 5.5%); ranges 8.2%, 4.9%, 11.0%, 4.5%, 8.3%, 3.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 57.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-20); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 13.9% from the left peak ₹688.00 (2026-09-21) to the low ₹592.40 (2026-10-23) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 13.9% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 13.9% against the Nifty 500's 6.6% over the same weeks: 2.1x | ✅ pass |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 3 of the cup's 6 weekly closes (50.0%) in its lower third (≤ ₹624.27) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 2.7 months, 2026-09-21 to 2026-12-11 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 34 sessions (6.8 weeks) from 2026-10-26 | ❌ **fail** |
| Handle · core | The handle has a downward shakeout. | low ₹597.35 on 2026-12-11, 2.5% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 29.7% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹597.35 against the base's midpoint ₹640.20 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹597.35 against the 10-week average ₹623.18 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 13.4% from the pivot ₹690.00 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹690.00 is -0.3% ABOVE the left peak ₹688.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 13.9% down from the top, 1.1 months from the start (2026-09-21) to the low (2026-10-23) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 11.4 weeks, 2026-09-21 to 2026-12-11 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 95 then 89 (first third = 100); -14.4% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 32.5% over 30 weeks (2026-05-15 → 2026-12-11) and has improved for 0 weeks since; still 32.5% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-11: the stock -17.6%, the Nifty 500 +9.6% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -11.9% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-09-21 | Right side of the W forming for 57 sessions; pivot ₹690.00 is 15.0% above the last close ₹600.05 | no | clear uptrend, prior uptrend, base length, second bottom, handle length, upper half, above 10wk, handle drop, rs in base, rs recovery, rs outperform |
| Double bottom | 2026-11-18 | Right side of the W forming for 17 sessions; pivot ₹654.45 is 9.1% above the last close ₹600.05 | no | clear uptrend, prior uptrend, depth, vs market, base length, consolidation, rs in base, rs recovery, rs outperform |
| Flat base | 2026-09-21 | Flat base forming for 57 sessions; pivot ₹690.00 is 15.0% above the last close ₹600.05 | no | clear uptrend, prior uptrend, rs in base, rs recovery, rs outperform |
| Base on top of base | 2026-11-18 | Second base forming for 17 sessions; pivot ₹672.70 is 12.1% above the last close ₹600.05 | no | clear uptrend, prior uptrend, second length, market new lows, consolidation, rs in base, rs recovery, rs outperform |
| Double bottom | 2026-10-26 | Breakout on 2026-11-18 over the pivot ₹656.75 on volume +875.0% vs normal; last close ₹600.05, -8.6% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, consolidation, rs in base, rs recovery, rs outperform |
| Double bottom | 2026-02-03 | Breakout on 2026-04-16 over the pivot ₹785.00 on volume -42.1% vs normal; last close ₹600.05, -23.6% from the pivot | no | clear uptrend, vs market, base length, breakout volume, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
