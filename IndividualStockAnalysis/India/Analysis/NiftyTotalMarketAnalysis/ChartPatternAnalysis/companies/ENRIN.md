# ENRIN — Siemens Energy India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 7 sessions; pivot ₹3,479.00 is 2.1% above the last close ₹3,409.00.** Does not qualify — fails clear uptrend, vs market, base length, shakeout, no wedge, rs recovery, rs outperform.

![weekly chart with the general market](../charts/ENRIN.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +10.0%, Nifty 500 +1.6%, Nifty 100 +0.4%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2025-06-19 (1.5 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.94x the average day of the 10 weeks before them — heavier — week by week 2.80x → 2.31x → 0.88x (falling), while the price went +15.8%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (538,890 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 1,510,246 | 2.80x | +5.4% |
| 2026-12-04 | 5 | 1,242,500 | 2.31x | +8.3% |
| 2026-12-11 | 5 | 472,708 | 0.88x | +1.5% |
| **The 3 weeks** | 14 | 1,044,074 | **1.94x** | **+15.8%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹3,409.00 | ₹3,968.00 | ₹2,115.00 | 14.1% | ₹3,024.18 | ₹3,303.23 | 711,496 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹3,408.90 | 2026-10-05 | ₹3,408.90 |
| cup low −23% ₹2,627.00 | 2026-10-23 | ₹2,627.00 |
| Pivot | 2026-12-03 | ₹3,479.00 |
| Last close | 2026-12-11 | ₹3,409.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 14.1% under the year's high ₹3,968.00 (2026-05-29) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 61.2% from ₹2,115.00 (2026-01-23) to ₹3,408.90 (2026-10-05) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 5 (range ≤ 4.2%; the stock's usual weekly range 6.9%); ranges 13.3%, 9.2%, 11.1%, 8.9%, 5.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 47.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-13, 2026-11-27, 2026-12-04); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 22.9% from the left peak ₹3,408.90 (2026-10-05) to the low ₹2,627.00 (2026-10-23) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 22.9% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 22.9% against the Nifty 500's 3.8% over the same weeks: 6.1x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 3 of the cup's 6 weekly closes (50.0%) in its lower third (≤ ₹2,887.63) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 2.2 months, 2026-10-05 to 2026-12-11 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 7 sessions (1.4 weeks) from 2026-12-03 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹3,268.00 on 2026-12-07, made in its first days — no later undercut | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 56.9% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹3,268.00 against the base's midpoint ₹3,017.95 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹3,268.00 against the 10-week average ₹3,011.78 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 6.1% from the pivot ₹3,479.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹3,479.00 is -2.1% ABOVE the left peak ₹3,408.90 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 22.9% down from the top, 0.6 months from the start (2026-10-05) to the low (2026-10-23) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 9.6 weeks, 2026-10-05 to 2026-12-11 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 2 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 96 then 104 (first third = 100); -0.8% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 28.9% over 23 weeks (2026-05-29 → 2026-11-08) and has improved for 5 weeks since; still 17.7% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-11: the stock -0.1%, the Nifty 500 +9.6% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +9.9% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-06-23 | Breakout on 2026-08-07 over the pivot ₹3,566.00 on volume +1400.7% vs normal; last close ₹3,409.00, -4.4% from the pivot | no | vs market, base length, second bottom, consolidation, rs in base, rs recovery |
| Ascending base | 2025-11-19 | Breakout on 2026-06-19 over the pivot ₹3,821.00 on volume -17.1% vs normal; last close ₹3,409.00, -10.8% from the pivot | no | higher lows, market pullbacks, breakout volume |
| Base on top of base | 2026-04-29 | Breakout on 2026-05-20 over the pivot ₹3,368.00 on volume +806.5% vs normal; last close ₹3,409.00, +1.2% from the pivot | no | clear uptrend, second length, market new lows, consolidation |
| Flat base | 2026-02-26 | Breakout on 2026-04-20 over the pivot ₹3,056.00 on volume +97.2% vs normal; last close ₹3,409.00, +11.6% from the pivot | no | clear uptrend, flat depth, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
