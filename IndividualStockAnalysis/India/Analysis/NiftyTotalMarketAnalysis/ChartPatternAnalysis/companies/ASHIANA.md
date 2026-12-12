# ASHIANA — ASHIANA HOUSING LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 54 sessions; pivot ₹414.35 is 18.8% above the last close ₹348.75.** Does not qualify — fails vs market, handle length, upper half, above 10wk, handle drop, rs recovery, rs outperform.

![weekly chart with the general market](../charts/ASHIANA.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 923). It ranks 923 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +17.2%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2011-06-29 (15.4 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.70x the average day of the 10 weeks before them — lighter — week by week 1.07x → 0.54x → 0.34x (falling), while the price went -2.4%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (74,494 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 79,449 | 1.07x | +1.1% |
| 2026-12-04 | 5 | 40,323 | 0.54x | -4.3% |
| 2026-12-08 (in progress) | 2 | 25,175 | 0.34x | +0.9% |
| **The 3 weeks** | 11 | 51,796 | **0.70x** | **-2.4%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹348.75 | ₹435.90 | ₹272.25 | 20.0% | ₹353.82 | ₹365.92 | 50,650 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹435.90 | 2026-07-21 | ₹435.90 |
| cup low −24% ₹332.95 | 2026-09-16 | ₹332.95 |
| Pivot | 2026-09-21 | ₹414.35 |
| Last close | 2026-12-08 | ₹348.75 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 61.8% from ₹269.45 (2025-11-11) to ₹435.90 (2026-07-21) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 4.1%; the stock's usual weekly range 6.9%); ranges 15.4%, 9.0%, 3.1%, 8.2%, 6.6%, 2.8% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-04) traded 13.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 23.6% from the left peak ₹435.90 (2026-07-21) to the low ₹332.95 (2026-09-16) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 23.6% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 23.6% against the Nifty 500's 5.6% over the same weeks: 4.2x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 5 of the cup's 10 weekly closes (50.0%) in its lower third (≤ ₹367.27) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 4.6 months, 2026-07-21 to 2026-12-08 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 54 sessions (10.8 weeks) from 2026-09-21 | ❌ **fail** |
| Handle · core | The handle has a downward shakeout. | low ₹334.00 on 2026-10-30, 6.1% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 9.1% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹334.00 against the base's midpoint ₹384.42 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹334.00 against the 10-week average ₹361.99 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 19.4% from the pivot ₹414.35 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹414.35 is 4.9% below the left peak ₹435.90 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 23.6% down from the top, 1.9 months from the start (2026-07-21) to the low (2026-09-16) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 19.4 weeks, 2026-07-21 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-08-14), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 103 then 94 (first third = 100); -14.9% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 18.3% over 10 weeks (2026-10-01 → 2026-12-08) and has improved for 0 weeks since; still 18.3% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock -3.0%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -6.7% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-09-21 | Handle forming for 23 sessions; pivot ₹390.00 is 11.8% above the last close ₹348.75 | no | vs market, base length, shakeout, upper half, above 10wk, handle drop, rs in base, rs recovery, rs outperform |
| Cup with handle | 2026-11-05 | Handle forming for 20 sessions; pivot ₹383.00 is 9.8% above the last close ₹348.75 | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, rs in base, rs recovery, rs outperform |
| Double bottom | 2026-11-05 | Right side of the W forming for 23 sessions; pivot ₹373.00 is 7.0% above the last close ₹348.75 (another base of the same kind, from 2026-09-21, forming too) | no | clear uptrend, vs market, base length, upper half, above 10wk, rs in base, rs recovery, rs outperform |
| Base on top of base | 2026-06-16 | Second base forming for 121 sessions; pivot ₹435.90 is 25.0% above the last close ₹348.75 | no | on top, rs in base, rs recovery, rs outperform |
| Double bottom | 2026-07-21 | Breakout on 2026-09-21 over the pivot ₹399.00 on volume +414.7% vs normal; last close ₹348.75, -12.6% from the pivot | no | vs market, base length, second bottom, rs in base |
| Double bottom | 2026-05-08 | Breakout on 2026-06-16 over the pivot ₹378.05 on volume +91.8% vs normal; last close ₹348.75, -7.8% from the pivot — since fallen below the base's last low | no | vs market, base length, shakeout, upper half, above 10wk, no wedge |
| Flat base | 2026-04-08 | Breakout on 2026-05-07 over the pivot ₹352.95 on volume +302.9% vs normal; last close ₹348.75, -1.2% from the pivot | no | clear uptrend, flat length, consolidation |
| Base on top of base | 2026-02-11 | Breakout on 2026-05-07 over the pivot ₹362.75 on volume +302.9% vs normal; last close ₹348.75, -3.9% from the pivot | no | clear uptrend, prior uptrend |
| Cup with handle | 2026-04-08 | Breakout on 2026-05-04 over the pivot ₹347.20 on volume -54.8% vs normal; last close ₹348.75, +0.4% from the pivot | no | clear uptrend, vs market, rounded, base length, shakeout, upper half, no wedge, breakout volume, consolidation |
| Double bottom | 2025-08-26 | Breakout on 2026-02-11 over the pivot ₹313.95 on volume +21014.1% vs normal; last close ₹348.75, +11.1% from the pivot | no | clear uptrend, vs market, second bottom, handle length, upper half, above 10wk, handle drop, rs recovery, rs outperform |
| Flat base | 2025-11-13 | Breakout on 2026-02-11 over the pivot ₹313.95 on volume +21014.1% vs normal; last close ₹348.75, +11.1% from the pivot | no | clear uptrend, prior uptrend, three bottoms, rs recovery, rs outperform |
| Double bottom | 2025-11-13 | Breakout on 2026-02-09 over the pivot ₹300.25 on volume +148.5% vs normal; last close ₹348.75, +16.2% from the pivot | no | clear uptrend, prior uptrend, vs market, second bottom, three bottoms, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
