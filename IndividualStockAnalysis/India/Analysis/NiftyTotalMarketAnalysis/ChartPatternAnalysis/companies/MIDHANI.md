# MIDHANI — Mishra Dhatu Nigam Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 18 sessions; pivot ₹428.00 is 9.4% above the last close ₹391.25.** Does not qualify — fails vs market, base length, upper half, above 10wk, handle drop, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/MIDHANI.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +22.0%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2018-04-04 (8.7 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.73x the average day of the 10 weeks before them — lighter — week by week 0.60x → 0.98x → 0.36x (mixed), while the price went +1.0%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,044,178 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 631,144 | 0.60x | -2.7% |
| 2026-12-04 | 5 | 1,019,632 | 0.98x | +3.4% |
| 2026-12-08 (in progress) | 2 | 380,059 | 0.36x | +0.4% |
| **The 3 weeks** | 11 | 762,078 | **0.73x** | **+1.0%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹391.25 | ₹482.40 | ₹266.65 | 18.9% | ₹391.89 | ₹410.99 | 956,651 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹465.85 | 2026-10-06 | ₹465.85 |
| cup low −23% ₹356.40 | 2026-10-26 | ₹356.40 |
| Pivot | 2026-11-12 | ₹428.00 |
| Last close | 2026-12-08 | ₹391.25 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 3.4% under the year's high ₹482.40 (2026-09-08); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 74.7% from ₹266.65 (2026-03-30) to ₹465.85 (2026-10-06) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 4.8%; the stock's usual weekly range 8.1%); ranges 12.1%, 6.2%, 7.0%, 7.8%, 2.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 49.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-13); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 23.5% from the left peak ₹465.85 (2026-10-06) to the low ₹356.40 (2026-10-26) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 23.5% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 23.5% against the Nifty 500's 3.8% over the same weeks: 6.2x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 3 of the cup's 6 weekly closes (50.0%) in its lower third (≤ ₹392.88) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 2.1 months, 2026-10-06 to 2026-12-08 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 18 sessions (3.6 weeks) from 2026-11-12 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹364.60 on 2026-11-26, 7.5% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 29.8% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹364.60 against the base's midpoint ₹411.12 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹364.60 against the 10-week average ₹396.87 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 14.8% from the pivot ₹428.00 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹428.00 is 8.1% below the left peak ₹465.85 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 23.5% down from the top, 0.7 months from the start (2026-10-06) to the low (2026-10-26) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 8.8 weeks, 2026-10-06 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 91 then 89 (first third = 100); -20.0% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 21.9% over 7 weeks (2026-10-09 → 2026-11-27) and has improved for 2 weeks since; still 20.0% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock -7.0%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -2.2% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-09-08 | Right side of the W forming for 62 sessions; pivot ₹428.00 is 9.4% above the last close ₹391.25 | no | vs market, second bottom, rs in base, rs recovery, rs outperform |
| Flat base | 2026-11-12 | Flat base forming for 18 sessions; pivot ₹428.00 is 9.4% above the last close ₹391.25 | no | clear uptrend, flat length, consolidation, rs recovery, rs outperform |
| Double bottom | 2026-08-13 | Breakout on 2026-09-08 over the pivot ₹439.00 on volume +3434.6% vs normal; last close ₹391.25, -10.9% from the pivot (another base of the same kind, from 2026-06-10, broke out the same day) | no | depth, vs market, base length, consolidation |
| Base on top of base | 2026-06-09 | Breakout on 2026-09-08 over the pivot ₹456.60 on volume +3434.6% vs normal; last close ₹391.25, -14.3% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, on top, market new lows |
| Flat base | 2026-05-08 | Breakout on 2026-06-09 over the pivot ₹449.90 on volume +136.6% vs normal; last close ₹391.25, -13.0% from the pivot | no | clear uptrend, flat length, flat depth |
| Ascending base | 2026-03-17 | Breakout on 2026-06-04 over the pivot ₹438.70 on volume +498.6% vs normal; last close ₹391.25, -10.8% from the pivot | no | clear uptrend, higher lows, market pullbacks |
| Cup with handle | 2026-01-29 | Breakout on 2026-02-10 over the pivot ₹372.30 on volume -58.7% vs normal; last close ₹391.25, +5.1% from the pivot | no | clear uptrend, vs market, rounded, base length, shakeout, upper half, breakout volume, consolidation, rs recovery, rs outperform |
| Cup with handle | 2025-11-04 | Breakout on 2026-01-28 over the pivot ₹368.00 on volume +4.6% vs normal; last close ₹391.25, +6.3% from the pivot | no | clear uptrend, vs market, upper half, above 10wk, breakout volume, rs recovery, rs outperform |
| Double bottom | 2025-12-30 | Breakout on 2026-01-28 over the pivot ₹367.05 on volume +4.6% vs normal; last close ₹391.25, +6.6% from the pivot | no | clear uptrend, depth, base length, breakout volume, consolidation, rs recovery, rs outperform |
| Flat base | 2025-12-30 | Breakout on 2026-01-28 over the pivot ₹368.00 on volume +4.6% vs normal; last close ₹391.25, +6.3% from the pivot | no | clear uptrend, flat length, breakout volume, consolidation, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
