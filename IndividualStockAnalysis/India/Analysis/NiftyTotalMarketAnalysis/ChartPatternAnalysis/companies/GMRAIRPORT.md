# GMRAIRPORT — GMR Airports Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 17 sessions; pivot ₹107.25 is 11.3% above the last close ₹96.32.** Does not qualify — fails vs market, rounded, upper half, above 10wk, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/GMRAIRPORT.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock -6.9%, Nifty 500 +1.6%, Nifty Midcap 150 +2.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2006-08-21 (20.3 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.93x the average day of the 10 weeks before them — about the same — week by week 0.89x → 1.04x → 0.86x (mixed), while the price went -8.3%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (16,945,288 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 15,018,848 | 0.89x | -5.5% |
| 2026-12-04 | 5 | 17,583,569 | 1.04x | +0.3% |
| 2026-12-11 | 5 | 14,618,805 | 0.86x | -3.3% |
| **The 3 weeks** | 14 | 15,791,947 | **0.93x** | **-8.3%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹96.32 | ₹115.64 | ₹84.11 | 16.7% | ₹95.22 | ₹100.40 | 17,470,952 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹115.64 | 2026-07-07 | ₹115.64 |
| cup low −27% ₹84.22 | 2026-10-23 | ₹84.22 |
| Pivot | 2026-11-18 | ₹107.25 |
| Last close | 2026-12-11 | ₹96.32 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 38.8% from ₹83.29 (2025-06-27) to ₹115.64 (2026-07-07) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 3.3%; the stock's usual weekly range 5.4%); ranges 8.1%, 8.4%, 4.7%, 5.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 49.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 27.2% from the left peak ₹115.64 (2026-07-07) to the low ₹84.22 (2026-10-23) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 27.2% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 27.2% against the Nifty 500's 10.0% over the same weeks: 2.7x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 5 of the cup's 20 weekly closes (25.0%) in its lower third (≤ ₹94.69) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 5.2 months, 2026-07-07 to 2026-12-11 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 17 sessions (3.4 weeks) from 2026-11-18 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹94.68 on 2026-12-11, 6.5% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 56.1% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹94.68 against the base's midpoint ₹99.93 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹94.68 against the 10-week average ₹95.22 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 11.7% from the pivot ₹107.25 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹107.25 is 7.3% below the left peak ₹115.64 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 27.2% down from the top, 3.5 months from the start (2026-07-07) to the low (2026-10-23) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 22.0 weeks, 2026-07-07 to 2026-12-11 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-10-09); 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-09-18), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 94 then 92 (first third = 100); -17.5% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 18.0% over 17 weeks (2026-07-03 → 2026-10-30) and has improved for 6 weeks since; still 17.9% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-11: the stock -3.8%, the Nifty 500 +9.6% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +0.2% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-11-18 | Right side of the W forming for 17 sessions; pivot ₹102.95 is 6.9% above the last close ₹96.32 | no | prior uptrend, depth, vs market, base length, consolidation, rs in base, rs recovery, rs outperform |
| Base on top of base | 2026-11-17 | Second base forming for 18 sessions; pivot ₹107.25 is 11.3% above the last close ₹96.32 (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, second length, market new lows, consolidation, rs in base, rs recovery, rs outperform |
| Flat base | 2026-09-21 | Breakout on 2026-11-16 over the pivot ₹101.40 on volume -7.2% vs normal; last close ₹96.32, -5.0% from the pivot | no | clear uptrend, prior uptrend, flat depth, breakout volume, rs recovery, rs outperform |
| Double bottom | 2026-09-21 | Breakout on 2026-11-04 over the pivot ₹92.89 on volume +108.1% vs normal; last close ₹96.32, +3.7% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, consolidation, rs in base, rs recovery, rs outperform |
| Double bottom | 2025-12-02 | Breakout on 2026-06-15 over the pivot ₹104.14 on volume +12.1% vs normal; last close ₹96.32, -7.5% from the pivot | no | base length, second bottom, shakeout, upper half, above 10wk, no wedge, breakout volume |
| Base on top of base | 2026-02-16 | Breakout on 2026-06-15 over the pivot ₹104.14 on volume +12.1% vs normal; last close ₹96.32, -7.5% from the pivot (the same base also meets the ascending base and flat base rules) | no | on top, breakout volume |
| Cup with handle | 2026-01-05 | Breakout on 2026-02-16 over the pivot ₹98.83 on volume +172.7% vs normal; last close ₹96.32, -2.5% from the pivot | no | vs market, rounded, base length, upper half, above 10wk, consolidation |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
