# SWANDEF — SWAN DEFENCE N HEVY IND L

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 12 sessions; pivot ₹2,979.90 is 13.1% above the last close ₹2,634.80.** Does not qualify — fails vs market, rounded, base length, upper half, above 10wk, rs in base, rs recovery.

![weekly chart with the general market](../charts/SWANDEF.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 484). Its size segment is the Nifty Smallcap 250. Over the last year: the stock +1870.8%, Nifty 500 +10.0%, Nifty Smallcap 250 +18.3%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2025-01-20 (1.9 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.53x the average day of the 10 weeks before them — lighter — week by week 0.38x → 0.73x → 0.33x (mixed), while the price went -7.9%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (16,479 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 6,282 | 0.38x | -2.4% |
| 2026-12-04 | 5 | 11,953 | 0.73x | -2.6% |
| 2026-12-08 (in progress) | 2 | 5,456 | 0.33x | -3.1% |
| **The 3 weeks** | 11 | 8,710 | **0.53x** | **-7.9%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,634.80 | ₹3,020.00 | ₹133.69 | 12.8% | ₹2,774.15 | ₹2,497.68 | 13,667 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹3,020.00 | 2026-10-13 | ₹3,020.00 |
| cup low −16% ₹2,535.60 | 2026-10-30 | ₹2,535.60 |
| Pivot | 2026-11-20 | ₹2,979.90 |
| Last close | 2026-12-08 | ₹2,634.80 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 7889.4% from ₹37.80 (2025-01-21) to ₹3,020.00 (2026-10-13) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 3 tight week(s) of the last 6 (range ≤ 5.3%; the stock's usual weekly range 8.9%); ranges 12.1%, 4.8%, 10.2%, 5.0%, 6.4%, 3.4% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 71.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 16.0% from the left peak ₹3,020.00 (2026-10-13) to the low ₹2,535.60 (2026-10-30) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 16.0% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 16.0% against the Nifty 500's 3.8% over the same weeks: 4.2x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 1 of the cup's 4 weekly closes (25.0%) in its lower third (≤ ₹2,697.07) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 1.8 months, 2026-10-13 to 2026-12-08 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 12 sessions (2.4 weeks) from 2026-11-20 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹2,626.00 on 2026-12-03, 5.4% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 30.3% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹2,626.00 against the base's midpoint ₹2,777.80 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹2,626.00 against the 10-week average ₹2,781.90 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 11.9% from the pivot ₹2,979.90 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹2,979.90 is 1.3% below the left peak ₹3,020.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 16.0% down from the top, 0.6 months from the start (2026-10-13) to the low (2026-10-30) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 7.8 weeks, 2026-10-13 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-30), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 94 then 89 (first third = 100); -18.0% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 18.0% over 8 weeks (2026-10-16 → 2026-12-08) and has improved for 0 weeks since; still 18.0% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +30.2%, the Nifty 500 +9.5% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -9.7% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-10-13 | Flat base forming for 39 sessions; pivot ₹3,020.00 is 14.6% above the last close ₹2,634.80 | no | flat depth, rs in base, rs recovery |
| Base on top of base | 2026-09-23 | Breakout on 2026-10-09 over the pivot ₹2,814.90 on volume +52.4% vs normal; last close ₹2,634.80, -6.4% from the pivot | no | second length, consolidation |
| Base on top of base | 2026-08-07 | Breakout on 2026-09-23 over the pivot ₹2,769.90 on volume +61.1% vs normal; last close ₹2,634.80, -4.9% from the pivot (the same base also meets the flat base rules) | no | consolidation |
| Cup with handle | 2026-03-16 | Breakout on 2026-07-23 over the pivot ₹2,420.00 on volume -14.5% vs normal; last close ₹2,634.80, +8.9% from the pivot | no | vs market, rounded, no wedge, breakout volume, heavy selling |
| Base on top of base | 2026-07-02 | Breakout on 2026-07-23 over the pivot ₹2,420.00 on volume -14.5% vs normal; last close ₹2,634.80, +8.9% from the pivot | no | clear uptrend, second length, market new lows, breakout volume, consolidation |
| Base on top of base | 2026-06-01 | Breakout on 2026-06-25 over the pivot ₹2,207.90 on volume +11.4% vs normal; last close ₹2,634.80, +19.3% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, second length, market new lows, breakout volume, consolidation |
| Cup with handle | 2026-06-01 | Breakout on 2026-06-22 over the pivot ₹2,076.50 on volume +92.4% vs normal; last close ₹2,634.80, +26.9% from the pivot | no | clear uptrend, vs market, rounded, base length, shakeout, upper half, no wedge, consolidation |
| Flat base | 2026-04-16 | Breakout on 2026-05-29 over the pivot ₹1,990.00 on volume -11.6% vs normal; last close ₹2,634.80, +32.4% from the pivot | no | clear uptrend, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
