# POWERMECH — Power Mech Projects Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-12-03 over the pivot ₹2,489.20 on volume +49.0% vs normal; last close ₹2,472.20, -0.7% from the pivot.** Does not qualify — fails clear uptrend, vs market, rounded, base length, shakeout, above 10wk, no wedge, rs recovery, rs outperform.

**§11:** -0.7% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/POWERMECH.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +4.6%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2015-08-26 (11.3 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"). It made its 52-week low ₹1,717.70 on 2026-03-30, with the Nifty 500 in a correction, and is +43.9% off it, above a rising 10-week average: a newcomer bouncing back (§12).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.99x the average day of the 10 weeks before them — about the same — week by week 0.52x → 1.34x → 1.06x (mixed), while the price went +2.1%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (56,475 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 29,536 | 0.52x | -0.3% |
| 2026-12-04 | 5 | 75,564 | 1.34x | +4.7% |
| 2026-12-08 (in progress) | 2 | 59,644 | 1.06x | -2.2% |
| **The 3 weeks** | 11 | 55,932 | **0.99x** | **+2.1%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,472.20 | ₹3,007.50 | ₹1,717.70 | 17.8% | ₹2,374.18 | ₹2,496.72 | 59,370 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹2,535.00 | 2026-09-30 | ₹2,535.00 |
| cup low −18% ₹2,066.20 | 2026-10-26 | ₹2,066.20 |
| Pivot | 2026-11-11 | ₹2,489.20 |
| Breakout | 2026-12-03 | ₹2,519.60 |
| Last close | 2026-12-08 | ₹2,472.20 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 15.8% under the year's high ₹3,009.00 (2025-09-23) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 47.6% from ₹1,717.70 (2026-03-30) to ₹2,535.00 (2026-09-30) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 5 (range ≤ 4.5%; the stock's usual weekly range 7.5%); ranges 12.3%, 6.7%, 5.8%, 5.0%, 6.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 61.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-13); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 18.5% from the left peak ₹2,535.00 (2026-09-30) to the low ₹2,066.20 (2026-10-26) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 18.5% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 18.5% against the Nifty 500's 3.8% over the same weeks: 4.9x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 2 of the cup's 6 weekly closes (33.3%) in its lower third (≤ ₹2,222.47) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 2.1 months, 2026-09-30 to 2026-12-03 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 15 sessions (3.0 weeks) from 2026-11-11 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹2,329.40 on 2026-11-20, -0.0% under its first days' low | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 53.6% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹2,329.40 against the base's midpoint ₹2,300.60 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹2,329.40 against the 10-week average ₹2,358.27 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 6.4% from the pivot ₹2,489.20 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹2,489.20 is 1.8% below the left peak ₹2,535.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +49.0% against the 50-day average on 2026-12-03 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹2,519.60, +1.2% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 18.5% down from the top, 0.9 months from the start (2026-09-30) to the low (2026-10-26) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 8.6 weeks, 2026-09-30 to 2026-12-02 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 94 then 94 (first third = 100); -9.7% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 20.0% over 20 weeks (2026-06-12 → 2026-10-30) and has improved for 5 weeks since; still 17.1% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-02: the stock -1.1%, the Nifty 500 +6.8% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +3.2% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-08-31 | Breakout on 2026-12-03 over the pivot ₹2,514.70 on volume +49.0% vs normal; last close ₹2,472.20, -1.7% from the pivot | no | clear uptrend, vs market, second bottom, handle length, upper half, above 10wk, no wedge, handle drop, rs recovery, rs outperform |
| Flat base | 2026-11-11 | Breakout on 2026-12-03 over the pivot ₹2,489.20 on volume +49.0% vs normal; last close ₹2,472.20, -0.7% from the pivot | no | clear uptrend, flat length, consolidation, rs recovery, rs outperform |
| Cup with handle | 2026-05-08 | Breakout on 2026-06-12 over the pivot ₹2,679.00 on volume +369.2% vs normal; last close ₹2,472.20, -7.7% from the pivot — since fallen below the base's last low | no | clear uptrend, depth, vs market, rounded, base length, shakeout, upper half, no wedge, rs recovery |
| Flat base | 2026-05-08 | Breakout on 2026-06-12 over the pivot ₹2,679.00 on volume +369.2% vs normal; last close ₹2,472.20, -7.7% from the pivot | no | clear uptrend, flat length, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
