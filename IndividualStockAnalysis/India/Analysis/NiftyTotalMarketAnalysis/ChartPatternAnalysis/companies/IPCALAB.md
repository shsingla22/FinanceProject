# IPCALAB — Ipca Laboratories Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 8 sessions; pivot ₹1,865.00 is 4.5% above the last close ₹1,784.30.** Does not qualify — fails vs market, rounded, base length, above 10wk, consolidation, rs in base, rs recovery.

![weekly chart with the general market](../charts/IPCALAB.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +23.0%, Nifty 500 +2.9%, Nifty Midcap 150 +4.2%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1995-02-08 (31.8 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.71x the average day of the 10 weeks before them — heavier — week by week 2.83x → 0.58x → 1.74x (mixed), while the price went +0.1%: **heavier volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (269,254 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 762,696 | 2.83x | +1.4% |
| 2026-12-11 | 5 | 157,097 | 0.58x | +0.3% |
| 2026-12-15 (in progress) | 2 | 468,336 | 1.74x | -1.6% |
| **The 3 weeks** | 12 | 461,303 | **1.71x** | **+0.1%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,784.30 | ₹2,038.00 | ₹1,361.70 | 12.4% | ₹1,856.98 | ₹1,820.18 | 318,381 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹2,012.00 | 2026-11-05 | ₹2,012.00 |
| cup low −28% ₹1,458.40 | 2026-11-27 | ₹1,458.40 |
| Pivot | 2026-12-04 | ₹1,865.00 |
| Last close | 2026-12-15 | ₹1,784.30 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 1.3% under the year's high ₹2,038.00 (2026-09-18); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 58.7% from ₹1,268.00 (2025-10-31) to ₹2,012.00 (2026-11-05) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 3.7%; the stock's usual weekly range 6.2%); ranges 7.4%, 4.2%, 3.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 46.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-12-04); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 27.5% from the left peak ₹2,012.00 (2026-11-05) to the low ₹1,458.40 (2026-11-27) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 27.5% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 27.5% against the Nifty 500's 1.4% over the same weeks: 19.5x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 0 of the cup's 5 weekly closes (0.0%) in its lower third (≤ ₹1,642.93) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 1.3 months, 2026-11-05 to 2026-12-15 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 8 sessions (1.6 weeks) from 2026-12-04 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹1,760.00 on 2026-12-14, 1.3% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 48.6% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹1,760.00 against the base's midpoint ₹1,735.20 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹1,760.00 against the 10-week average ₹1,855.32 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 5.6% from the pivot ₹1,865.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹1,865.00 is 7.3% below the left peak ₹2,012.00 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 27.5% down from the top, 0.7 months from the start (2026-11-05) to the low (2026-11-27) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 5.6 weeks, 2026-11-05 to 2026-12-15 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-27), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 94 then 93 (first third = 100); -10.7% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 19.1% over 8 weeks (2026-10-23 → 2026-12-15) and has improved for 0 weeks since; still 19.1% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +13.2%, the Nifty 500 +5.7% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -10.7% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-07-16 | Second base forming for 105 sessions; pivot ₹2,038.00 is 14.2% above the last close ₹1,784.30 | no | on top, rs recovery |
| Cup with handle | 2026-05-20 | Breakout on 2026-06-30 over the pivot ₹1,670.00 on volume +232.3% vs normal; last close ₹1,784.30, +6.8% from the pivot | no | vs market, rounded, base length, upper half, above 10wk, no wedge |
| Base on top of base | 2026-01-09 | Breakout on 2026-06-30 over the pivot ₹1,678.30 on volume +232.3% vs normal; last close ₹1,784.30, +6.3% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, three bottoms |
| Base on top of base | 2025-11-14 | Breakout on 2026-01-09 over the pivot ₹1,550.00 on volume +115.2% vs normal; last close ₹1,784.30, +15.1% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, market new lows, rs recovery |
| Base on top of base | 2025-11-17 | Breakout on 2026-01-08 over the pivot ₹1,521.50 on volume +53.4% vs normal; last close ₹1,784.30, +17.3% from the pivot | no | clear uptrend, market new lows, rs recovery |
| Double bottom | 2025-11-14 | Breakout on 2026-01-07 over the pivot ₹1,487.90 on volume +47.5% vs normal; last close ₹1,784.30, +19.9% from the pivot | no | clear uptrend, depth, vs market, base length, rs in base, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
