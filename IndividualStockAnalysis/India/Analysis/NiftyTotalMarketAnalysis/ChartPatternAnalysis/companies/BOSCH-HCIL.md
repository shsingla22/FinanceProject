# BOSCH-HCIL — BOSCH HOME COMFRT IND LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 16 sessions; pivot ₹1,821.00 is 9.5% above the last close ₹1,663.20.** Does not qualify — fails vs market, rounded, base length, upper half, above 10wk, rs in base, rs recovery.

![weekly chart with the general market](../charts/BOSCH-HCIL.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 841). It ranks 841 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +17.3%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2000-01-03 (26.9 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.61x the average day of the 10 weeks before them — lighter — week by week 0.97x → 0.34x → 0.36x (mixed), while the price went -3.5%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (43,860 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 42,365 | 0.97x | -0.8% |
| 2026-12-11 | 5 | 15,008 | 0.34x | -3.3% |
| 2026-12-15 (in progress) | 2 | 15,929 | 0.36x | +0.5% |
| **The 3 weeks** | 12 | 26,560 | **0.61x** | **-3.5%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,663.20 | ₹2,037.00 | ₹1,021.30 | 18.4% | ₹1,719.62 | ₹1,617.68 | 33,597 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹2,037.00 | 2026-10-08 | ₹2,037.00 |
| cup low −22% ₹1,585.00 | 2026-10-26 | ₹1,585.00 |
| Pivot | 2026-11-23 | ₹1,821.00 |
| Last close | 2026-12-15 | ₹1,663.20 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 99.5% from ₹1,021.30 (2026-03-30) to ₹2,037.00 (2026-10-08) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 4.0%; the stock's usual weekly range 6.7%); ranges 6.3%, 6.1%, 6.9%, 8.0%, 5.6%, 3.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 102.3% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 22.2% from the left peak ₹2,037.00 (2026-10-08) to the low ₹1,585.00 (2026-10-26) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 22.2% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 22.2% against the Nifty 500's 3.8% over the same weeks: 5.9x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 2 of the cup's 6 weekly closes (33.3%) in its lower third (≤ ₹1,735.67) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 2.2 months, 2026-10-08 to 2026-12-15 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 16 sessions (3.2 weeks) from 2026-11-23 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹1,642.00 on 2026-12-15, 3.6% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 24.1% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹1,642.00 against the base's midpoint ₹1,811.00 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹1,642.00 against the 10-week average ₹1,719.62 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 9.8% from the pivot ₹1,821.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹1,821.00 is 10.6% below the left peak ₹2,037.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 22.2% down from the top, 0.6 months from the start (2026-10-08) to the low (2026-10-26) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 9.4 weeks, 2026-10-08 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 91 then 85 (first third = 100); -24.1% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 24.6% over 9 weeks (2026-10-09 → 2026-12-11) and has improved for 1 weeks since; still 24.1% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +23.6%, the Nifty 500 +5.7% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -7.5% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-23 | Flat base forming for 16 sessions; pivot ₹1,821.00 is 9.5% above the last close ₹1,663.20 | no | clear uptrend, flat length, consolidation, rs recovery |
| Flat base | 2026-09-07 | Breakout on 2026-09-29 over the pivot ₹1,891.30 on volume +262.3% vs normal; last close ₹1,663.20, -12.1% from the pivot | no | flat length, consolidation |
| Base on top of base | 2026-08-20 | Breakout on 2026-09-04 over the pivot ₹1,808.90 on volume +29.1% vs normal; last close ₹1,663.20, -8.1% from the pivot | no | clear uptrend, short advance, second length, market new lows, breakout volume, consolidation |
| Saucer with handle | 2025-08-08 | Breakout on 2026-08-19 over the pivot ₹1,745.00 on volume -30.3% vs normal; last close ₹1,663.20, -4.7% from the pivot | no | clear uptrend, prior uptrend, saucer shallow, rounded, vs market, no wedge, breakout volume, wide loose |
| Double bottom | 2026-05-12 | Breakout on 2026-08-05 over the pivot ₹1,440.00 on volume +118.4% vs normal; last close ₹1,663.20, +15.5% from the pivot | no | clear uptrend, vs market, second bottom, rs recovery |
| Base on top of base | 2026-04-28 | Breakout on 2026-08-05 over the pivot ₹1,499.00 on volume +118.4% vs normal; last close ₹1,663.20, +11.0% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, on top, market new lows, rs in base, rs recovery |
| Cup with handle | 2026-02-11 | Breakout on 2026-04-23 over the pivot ₹1,395.00 on volume -20.7% vs normal; last close ₹1,663.20, +19.2% from the pivot | no | clear uptrend, prior uptrend, rounded, base length, shakeout, above 10wk, no wedge, breakout volume, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
