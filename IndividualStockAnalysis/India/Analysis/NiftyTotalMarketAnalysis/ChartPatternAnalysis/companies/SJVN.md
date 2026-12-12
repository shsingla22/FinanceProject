# SJVN — SJVN Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 19 sessions; pivot ₹61.10 is 13.5% above the last close ₹53.82.** Does not qualify — fails clear uptrend, prior uptrend, vs market, rounded, upper half, above 10wk, handle drop, heavy selling, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/SJVN.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -30.4%, Nifty 500 +2.0%, Nifty Smallcap 250 +8.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2010-05-20 (16.6 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.37x the average day of the 10 weeks before them — lighter — week by week 0.41x → 0.37x → 0.27x (falling), while the price went -3.5%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (6,097,779 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 2,479,282 | 0.41x | -1.3% |
| 2026-12-04 | 5 | 2,265,588 | 0.37x | -1.7% |
| 2026-12-08 (in progress) | 2 | 1,632,082 | 0.27x | -0.5% |
| **The 3 weeks** | 11 | 2,228,112 | **0.37x** | **-3.5%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹53.82 | ₹88.80 | ₹46.08 | 39.4% | ₹54.36 | ₹63.77 | 5,825,850 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹68.33 | 2026-09-09 | ₹68.33 |
| cup low −33% ₹46.08 | 2026-10-23 | ₹46.08 |
| Pivot | 2026-11-11 | ₹61.10 |
| Last close | 2026-12-08 | ₹53.82 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 28.5% under the year's high ₹95.58 (2025-09-15) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 8.4% from ₹63.02 (2026-03-30) to ₹68.33 (2026-09-09) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 2.9%; the stock's usual weekly range 4.8%); ranges 7.7%, 5.9%, 4.2%, 3.8%, 1.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 104.7% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-30, 2026-11-08); 1 such down week(s) (2026-10-23) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 32.6% from the left peak ₹68.33 (2026-09-09) to the low ₹46.08 (2026-10-23) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 32.6% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 32.6% against the Nifty 500's 6.7% over the same weeks: 4.9x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 2 of the cup's 10 weekly closes (20.0%) in its lower third (≤ ₹53.50) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 3.0 months, 2026-09-09 to 2026-12-08 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 19 sessions (3.8 weeks) from 2026-11-11 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹53.66 on 2026-12-04, 6.1% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 29.8% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹53.66 against the base's midpoint ₹57.20 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹53.66 against the 10-week average ₹54.77 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 12.2% from the pivot ₹61.10 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹61.10 is 10.6% below the left peak ₹68.33 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 32.6% down from the top, 1.4 months from the start (2026-09-09) to the low (2026-10-23) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 12.2 weeks, 2026-09-09 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 3 down week(s) on 2x+ the 10-week average volume (2026-10-01, 2026-10-16, 2026-10-23); 2 up week(s) on such volume | ❌ **fail** |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 88 then 83 (first third = 100); -23.4% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 36.5% over 25 weeks (2026-04-30 → 2026-10-23) and has improved for 7 weeks since; still 36.4% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock -25.5%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -9.1% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-11 | Flat base forming for 19 sessions; pivot ₹61.10 is 13.5% above the last close ₹53.82 | no | clear uptrend, flat length, consolidation, rs in base, rs recovery, rs outperform |
| Double bottom | 2026-01-05 | Breakout on 2026-04-28 over the pivot ₹81.50 on volume +24.5% vs normal; last close ₹53.82, -34.0% from the pivot | no | clear uptrend, prior uptrend, vs market, breakout volume, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
