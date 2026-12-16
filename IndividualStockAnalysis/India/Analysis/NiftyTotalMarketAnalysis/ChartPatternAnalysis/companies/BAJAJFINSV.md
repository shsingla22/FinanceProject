# BAJAJFINSV — Bajaj Finserv Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 15 sessions; pivot ₹1,990.00 is 4.8% above the last close ₹1,899.50.** Does not qualify — fails clear uptrend, upper half, above 10wk, handle drop, rs in base, rs recovery.

![weekly chart with the general market](../charts/BAJAJFINSV.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock -8.2%, Nifty 500 +2.9%, Nifty 100 +1.6%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2008-05-26 (18.6 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.12x the average day of the 10 weeks before them — about the same — week by week 1.16x → 1.06x → 1.13x (mixed), while the price went +2.7%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,195,731 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 1,390,923 | 1.16x | -3.9% |
| 2026-12-11 | 5 | 1,270,220 | 1.06x | +5.0% |
| 2026-12-15 (in progress) | 2 | 1,350,620 | 1.13x | +1.8% |
| **The 3 weeks** | 12 | 1,333,912 | **1.12x** | **+2.7%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,899.50 | ₹2,118.50 | ₹1,597.00 | 10.3% | ₹1,805.38 | ₹1,845.37 | 1,222,617 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹2,118.50 | 2026-08-05 | ₹2,118.50 |
| cup low −23% ₹1,624.80 | 2026-10-28 | ₹1,624.80 |
| Pivot | 2026-11-25 | ₹1,990.00 |
| Last close | 2026-12-15 | ₹1,899.50 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 3.5% under the year's high ₹2,195.00 (2025-10-23); the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 32.7% from ₹1,597.00 (2026-04-02) to ₹2,118.50 (2026-08-05) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 2.7%; the stock's usual weekly range 4.5%); ranges 4.5%, 4.0%, 8.0%, 7.0%, 7.2%, 1.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 90.7% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-30); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 23.3% from the left peak ₹2,118.50 (2026-08-05) to the low ₹1,624.80 (2026-10-28) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 23.3% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 23.3% against the Nifty 500's 9.8% over the same weeks: 2.4x | ✅ pass |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 6 of the cup's 14 weekly closes (42.9%) in its lower third (≤ ₹1,789.37) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 4.3 months, 2026-08-05 to 2026-12-15 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 15 sessions (3.0 weeks) from 2026-11-25 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹1,746.00 on 2026-12-07, 5.2% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 66.0% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹1,746.00 against the base's midpoint ₹1,871.65 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹1,746.00 against the 10-week average ₹1,782.32 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 12.3% from the pivot ₹1,990.00 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹1,990.00 is 6.1% below the left peak ₹2,118.50 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 23.3% down from the top, 2.8 months from the start (2026-08-05) to the low (2026-10-28) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 18.2 weeks, 2026-08-05 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-01), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 93 then 92 (first third = 100); -7.4% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 16.1% over 41 weeks (2026-02-20 → 2026-12-04) and has improved for 2 weeks since; still 10.8% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +8.5%, the Nifty 500 +5.7% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -0.6% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-25 | Flat base forming for 15 sessions; pivot ₹1,990.00 is 4.8% above the last close ₹1,899.50 | no | clear uptrend, prior uptrend, flat length, consolidation, rs recovery |
| Saucer with handle | 2026-01-06 | Breakout on 2026-07-28 over the pivot ₹1,920.50 on volume +25.9% vs normal; last close ₹1,899.50, -1.1% from the pivot | no | rounded, upper half, no wedge, breakout volume, rs recovery, rs outperform |
| Base on top of base | 2026-07-03 | Breakout on 2026-07-28 over the pivot ₹1,920.50 on volume +25.9% vs normal; last close ₹1,899.50, -1.1% from the pivot | no | clear uptrend, prior uptrend, second length, market new lows, breakout volume, consolidation, rs recovery, rs outperform |
| Double bottom | 2026-01-06 | Breakout on 2026-07-03 over the pivot ₹1,860.00 on volume +83.7% vs normal; last close ₹1,899.50, +2.1% from the pivot | no | second bottom, rs in base, rs recovery, rs outperform |
| Flat base | 2026-04-22 | Breakout on 2026-07-03 over the pivot ₹1,862.00 on volume +83.7% vs normal; last close ₹1,899.50, +2.0% from the pivot | no | clear uptrend, prior uptrend, rs recovery, rs outperform |
| Double bottom | 2026-04-22 | Breakout on 2026-07-02 over the pivot ₹1,817.60 on volume +73.5% vs normal; last close ₹1,899.50, +4.5% from the pivot | no | clear uptrend, prior uptrend, depth, base length, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
