# WELENT — Welspun Enterprises Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 22 sessions; pivot ₹741.90 is 8.0% above the last close ₹687.00.** Does not qualify — fails vs market, rounded, base length, upper half, above 10wk, no wedge, rs in base, rs recovery.

![weekly chart with the general market](../charts/WELENT.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +31.2%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2004-11-04 (22.1 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.30x the average day of the 10 weeks before them — lighter — week by week 0.24x → 0.39x → 0.19x (mixed), while the price went +0.1%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (501,396 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 121,188 | 0.24x | +0.9% |
| 2026-12-04 | 5 | 194,382 | 0.39x | -1.9% |
| 2026-12-08 (in progress) | 2 | 96,118 | 0.19x | +1.1% |
| **The 3 weeks** | 11 | 149,900 | **0.30x** | **+0.1%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹687.00 | ₹841.90 | ₹412.00 | 18.4% | ₹686.15 | ₹650.23 | 276,890 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹841.90 | 2026-09-21 | ₹841.90 |
| cup low −27% ₹611.70 | 2026-10-26 | ₹611.70 |
| Pivot | 2026-11-06 | ₹741.90 |
| Last close | 2026-12-08 | ₹687.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 104.3% from ₹412.00 (2026-03-30) to ₹841.90 (2026-09-21) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.9%; the stock's usual weekly range 6.6%); ranges 17.7%, 5.3%, 8.7%, 4.2%, 8.2%, 3.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 32.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 27.3% from the left peak ₹841.90 (2026-09-21) to the low ₹611.70 (2026-10-26) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 27.3% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 27.3% against the Nifty 500's 6.6% over the same weeks: 4.2x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 2 of the cup's 7 weekly closes (28.6%) in its lower third (≤ ₹688.43) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 2.6 months, 2026-09-21 to 2026-12-08 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 22 sessions (4.4 weeks) from 2026-11-06 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹660.15 on 2026-11-19, 2.2% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 24.1% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹660.15 against the base's midpoint ₹726.80 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹660.15 against the 10-week average ₹709.10 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 11.0% from the pivot ₹741.90 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹741.90 is 11.9% below the left peak ₹841.90 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 27.3% down from the top, 1.1 months from the start (2026-09-21) to the low (2026-10-26) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 10.8 weeks, 2026-09-21 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 88 then 86 (first third = 100); -15.3% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 21.6% over 11 weeks (2026-09-18 → 2026-12-04) and has improved for 1 weeks since; still 21.5% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +29.4%, the Nifty 500 +9.5% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +0.0% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-06 | Flat base forming for 22 sessions; pivot ₹741.90 is 8.0% above the last close ₹687.00 | no | clear uptrend, flat length, rs in base, rs recovery |
| Base on top of base | 2026-09-04 | Second base forming for 64 sessions; pivot ₹841.90 is 22.5% above the last close ₹687.00 | no | short advance, rs in base, rs recovery |
| Base on top of base | 2026-06-30 | Breakout on 2026-08-25 over the pivot ₹654.00 on volume +114.5% vs normal; last close ₹687.00, +5.0% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, market new lows |
| Double bottom | 2026-07-16 | Breakout on 2026-08-21 over the pivot ₹616.95 on volume +1578.1% vs normal; last close ₹687.00, +11.4% from the pivot | no | vs market, base length, second bottom, rs in base |
| Base on top of base | 2026-04-29 | Breakout on 2026-06-18 over the pivot ₹566.80 on volume +201.0% vs normal; last close ₹687.00, +21.2% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, market new lows, consolidation |
| Cup with handle | 2026-04-30 | Breakout on 2026-06-04 over the pivot ₹530.20 on volume +133.7% vs normal; last close ₹687.00, +29.6% from the pivot | no | clear uptrend, vs market, rounded, base length, consolidation |
| Double bottom | 2026-02-10 | Breakout on 2026-04-21 over the pivot ₹487.00 on volume -35.9% vs normal; last close ₹687.00, +41.1% from the pivot | no | clear uptrend, base length, second bottom, breakout volume, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
