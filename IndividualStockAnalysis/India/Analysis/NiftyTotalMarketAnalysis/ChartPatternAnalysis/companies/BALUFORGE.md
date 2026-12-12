# BALUFORGE — Balu Forge Industries Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 10 sessions; pivot ₹540.00 is 5.2% above the last close ₹513.40.** Does not qualify — fails clear uptrend, vs market, rounded, base length, upper half, above 10wk, rs in base, rs recovery.

![weekly chart with the general market](../charts/BALUFORGE.png)

**The market around it.** It ranks 760 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -17.2%, Nifty 500 +1.6%, Nifty Microcap 250 +11.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2024-04-29 (2.6 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.91x the average day of the 10 weeks before them — about the same — week by week 0.88x → 0.67x → 1.18x (mixed), while the price went -0.4%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (784,281 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 687,497 | 0.88x | +2.8% |
| 2026-12-04 | 5 | 523,674 | 0.67x | -2.0% |
| 2026-12-11 | 5 | 923,485 | 1.18x | -1.1% |
| **The 3 weeks** | 14 | 713,270 | **0.91x** | **-0.4%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹513.40 | ₹667.00 | ₹341.05 | 23.0% | ₹496.68 | ₹492.85 | 781,139 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹555.95 | 2026-11-13 | ₹555.95 |
| cup low −12% ₹488.00 | 2026-11-23 | ₹488.00 |
| Pivot | 2026-11-30 | ₹540.00 |
| Last close | 2026-12-11 | ₹513.40 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 16.6% under the year's high ₹667.00 (2025-12-16) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 63.0% from ₹341.05 (2026-01-29) to ₹555.95 (2026-11-13) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 3 (range ≤ 6.4%; the stock's usual weekly range 10.7%); ranges 8.8%, 5.7%, 7.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 63.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 12.2% from the left peak ₹555.95 (2026-11-13) to the low ₹488.00 (2026-11-23) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 12.2% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 12.2% against the Nifty 500's 1.4% over the same weeks: 8.6x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 0 of the cup's 3 weekly closes (0.0%) in its lower third (≤ ₹510.65) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 0.9 months, 2026-11-13 to 2026-12-11 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 10 sessions (2.0 weeks) from 2026-11-30 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹494.75 on 2026-12-11, 5.1% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 51.4% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹494.75 against the base's midpoint ₹521.98 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹494.75 against the 10-week average ₹496.68 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 8.4% from the pivot ₹540.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹540.00 is 2.9% below the left peak ₹555.95 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 12.2% down from the top, 0.3 months from the start (2026-11-13) to the low (2026-11-23) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.0 weeks, 2026-11-13 to 2026-12-11 — a square box (4–7 weeks, 12.2% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-27), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 98 then 95 (first third = 100); -8.6% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 27.5% over 8 weeks (2026-08-28 → 2026-10-23) and has improved for 7 weeks since; still 21.9% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-11: the stock +20.1%, the Nifty 500 +9.6% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +4.9% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-11-13 | Right side of the W forming for 20 sessions; pivot ₹540.00 is 5.2% above the last close ₹513.40 | no | clear uptrend, vs market, base length, second bottom, rs in base, rs recovery |
| Flat base | 2026-11-13 | Flat base forming for 20 sessions; pivot ₹555.95 is 8.3% above the last close ₹513.40 | no | clear uptrend, flat length, rs in base, rs recovery |
| Double bottom | 2026-05-04 | Breakout on 2026-08-18 over the pivot ₹513.40 on volume +386.4% vs normal; last close ₹513.40, +0.0% from the pivot | no | clear uptrend, vs market |
| Flat base | 2026-06-23 | Breakout on 2026-08-14 over the pivot ₹487.40 on volume +1434.6% vs normal; last close ₹513.40, +5.3% from the pivot | no | clear uptrend, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
