# MRPL — Mangalore Refinery & Petrochemicals Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 29 sessions; pivot ₹190.72 is 17.5% above the last close ₹162.37.** Does not qualify — fails clear uptrend, vs market, rounded, base length, upper half, above 10wk, handle drop, rs in base, rs outperform.

![weekly chart with the general market](../charts/MRPL.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +2.1%, Nifty 500 +2.0%, Nifty Smallcap 250 +8.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2005-01-07 (21.9 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.25x the average day of the 10 weeks before them — lighter — week by week 0.31x → 0.23x → 0.21x (falling), while the price went -7.5%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (13,699,134 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 4,264,286 | 0.31x | -5.6% |
| 2026-12-04 | 5 | 3,140,834 | 0.23x | -2.6% |
| 2026-12-08 (in progress) | 2 | 2,810,012 | 0.21x | +0.6% |
| **The 3 weeks** | 11 | 3,489,212 | **0.25x** | **-7.5%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹162.37 | ₹212.31 | ₹136.02 | 23.5% | ₹170.05 | ₹165.79 | 12,697,083 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹191.49 | 2026-10-15 | ₹191.49 |
| cup low −17% ₹159.00 | 2026-10-26 | ₹159.00 |
| Pivot | 2026-10-28 | ₹190.72 |
| Last close | 2026-12-08 | ₹162.37 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 9.8% under the year's high ₹212.31 (2026-03-06); the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 40.8% from ₹136.02 (2026-01-12) to ₹191.49 (2026-10-15) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 4 tight week(s) of the last 6 (range ≤ 5.5%; the stock's usual weekly range 9.1%); ranges 9.8%, 3.6%, 3.7%, 8.4%, 3.6%, 3.3% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 27.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-30); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 17.0% from the left peak ₹191.49 (2026-10-15) to the low ₹159.00 (2026-10-26) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 17.0% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 17.0% against the Nifty 500's 3.8% over the same weeks: 4.5x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 1 of the cup's 3 weekly closes (33.3%) in its lower third (≤ ₹169.83) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 1.8 months, 2026-10-15 to 2026-12-08 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 29 sessions (5.8 weeks) from 2026-10-28 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹160.60 on 2026-12-07, 5.8% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 19.4% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹160.60 against the base's midpoint ₹175.25 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹160.60 against the 10-week average ₹170.20 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 15.8% from the pivot ₹190.72 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹190.72 is 0.4% below the left peak ₹191.49 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 17.0% down from the top, 0.4 months from the start (2026-10-15) to the low (2026-10-26) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 7.4 weeks, 2026-10-15 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 96 then 87 (first third = 100); -13.8% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 30.4% over 12 weeks (2026-03-06 → 2026-05-29) and has improved for 28 weeks since; still 27.2% under its high | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +7.1%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -15.5% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Saucer with handle | 2026-04-24 | Handle forming for 60 sessions; pivot ₹191.90 is 18.2% above the last close ₹162.37 | no | saucer shallow, vs market, handle length, upper half, above 10wk, handle drop, rs outperform |
| Double bottom | 2026-10-15 | Right side of the W forming for 37 sessions; pivot ₹190.72 is 17.5% above the last close ₹162.37 | no | clear uptrend, vs market, base length, second bottom, rs in base, rs outperform |
| Base on top of base | 2026-07-16 | Second base forming for 100 sessions; pivot ₹191.90 is 18.2% above the last close ₹162.37 (the same base also meets the base on top of base and flat base rules) | no | rs outperform |
| Base on top of base | 2026-10-14 | Second base forming for 38 sessions; pivot ₹191.49 is 17.9% above the last close ₹162.37 | no | on top, market new lows, rs in base, rs outperform |
| Double bottom | 2026-09-10 | Breakout on 2026-10-07 over the pivot ₹180.80 on volume +101.8% vs normal; last close ₹162.37, -10.2% from the pivot | no | vs market, base length, consolidation, rs outperform |
| Cup with handle | 2026-07-23 | Breakout on 2026-08-11 over the pivot ₹176.30 on volume +317.3% vs normal; last close ₹162.37, -7.9% from the pivot | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, consolidation, rs in base, rs recovery, rs outperform |
| Double bottom | 2026-04-24 | Breakout on 2026-07-16 over the pivot ₹171.25 on volume +2358.7% vs normal; last close ₹162.37, -5.2% from the pivot | no | vs market, base length, second bottom, upper half, above 10wk, handle drop, rs in base, rs recovery |
| Flat base | 2026-06-15 | Breakout on 2026-07-16 over the pivot ₹171.25 on volume +2358.7% vs normal; last close ₹162.37, -5.2% from the pivot | no | clear uptrend, flat length, flat depth, consolidation, rs recovery |
| Base on top of base | 2026-02-09 | Breakout on 2026-02-25 over the pivot ₹198.50 on volume +11.4% vs normal; last close ₹162.37, -18.2% from the pivot — since fallen below the base's last low | no | second length, market new lows, breakout volume, consolidation |
| Base on top of base | 2025-11-17 | Breakout on 2026-02-09 over the pivot ₹190.67 on volume +78.6% vs normal; last close ₹162.37, -14.8% from the pivot | no | clear uptrend, on top |
| Double bottom | 2025-11-17 | Breakout on 2026-01-29 over the pivot ₹164.00 on volume +396.1% vs normal; last close ₹162.37, -1.0% from the pivot | no | vs market, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
