# BBL — BHARAT BIJLEE LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 9 sessions; pivot ₹2,631.90 is 8.8% above the last close ₹2,418.20.** Does not qualify — fails clear uptrend, vs market, rounded, base length, upper half, above 10wk, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/BBL.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,100). It ranks 1,100 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -13.2%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2006-11-21 (20.1 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.61x the average day of the 10 weeks before them — lighter — week by week 0.71x → 0.56x → 0.45x (falling), while the price went -1.8%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (51,736 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 36,962 | 0.71x | +3.1% |
| 2026-12-11 | 5 | 29,170 | 0.56x | -2.7% |
| 2026-12-15 (in progress) | 2 | 23,076 | 0.45x | -2.1% |
| **The 3 weeks** | 12 | 31,401 | **0.61x** | **-1.8%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,418.20 | ₹3,270.00 | ₹2,009.00 | 26.1% | ₹2,470.17 | ₹2,481.41 | 52,433 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹2,789.00 | 2026-11-12 | ₹2,789.00 |
| cup low −14% ₹2,395.50 | 2026-11-25 | ₹2,395.50 |
| Pivot | 2026-12-03 | ₹2,631.90 |
| Last close | 2026-12-15 | ₹2,418.20 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 14.7% under the year's high ₹3,270.00 (2026-04-27) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 38.8% from ₹2,009.00 (2026-10-08) to ₹2,789.00 (2026-11-12) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 3 (range ≤ 4.0%; the stock's usual weekly range 6.7%); ranges 6.2%, 6.0%, 3.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 71.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 14.1% from the left peak ₹2,789.00 (2026-11-12) to the low ₹2,395.50 (2026-11-25) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 14.1% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 14.1% against the Nifty 500's 1.4% over the same weeks: 10.0x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 2 of the cup's 4 weekly closes (50.0%) in its lower third (≤ ₹2,526.67) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 1.1 months, 2026-11-12 to 2026-12-15 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 9 sessions (1.8 weeks) from 2026-12-03 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹2,411.00 on 2026-12-15, 1.9% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 50.7% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹2,411.00 against the base's midpoint ₹2,592.25 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹2,411.00 against the 10-week average ₹2,470.17 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 8.4% from the pivot ₹2,631.90 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹2,631.90 is 5.6% below the left peak ₹2,789.00 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 14.1% down from the top, 0.4 months from the start (2026-11-12) to the low (2026-11-25) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.6 weeks, 2026-11-12 to 2026-12-15 — a square box (4–7 weeks, 14.1% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-27), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 95 then 92 (first third = 100); -12.9% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 30.6% over 22 weeks (2026-04-30 → 2026-10-01) and has improved for 11 weeks since; still 26.8% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -13.4%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -7.2% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2025-10-16 | Right side of the W forming for 288 sessions; pivot ₹3,270.00 is 35.2% above the last close ₹2,418.20 | no | clear uptrend, vs market, base length, wide loose, rs in base, rs recovery, rs outperform |
| Double bottom | 2026-11-12 | Right side of the W forming for 23 sessions; pivot ₹2,631.90 is 8.8% above the last close ₹2,418.20 | no | clear uptrend, vs market, base length, rs in base, rs recovery, rs outperform |
| Base on top of base | 2026-11-09 | Second base forming for 25 sessions; pivot ₹2,789.00 is 15.3% above the last close ₹2,418.20 (the same base also meets the flat base rules) | no | clear uptrend, market new lows, rs in base, rs recovery, rs outperform |
| Cup with handle | 2026-06-23 | Breakout on 2026-11-09 over the pivot ₹2,659.90 on volume +178.7% vs normal; last close ₹2,418.20, -9.1% from the pivot | no | clear uptrend, vs market, shakeout, upper half, rs recovery, rs outperform |
| Base on top of base | 2026-10-27 | Breakout on 2026-11-09 over the pivot ₹2,659.90 on volume +178.7% vs normal; last close ₹2,418.20, -9.1% from the pivot | no | clear uptrend, prior uptrend, second length, market new lows, consolidation, rs recovery, rs outperform |
| Flat base | 2026-08-24 | Breakout on 2026-10-15 over the pivot ₹2,460.60 on volume +276.5% vs normal; last close ₹2,418.20, -1.7% from the pivot | no | clear uptrend, prior uptrend, flat depth, rs recovery, rs outperform |
| Cup with handle | 2026-04-27 | Breakout on 2026-06-22 over the pivot ₹2,888.40 on volume +114.1% vs normal; last close ₹2,418.20, -16.3% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
