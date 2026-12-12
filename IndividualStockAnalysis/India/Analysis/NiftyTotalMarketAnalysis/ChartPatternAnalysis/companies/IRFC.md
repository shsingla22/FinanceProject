# IRFC — Indian Railway Finance Corporation Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 19 sessions; pivot ₹89.93 is 12.5% above the last close ₹79.95.** Does not qualify — fails clear uptrend, prior uptrend, vs market, upper half, above 10wk, handle drop, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/IRFC.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock -31.3%, Nifty 500 +2.0%, Nifty Midcap 150 +2.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2021-01-29 (5.9 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.73x the average day of the 10 weeks before them — lighter — week by week 0.95x → 0.65x → 0.49x (falling), while the price went -4.5%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (13,270,759 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 12,594,326 | 0.95x | -1.8% |
| 2026-12-04 | 5 | 8,646,151 | 0.65x | -3.3% |
| 2026-12-08 (in progress) | 2 | 6,537,035 | 0.49x | +0.5% |
| **The 3 weeks** | 11 | 9,698,375 | **0.73x** | **-4.5%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹79.95 | ₹137.17 | ₹73.05 | 41.7% | ₹79.19 | ₹85.55 | 13,294,272 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹101.20 | 2026-06-22 | ₹101.20 |
| cup low −28% ₹73.05 | 2026-10-30 | ₹73.05 |
| Pivot | 2026-11-11 | ₹89.93 |
| Last close | 2026-12-08 | ₹79.95 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 29.3% under the year's high ₹143.15 (2025-07-01) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 16.3% from ₹87.00 (2026-03-30) to ₹101.20 (2026-06-22) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 2.8%; the stock's usual weekly range 4.6%); ranges 12.5%, 5.2%, 5.6%, 5.8%, 2.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-25) traded 50.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-13); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 27.8% from the left peak ₹101.20 (2026-06-22) to the low ₹73.05 (2026-10-30) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 27.8% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 27.8% against the Nifty 500's 10.0% over the same weeks: 2.8x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 9 of the cup's 21 weekly closes (42.9%) in its lower third (≤ ₹82.43) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 5.6 months, 2026-06-22 to 2026-12-08 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 19 sessions (3.8 weeks) from 2026-11-11 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹78.75 on 2026-12-04, 5.0% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 74.7% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹78.75 against the base's midpoint ₹87.12 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹78.75 against the 10-week average ₹78.90 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 12.4% from the pivot ₹89.93 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹89.93 is 11.1% below the left peak ₹101.20 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 27.8% down from the top, 4.3 months from the start (2026-06-22) to the low (2026-10-30) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 23.4 weeks, 2026-06-22 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-10-01); 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-09-18), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 93 then 90 (first third = 100); -17.1% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 41.4% over 50 weeks (2025-12-26 → 2026-12-08) and has improved for 0 weeks since; still 41.4% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock -15.6%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -1.8% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-11-11 | Right side of the W forming for 19 sessions; pivot ₹85.09 is 6.4% above the last close ₹79.95 | no | clear uptrend, prior uptrend, vs market, base length, consolidation, rs in base, rs recovery, rs outperform |
| Flat base | 2026-08-03 | Flat base forming for 88 sessions; pivot ₹90.85 is 13.6% above the last close ₹79.95 | no | clear uptrend, prior uptrend, flat depth, rs in base, rs recovery, rs outperform |
| Flat base | 2025-09-18 | Breakout on 2025-12-26 over the pivot ₹130.85 on volume +1911.3% vs normal; last close ₹79.95, -38.9% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, flat depth, sideways, rs in base, rs recovery, rs outperform |
| Double bottom | 2025-09-18 | Breakout on 2025-12-23 over the pivot ₹119.42 on volume +735.0% vs normal; last close ₹79.95, -33.1% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, depth, vs market, upper half, above 10wk, rs in base, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
