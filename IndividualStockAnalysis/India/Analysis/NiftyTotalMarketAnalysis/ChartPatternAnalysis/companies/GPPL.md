# GPPL — Gujarat Pipavav Port Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 13 sessions; pivot ₹181.89 is 8.2% above the last close ₹168.07.** Does not qualify — fails clear uptrend, prior uptrend, vs market, rounded, base length, upper half, above 10wk, rs in base, rs recovery.

![weekly chart with the general market](../charts/GPPL.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -7.6%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2010-09-09 (16.2 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.69x the average day of the 10 weeks before them — lighter — week by week 0.61x → 0.80x → 0.55x (mixed), while the price went -4.2%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,432,407 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 871,126 | 0.61x | +1.7% |
| 2026-12-04 | 5 | 1,146,952 | 0.80x | -5.8% |
| 2026-12-08 (in progress) | 2 | 789,852 | 0.55x | +0.0% |
| **The 3 weeks** | 11 | 981,724 | **0.69x** | **-4.2%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹168.07 | ₹200.09 | ₹141.55 | 16.0% | ₹168.18 | ₹160.75 | 1,300,649 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹178.67 | 2026-10-14 | ₹178.67 |
| cup low −14% ₹154.53 | 2026-10-26 | ₹154.53 |
| Pivot | 2026-11-19 | ₹181.89 |
| Last close | 2026-12-08 | ₹168.07 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 10.7% under the year's high ₹200.09 (2026-01-08) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 26.2% from ₹141.55 (2026-03-30) to ₹178.67 (2026-10-14) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.1%; the stock's usual weekly range 5.2%); ranges 5.6%, 6.0%, 6.2%, 4.7%, 7.6%, 2.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 47.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 13.5% from the left peak ₹178.67 (2026-10-14) to the low ₹154.53 (2026-10-26) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 13.5% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 13.5% against the Nifty 500's 3.8% over the same weeks: 3.6x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 2 of the cup's 4 weekly closes (50.0%) in its lower third (≤ ₹162.58) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 1.8 months, 2026-10-14 to 2026-12-08 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 13 sessions (2.6 weeks) from 2026-11-19 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹165.00 on 2026-12-07, 5.0% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 51.1% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹165.00 against the base's midpoint ₹166.60 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹165.00 against the 10-week average ₹167.91 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 9.3% from the pivot ₹181.89 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹181.89 is -1.8% ABOVE the left peak ₹178.67 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 13.5% down from the top, 0.4 months from the start (2026-10-14) to the low (2026-10-26) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 7.6 weeks, 2026-10-14 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 99 then 97 (first third = 100); -7.3% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 21.8% over 33 weeks (2025-12-19 → 2026-08-07) and has improved for 18 weeks since; still 15.4% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +9.6%, the Nifty 500 +9.5% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -4.8% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Saucer with handle | 2026-02-10 | Handle forming for 13 sessions; pivot ₹181.89 is 8.2% above the last close ₹168.07 | no | above 10wk, rs recovery |
| Base on top of base | 2026-08-26 | Second base forming for 71 sessions; pivot ₹181.89 is 8.2% above the last close ₹168.07 (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, rs recovery |
| Ascending base | 2026-05-07 | Breakout on 2026-10-14 over the pivot ₹173.80 on volume +17.4% vs normal; last close ₹168.07, -3.3% from the pivot | no | clear uptrend, prior uptrend, three pullbacks, higher lows, market pullbacks, breakout volume |
| Flat base | 2026-04-17 | Breakout on 2026-08-26 over the pivot ₹168.27 on volume +396.1% vs normal; last close ₹168.07, -0.1% from the pivot | no | clear uptrend, prior uptrend, three bottoms, rs in base, rs recovery, rs outperform |
| Double bottom | 2026-05-29 | Breakout on 2026-08-17 over the pivot ₹159.23 on volume +77.6% vs normal; last close ₹168.07, +5.6% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, base length, second bottom, rs in base, rs recovery, rs outperform |
| Base on top of base | 2025-11-07 | Breakout on 2025-12-09 over the pivot ₹187.94 on volume +20.4% vs normal; last close ₹168.07, -10.6% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, market new lows, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
