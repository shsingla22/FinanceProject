# KPIGREEN — KPI Green Energy Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 50 sessions; pivot ₹386.90 is 29.6% above the last close ₹298.50.** Does not qualify — fails clear uptrend, prior uptrend, vs market, handle length, upper half, above 10wk, handle drop, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/KPIGREEN.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -29.5%, Nifty 500 +1.6%, Nifty Microcap 250 +11.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2021-07-27 (5.4 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.22x the average day of the 10 weeks before them — lighter — week by week 0.30x → 0.23x → 0.14x (falling), while the price went -8.5%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (3,544,890 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 1,052,545 | 0.30x | -3.1% |
| 2026-12-04 | 5 | 823,329 | 0.23x | -0.5% |
| 2026-12-11 | 5 | 490,219 | 0.14x | -5.1% |
| **The 3 weeks** | 14 | 769,851 | **0.22x** | **-8.5%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹298.50 | ₹514.00 | ₹271.90 | 41.9% | ₹309.16 | ₹347.06 | 2,448,378 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹419.90 | 2026-07-16 | ₹419.90 |
| cup low −35% ₹271.90 | 2026-09-16 | ₹271.90 |
| Pivot | 2026-09-30 | ₹386.90 |
| Last close | 2026-12-11 | ₹298.50 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 25.4% under the year's high ₹563.00 (2025-07-16) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 25.1% from ₹335.65 (2026-03-09) to ₹419.90 (2026-07-16) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 5.1%; the stock's usual weekly range 8.5%); ranges 11.3%, 20.0%, 13.6%, 6.5%, 6.3%, 9.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-18) traded 30.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 4 up week(s) on volume ≥ 1.5x the 10-week average (2026-09-25, 2026-10-01, 2026-11-13, 2026-11-20); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 35.2% from the left peak ₹419.90 (2026-07-16) to the low ₹271.90 (2026-09-16) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 35.2% deep | ❌ **fail** |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 35.2% against the Nifty 500's 5.6% over the same weeks: 6.3x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 6 of the cup's 12 weekly closes (50.0%) in its lower third (≤ ₹321.23) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 4.9 months, 2026-07-16 to 2026-12-11 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 50 sessions (10.0 weeks) from 2026-09-30 | ❌ **fail** |
| Handle · core | The handle has a downward shakeout. | low ₹273.10 on 2026-11-02, 14.7% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 23.5% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹273.10 against the base's midpoint ₹345.90 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹273.10 against the 10-week average ₹305.46 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 29.4% from the pivot ₹386.90 (a big base: up to 15.0% allowed) | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹386.90 is 7.9% below the left peak ₹419.90 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 35.2% down from the top, 2.0 months from the start (2026-07-16) to the low (2026-09-16) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 20.6 weeks, 2026-07-16 to 2026-12-11 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 2 down week(s) on 2x+ the 10-week average volume (2026-08-14, 2026-08-21); 3 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-08-21), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 94 then 87 (first third = 100); -29.8% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 40.2% over 18 weeks (2026-05-08 → 2026-09-11) and has improved for 13 weeks since; still 40.2% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-11: the stock -21.8%, the Nifty 500 +9.6% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -2.7% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-09-30 | Handle forming for 23 sessions; pivot ₹364.40 is 22.1% above the last close ₹298.50 | no | clear uptrend, vs market, base length, upper half, above 10wk, handle drop, rs in base, rs recovery, rs outperform |
| Cup with handle | 2026-11-09 | Handle forming for 15 sessions; pivot ₹341.25 is 14.3% above the last close ₹298.50 | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, handle drop, consolidation, rs in base, rs recovery, rs outperform |
| Double bottom | 2026-07-16 | Right side of the W forming for 103 sessions; pivot ₹386.90 is 29.6% above the last close ₹298.50 | no | clear uptrend, prior uptrend, vs market, rs in base, rs recovery, rs outperform |
| Double bottom | 2026-11-09 | Right side of the W forming for 23 sessions; pivot ₹341.25 is 14.3% above the last close ₹298.50 | no | clear uptrend, vs market, base length, consolidation, rs in base, rs recovery, rs outperform |
| Flat base | 2026-11-09 | Flat base forming for 23 sessions; pivot ₹364.40 is 22.1% above the last close ₹298.50 | no | clear uptrend, flat length, flat depth, consolidation, rs in base, rs recovery, rs outperform |
| Cup with handle | 2025-12-31 | Breakout on 2026-05-06 over the pivot ₹474.80 on volume +849.9% vs normal; last close ₹298.50, -37.1% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, rounded, rs recovery, rs outperform |
| Base on top of base | 2026-04-17 | Breakout on 2026-05-06 over the pivot ₹474.80 on volume +849.9% vs normal; last close ₹298.50, -37.1% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, second length, market new lows, consolidation, rs recovery, rs outperform |
| Flat base | 2026-03-12 | Breakout on 2026-04-15 over the pivot ₹431.30 on volume -9.8% vs normal; last close ₹298.50, -30.8% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, flat length, flat depth, breakout volume, consolidation, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
