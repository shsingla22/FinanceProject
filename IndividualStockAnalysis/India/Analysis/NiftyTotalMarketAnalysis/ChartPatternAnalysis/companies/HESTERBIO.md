# HESTERBIO — HESTER BIOSCIENCES LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 90 sessions; pivot ₹2,548.00 is 12.5% above the last close ₹2,264.60.** Does not qualify — fails vs market, upper half, above 10wk, handle drop, rs in base.

![weekly chart with the general market](../charts/HESTERBIO.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,205). It ranks 1,205 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +37.6%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2015-03-13 (11.7 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"). It made its 52-week low ₹1,239.30 on 2026-03-30, with the Nifty 500 in a correction, and is +82.7% off it, above a rising 10-week average: a newcomer bouncing back (§12).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.70x the average day of the 10 weeks before them — lighter — week by week 0.82x → 0.72x → 0.41x (falling), while the price went -2.8%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (4,293 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 3,500 | 0.82x | -2.6% |
| 2026-12-04 | 5 | 3,093 | 0.72x | +1.0% |
| 2026-12-08 (in progress) | 2 | 1,781 | 0.41x | -1.2% |
| **The 3 weeks** | 11 | 3,002 | **0.70x** | **-2.8%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,264.60 | ₹2,683.60 | ₹1,239.30 | 15.6% | ₹2,248.56 | ₹2,229.40 | 4,117 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹2,683.60 | 2026-07-30 | ₹2,683.60 |
| 1st bottom | 2026-09-01 | ₹2,182.00 |
| middle of the W | 2026-09-04 | ₹2,540.90 |
| 2nd bottom -2.4% | 2026-09-16 | ₹2,130.00 |
| Pivot | 2026-11-05 | ₹2,548.00 |
| Last close | 2026-12-08 | ₹2,264.60 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 116.5% from ₹1,239.30 (2026-03-30) to ₹2,683.60 (2026-07-30) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 4.1%; the stock's usual weekly range 6.8%); ranges 12.6%, 3.9%, 6.8%, 7.8%, 6.9%, 3.2% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-25) traded 15.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 20.6% from the peak ₹2,683.60 (2026-07-30) to the low ₹2,130.00 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 20.6% against the Nifty 500's 5.6% over the same weeks: 3.7x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 4.3 months, 2026-07-30 to 2026-12-08 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹2,130.00 (2026-09-16) is -2.4% against the first ₹2,182.00 (2026-09-01) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹2,540.90 (2026-09-04) is 5.3% below the peak ₹2,683.60 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | a handle formed: its high ₹2,548.00 (2026-11-05) is the pivot | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 23 sessions (4.6 weeks) from 2026-11-05 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹2,185.10 on 2026-11-25, 4.0% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 42.4% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹2,185.10 against the base's midpoint ₹2,406.80 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹2,185.10 against the 10-week average ₹2,219.10 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 14.2% from the pivot ₹2,548.00 | ❌ **fail** |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 20.6% down from the top, 1.6 months from the start (2026-07-30) to the second bottom (2026-09-16) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 18.0 weeks, 2026-07-30 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-09-04), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 96 then 95 (first third = 100); -11.7% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 11.7% under its 52-week high (2026-07-31) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +15.4%, the Nifty 500 +9.5% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -10.8% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-11-05 | Right side of the W forming for 23 sessions; pivot ₹2,390.00 is 5.5% above the last close ₹2,264.60 | no | vs market, base length, second bottom, upper half, rs in base |
| Base on top of base | 2026-11-05 | Second base forming for 23 sessions; pivot ₹2,548.00 is 12.5% above the last close ₹2,264.60 (the same base also meets the flat base rules) | no | market new lows, rs in base |
| Double bottom | 2026-09-04 | Breakout on 2026-11-05 over the pivot ₹2,322.10 on volume +952.2% vs normal; last close ₹2,264.60, -2.5% from the pivot | no | vs market, base length |
| Base on top of base | 2026-06-24 | Breakout on 2026-07-13 over the pivot ₹2,315.00 on volume +3043.8% vs normal; last close ₹2,264.60, -2.2% from the pivot | no | clear uptrend, second length, market new lows, consolidation, rs in base, rs recovery |
| Base on top of base | 2026-05-26 | Breakout on 2026-06-24 over the pivot ₹2,238.70 on volume +214.1% vs normal; last close ₹2,264.60, +1.2% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, market new lows |
| Saucer with handle | 2025-09-08 | Breakout on 2026-05-26 over the pivot ₹1,990.00 on volume +1113.6% vs normal; last close ₹2,264.60, +13.8% from the pivot | no | clear uptrend, saucer shallow, rounded, vs market, shakeout, no wedge, wide loose, rs recovery |
| Ascending base | 2026-04-28 | Breakout on 2026-05-26 over the pivot ₹1,990.00 on volume +1113.6% vs normal; last close ₹2,264.60, +13.8% from the pivot | no | clear uptrend, three pullbacks, market pullbacks, consolidation, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
