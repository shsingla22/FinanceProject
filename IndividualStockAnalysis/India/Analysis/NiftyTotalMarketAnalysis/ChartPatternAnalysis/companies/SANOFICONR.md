# SANOFICONR — Sanofi Consumer Healthcare India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 7 sessions; pivot ₹3,764.90 is 4.8% above the last close ₹3,592.20.** Does not qualify — fails clear uptrend, prior uptrend, vs market, rounded, base length, shakeout, upper half, rs recovery, rs outperform.

![weekly chart with the general market](../charts/SANOFICONR.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -22.8%, Nifty 500 +1.6%, Nifty Microcap 250 +11.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2024-09-13 (2.2 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.16x the average day of the 10 weeks before them — about the same — week by week 2.89x → 0.76x → 0.16x (falling), while the price went +4.4%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (23,441 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 67,766 | 2.89x | +1.9% |
| 2026-12-04 | 5 | 17,845 | 0.76x | +4.0% |
| 2026-12-11 | 5 | 3,834 | 0.16x | -1.6% |
| **The 3 weeks** | 14 | 27,104 | **1.16x** | **+4.4%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹3,592.20 | ₹5,255.00 | ₹3,168.20 | 31.6% | ₹3,507.91 | ₹4,121.54 | 27,671 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹3,771.90 | 2026-10-29 | ₹3,771.90 |
| cup low −12% ₹3,313.20 | 2026-10-30 | ₹3,313.20 |
| Pivot | 2026-12-03 | ₹3,764.90 |
| Last close | 2026-12-11 | ₹3,592.20 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 28.2% under the year's high ₹5,255.00 (2026-05-14) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 19.1% from ₹3,168.20 (2026-10-26) to ₹3,771.90 (2026-10-29) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.6%; the stock's usual weekly range 6.0%); ranges 5.3%, 6.9%, 6.0%, 5.8%, 10.4%, 4.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-13) traded 21.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-30, 2026-11-27); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 12.2% from the left peak ₹3,771.90 (2026-10-29) to the low ₹3,313.20 (2026-10-30) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 12.2% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 12.2% against the Nifty 500's 0.2% over the same weeks: 58.5x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 1 of the cup's 2 weekly closes (50.0%) in its lower third (≤ ₹3,466.10) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 1.4 months, 2026-10-29 to 2026-12-11 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 7 sessions (1.4 weeks) from 2026-12-03 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹3,525.90 on 2026-12-11, -0.3% under its first days' low | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 13.5% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹3,525.90 against the base's midpoint ₹3,542.55 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹3,525.90 against the 10-week average ₹3,507.91 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 6.3% from the pivot ₹3,764.90 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹3,764.90 is 0.2% below the left peak ₹3,771.90 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 12.2% down from the top, 0.0 months from the start (2026-10-29) to the low (2026-10-30) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 6.2 weeks, 2026-10-29 to 2026-12-11 — a square box (4–7 weeks, 12.2% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-10-30, 2026-11-27), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 95 then 98 (first third = 100); -5.7% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 34.6% over 33 weeks (2026-04-02 → 2026-11-20) and has improved for 3 weeks since; still 32.2% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-11: the stock -21.9%, the Nifty 500 +9.6% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -5.7% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-10-29 | Flat base forming for 31 sessions; pivot ₹3,771.90 is 5.0% above the last close ₹3,592.20 | no | clear uptrend, prior uptrend, rs recovery, rs outperform |
| Double bottom | 2026-10-29 | Breakout on 2026-12-03 over the pivot ₹3,643.50 on volume -39.9% vs normal; last close ₹3,592.20, -1.4% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, breakout volume, rs in base, rs recovery, rs outperform |
| Cup with handle | 2025-11-14 | Breakout on 2026-05-14 over the pivot ₹4,955.60 on volume -4.4% vs normal; last close ₹3,592.20, -27.5% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, vs market, rounded, upper half, breakout volume, rs recovery |
| Double bottom | 2025-08-05 | Breakout on 2026-05-14 over the pivot ₹4,955.60 on volume -4.4% vs normal; last close ₹3,592.20, -27.5% from the pivot — since fallen below the base's last low | no | vs market, base length, upper half, breakout volume, rs recovery |
| Base on top of base | 2026-02-26 | Breakout on 2026-05-14 over the pivot ₹4,955.60 on volume -4.4% vs normal; last close ₹3,592.20, -27.5% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, breakout volume, rs recovery |
| Double bottom | 2026-02-03 | Breakout on 2026-02-26 over the pivot ₹4,399.90 on volume +26046.0% vs normal; last close ₹3,592.20, -18.4% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, base length, second bottom, consolidation, rs in base, rs recovery, rs outperform |
| Flat base | 2026-02-03 | Breakout on 2026-02-26 over the pivot ₹4,433.90 on volume +26046.0% vs normal; last close ₹3,592.20, -19.0% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, flat length, consolidation, rs in base, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
