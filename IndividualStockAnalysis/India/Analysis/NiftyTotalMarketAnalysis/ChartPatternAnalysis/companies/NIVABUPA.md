# NIVABUPA — Niva Bupa Health Insurance Company Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 23 sessions; pivot ₹80.19 is 12.1% above the last close ₹71.52.** Does not qualify — fails prior uptrend, vs market, rounded, base length, upper half, above 10wk, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/NIVABUPA.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -4.3%, Nifty 500 +2.0%, Nifty Smallcap 250 +8.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2024-11-14 (2.1 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.82x the average day of the 10 weeks before them — about the same — week by week 1.07x → 0.83x → 0.25x (falling), while the price went -3.8%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,788,278 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 1,921,099 | 1.07x | +1.7% |
| 2026-12-04 | 5 | 1,491,093 | 0.83x | -3.7% |
| 2026-12-08 (in progress) | 2 | 450,972 | 0.25x | -1.8% |
| **The 3 weeks** | 11 | 1,458,346 | **0.82x** | **-3.8%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹71.52 | ₹91.40 | ₹67.50 | 21.8% | ₹74.84 | ₹80.40 | 1,811,036 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹83.50 | 2026-10-08 | ₹83.50 |
| cup low −16% ₹70.26 | 2026-10-26 | ₹70.26 |
| Pivot | 2026-11-05 | ₹80.19 |
| Last close | 2026-12-08 | ₹71.52 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 8.6% under the year's high ₹91.40 (2026-07-31); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 23.7% from ₹67.50 (2026-03-24) to ₹83.50 (2026-10-08) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.0%; the stock's usual weekly range 5.1%); ranges 9.8%, 4.7%, 8.3%, 3.3%, 5.4%, 3.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 57.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 15.9% from the left peak ₹83.50 (2026-10-08) to the low ₹70.26 (2026-10-26) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 15.9% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 15.9% against the Nifty 500's 3.8% over the same weeks: 4.2x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 2 of the cup's 5 weekly closes (40.0%) in its lower third (≤ ₹74.67) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 2.0 months, 2026-10-08 to 2026-12-08 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 23 sessions (4.6 weeks) from 2026-11-05 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹71.40 on 2026-12-08, 5.4% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 29.3% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹71.40 against the base's midpoint ₹76.88 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹71.40 against the 10-week average ₹74.84 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 11.0% from the pivot ₹80.19 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹80.19 is 4.0% below the left peak ₹83.50 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 15.9% down from the top, 0.6 months from the start (2026-10-08) to the low (2026-10-26) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 8.4 weeks, 2026-10-08 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-09), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 95 then 89 (first third = 100); -17.1% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 22.4% over 29 weeks (2026-05-22 → 2026-12-08) and has improved for 0 weeks since; still 22.4% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock -12.3%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -11.2% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-07-31 | Right side of the W forming for 89 sessions; pivot ₹80.19 is 12.1% above the last close ₹71.52 (another base of the same kind, from 2026-10-08, forming too) | no | upper half, above 10wk, rs in base, rs recovery, rs outperform |
| Double bottom | 2026-11-05 | Right side of the W forming for 23 sessions; pivot ₹76.43 is 6.9% above the last close ₹71.52 | no | clear uptrend, prior uptrend, depth, vs market, base length, rs in base, rs recovery, rs outperform |
| Flat base | 2026-11-05 | Flat base forming for 23 sessions; pivot ₹80.19 is 12.1% above the last close ₹71.52 | no | clear uptrend, prior uptrend, flat length, rs in base, rs recovery, rs outperform |
| Saucer with handle | 2025-09-04 | Breakout on 2026-05-11 over the pivot ₹81.90 on volume +3055.3% vs normal; last close ₹71.52, -12.7% from the pivot — since fallen below the base's last low | no | clear uptrend, saucer shallow, shakeout, upper half, no wedge, rs recovery |
| Base on top of base | 2026-04-21 | Breakout on 2026-05-11 over the pivot ₹81.90 on volume +3055.3% vs normal; last close ₹71.52, -12.7% from the pivot — since fallen below the base's last low | no | clear uptrend, second length, market new lows, consolidation, rs recovery |
| Base on top of base | 2026-01-08 | Breakout on 2026-04-21 over the pivot ₹80.51 on volume +15.3% vs normal; last close ₹71.52, -11.2% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, on top, breakout volume, rs recovery |
| Double bottom | 2026-02-03 | Breakout on 2026-04-16 over the pivot ₹77.00 on volume +3.4% vs normal; last close ₹71.52, -7.1% from the pivot (another base of the same kind, from 2025-09-04, broke out the same day) | no | clear uptrend, prior uptrend, base length, breakout volume, rs recovery, rs outperform |
| Cup with handle | 2025-10-03 | Breakout on 2026-01-08 over the pivot ₹78.69 on volume +732.7% vs normal; last close ₹71.52, -9.1% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, vs market, rounded, handle length, upper half, above 10wk, rs recovery, rs outperform |
| Flat base | 2025-11-17 | Breakout on 2026-01-08 over the pivot ₹78.69 on volume +732.7% vs normal; last close ₹71.52, -9.1% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, rs recovery, rs outperform |
| Base on top of base | 2025-12-16 | Breakout on 2026-01-08 over the pivot ₹78.10 on volume +732.7% vs normal; last close ₹71.52, -8.4% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, second length, market new lows, consolidation, rs recovery, rs outperform |
| Double bottom | 2025-10-03 | Breakout on 2025-12-16 over the pivot ₹76.46 on volume +157.7% vs normal; last close ₹71.52, -6.5% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, vs market, base length, second bottom, shakeout, upper half, above 10wk, no wedge, rs in base, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
