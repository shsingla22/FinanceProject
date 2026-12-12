# ENGINERSIN — Engineers India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 19 sessions; pivot ₹323.65 is 6.9% above the last close ₹302.85.** Does not qualify — fails vs market, rounded, base length, above 10wk.

![weekly chart with the general market](../charts/ENGINERSIN.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +53.1%, Nifty 500 +2.0%, Nifty Smallcap 250 +8.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1997-08-20 (29.3 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.50x the average day of the 10 weeks before them — lighter — week by week 0.27x → 0.72x → 0.41x (mixed), while the price went +2.1%: **rising on lighter volume**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (5,976,225 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 1,593,152 | 0.27x | +1.4% |
| 2026-12-04 | 5 | 4,303,948 | 0.72x | -0.6% |
| 2026-12-08 (in progress) | 2 | 2,466,888 | 0.41x | +1.3% |
| **The 3 weeks** | 11 | 2,984,193 | **0.50x** | **+2.1%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹302.85 | ₹323.65 | ₹163.55 | 6.4% | ₹286.73 | ₹262.28 | 5,050,630 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹321.40 | 2026-09-28 | ₹321.40 |
| cup low −26% ₹236.75 | 2026-10-23 | ₹236.75 |
| Pivot | 2026-11-11 | ₹323.65 |
| Last close | 2026-12-08 | ₹302.85 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 96.5% from ₹163.55 (2026-01-27) to ₹321.40 (2026-09-28) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 4.3%; the stock's usual weekly range 7.1%); ranges 16.6%, 10.1%, 8.8%, 5.7%, 6.9%, 5.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 46.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 26.3% from the left peak ₹321.40 (2026-09-28) to the low ₹236.75 (2026-10-23) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 26.3% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 26.3% against the Nifty 500's 3.8% over the same weeks: 7.0x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 2 of the cup's 6 weekly closes (33.3%) in its lower third (≤ ₹264.97) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 2.3 months, 2026-09-28 to 2026-12-08 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 19 sessions (3.8 weeks) from 2026-11-11 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹287.00 on 2026-11-25, 3.8% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 22.7% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹287.00 against the base's midpoint ₹279.07 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹287.00 against the 10-week average ₹288.14 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 11.3% from the pivot ₹323.65 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹323.65 is -0.7% ABOVE the left peak ₹321.40 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 26.3% down from the top, 0.8 months from the start (2026-09-28) to the low (2026-10-23) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 9.8 weeks, 2026-09-28 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 97 then 97 (first third = 100); -12.9% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 20.9% over 3 weeks (2026-10-01 → 2026-10-23) and has improved for 7 weeks since; still 12.9% under its high | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +26.5%, the Nifty 500 +9.5% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +8.4% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-11-11 | Handle forming for 5 sessions; pivot ₹316.90 is 4.6% above the last close ₹302.85 | no | depth, vs market, rounded, base length, shakeout, upper half, consolidation, rs in base |
| Flat base | 2026-11-11 | Flat base forming for 19 sessions; pivot ₹323.65 is 6.9% above the last close ₹302.85 | no | flat length, consolidation, rs in base |
| Base on top of base | 2026-09-01 | Breakout on 2026-09-22 over the pivot ₹289.65 on volume +520.2% vs normal; last close ₹302.85, +4.6% from the pivot | no | second length, consolidation |
| Base on top of base | 2026-06-18 | Breakout on 2026-09-01 over the pivot ₹265.00 on volume +2114.6% vs normal; last close ₹302.85, +14.3% from the pivot (the same base also meets the flat base rules) (another base of the same kind, from 2026-04-27, broke out the same day) | no | on top, market new lows |
| Cup with handle | 2026-06-23 | Breakout on 2026-08-24 over the pivot ₹253.40 on volume +114.0% vs normal; last close ₹302.85, +19.5% from the pivot | no | vs market, base length, upper half, above 10wk |
| Base on top of base | 2026-08-10 | Breakout on 2026-08-24 over the pivot ₹253.40 on volume +114.0% vs normal; last close ₹302.85, +19.5% from the pivot | no | second length, market new lows, consolidation |
| Double bottom | 2026-06-23 | Breakout on 2026-08-05 over the pivot ₹235.48 on volume +192.6% vs normal; last close ₹302.85, +28.6% from the pivot | no | vs market, base length, second bottom, upper half, above 10wk, rs in base |
| Double bottom | 2026-05-07 | Breakout on 2026-06-18 over the pivot ₹250.60 on volume +110.7% vs normal; last close ₹302.85, +20.8% from the pivot | no | vs market, base length, second bottom, consolidation |
| Saucer with handle | 2025-07-11 | Breakout on 2026-04-17 over the pivot ₹236.65 on volume +118.1% vs normal; last close ₹302.85, +28.0% from the pivot | no | clear uptrend, saucer shallow, rounded, vs market, handle length, upper half, above 10wk, handle drop, rs recovery |
| Double bottom | 2025-11-17 | Breakout on 2026-01-02 over the pivot ₹205.50 on volume +60.9% vs normal; last close ₹302.85, +47.4% from the pivot | no | clear uptrend, depth, vs market, base length, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
