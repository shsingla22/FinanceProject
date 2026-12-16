# IOLCP — IOL CHEM AND PHARMA LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 25 sessions; pivot ₹214.85 is 25.6% above the last close ₹171.11.** Does not qualify — fails vs market, rounded, base length, upper half, above 10wk, handle drop, rs in base, rs recovery.

![weekly chart with the general market](../charts/IOLCP.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 765). It ranks 765 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +107.3%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2010-11-08 (16.1 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.44x the average day of the 10 weeks before them — lighter — week by week 0.56x → 0.36x → 0.35x (falling), while the price went -0.8%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (3,096,562 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 1,738,160 | 0.56x | +0.7% |
| 2026-12-11 | 5 | 1,121,040 | 0.36x | -0.2% |
| 2026-12-15 (in progress) | 2 | 1,095,564 | 0.35x | -1.3% |
| **The 3 weeks** | 12 | 1,373,927 | **0.44x** | **-0.8%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹171.11 | ₹224.00 | ₹67.19 | 23.6% | ₹179.71 | ₹170.79 | 2,703,710 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹224.00 | 2026-10-07 | ₹224.00 |
| cup low −30% ₹157.11 | 2026-10-26 | ₹157.11 |
| Pivot | 2026-11-09 | ₹214.85 |
| Last close | 2026-12-15 | ₹171.11 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 233.4% from ₹67.19 (2026-03-16) to ₹224.00 (2026-10-07) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 5.7%; the stock's usual weekly range 9.5%); ranges 15.3%, 11.2%, 7.4%, 6.0%, 6.1%, 5.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 60.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-13); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 29.9% from the left peak ₹224.00 (2026-10-07) to the low ₹157.11 (2026-10-26) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 29.9% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 29.9% against the Nifty 500's 3.8% over the same weeks: 7.9x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 2 of the cup's 6 weekly closes (33.3%) in its lower third (≤ ₹179.41) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 2.3 months, 2026-10-07 to 2026-12-15 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 25 sessions (5.0 weeks) from 2026-11-09 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹166.88 on 2026-12-14, 9.4% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 25.2% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹166.88 against the base's midpoint ₹190.56 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹166.88 against the 10-week average ₹179.39 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 22.3% from the pivot ₹214.85 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹214.85 is 4.1% below the left peak ₹224.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 29.9% down from the top, 0.6 months from the start (2026-10-07) to the low (2026-10-26) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 9.6 weeks, 2026-10-07 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 92 then 85 (first third = 100); -23.1% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 26.2% over 11 weeks (2026-10-01 → 2026-12-15) and has improved for 0 weeks since; still 26.2% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +28.2%, the Nifty 500 +5.7% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -9.9% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-09-07 | Breakout on 2026-10-07 over the pivot ₹219.04 on volume +57.7% vs normal; last close ₹171.11, -21.9% from the pivot — since fallen below the base's last low | no | short advance, consolidation |
| Cup with handle | 2026-07-15 | Breakout on 2026-08-26 over the pivot ₹178.79 on volume +196.6% vs normal; last close ₹171.11, -4.3% from the pivot | no | vs market, base length, shakeout, upper half, no wedge, handle drop, consolidation |
| Base on top of base | 2026-07-07 | Breakout on 2026-08-26 over the pivot ₹179.60 on volume +196.6% vs normal; last close ₹171.11, -4.7% from the pivot | no | clear uptrend, short advance, market new lows |
| Base on top of base | 2026-05-26 | Breakout on 2026-06-29 over the pivot ₹139.99 on volume +147.8% vs normal; last close ₹171.11, +22.2% from the pivot (the same base also meets the high tight flag and flat base rules) | no | market new lows |
| Saucer with handle | 2025-09-19 | Breakout on 2026-05-20 over the pivot ₹116.46 on volume +757.3% vs normal; last close ₹171.11, +46.9% from the pivot | no | saucer shallow, vs market, shakeout, no wedge |
| Cup with handle | 2025-11-13 | Breakout on 2026-05-07 over the pivot ₹97.79 on volume +27.8% vs normal; last close ₹171.11, +75.0% from the pivot | no | clear uptrend, vs market, shakeout, no wedge, breakout volume, rs recovery |
| Flat base | 2026-02-10 | Breakout on 2026-04-13 over the pivot ₹83.40 on volume +14.5% vs normal; last close ₹171.11, +105.2% from the pivot | no | clear uptrend, flat depth, breakout volume, rs recovery, rs outperform |
| Base on top of base | 2026-03-24 | Breakout on 2026-04-13 over the pivot ₹83.00 on volume +14.5% vs normal; last close ₹171.11, +106.2% from the pivot | no | clear uptrend, second length, market new lows, breakout volume, consolidation, rs in base, rs recovery, rs outperform |
| Double bottom | 2026-02-10 | Breakout on 2026-03-24 over the pivot ₹75.55 on volume +485.2% vs normal; last close ₹171.11, +126.5% from the pivot | no | clear uptrend, base length, second bottom, consolidation, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
