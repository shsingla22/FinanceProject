# APOLLO — Apollo Micro Systems Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 6 sessions; pivot ₹465.80 is 7.4% above the last close ₹433.70.** Does not qualify — fails vs market, rounded, base length, shakeout, upper half, rs in base.

![weekly chart with the general market](../charts/APOLLO.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +65.6%, Nifty 500 +1.6%, Nifty Smallcap 250 +9.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2018-01-22 (8.9 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings). It made its 52-week low ₹179.50 on 2026-03-30, with the Nifty 500 in a correction, and is +141.6% off it, above a rising 10-week average: a newcomer bouncing back (§12).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.78x the average day of the 10 weeks before them — about the same — week by week 0.69x → 0.90x → 0.73x (mixed), while the price went +1.4%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (11,294,223 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 7,747,638 | 0.69x | +1.8% |
| 2026-12-04 | 5 | 10,208,859 | 0.90x | +2.8% |
| 2026-12-11 | 5 | 8,282,314 | 0.73x | -3.1% |
| **The 3 weeks** | 14 | 8,817,601 | **0.78x** | **+1.4%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹433.70 | ₹478.00 | ₹179.50 | 9.3% | ₹423.35 | ₹407.59 | 11,086,919 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹478.00 | 2026-11-13 | ₹478.00 |
| cup low −14% ₹413.20 | 2026-11-25 | ₹413.20 |
| Pivot | 2026-12-04 | ₹465.80 |
| Last close | 2026-12-11 | ₹433.70 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 166.3% from ₹179.50 (2026-03-30) to ₹478.00 (2026-11-13) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 2 (range ≤ 6.2%; the stock's usual weekly range 10.4%); ranges 7.0%, 6.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 57.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 13.6% from the left peak ₹478.00 (2026-11-13) to the low ₹413.20 (2026-11-25) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 13.6% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 13.6% against the Nifty 500's 1.4% over the same weeks: 9.6x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 1 of the cup's 4 weekly closes (25.0%) in its lower third (≤ ₹434.80) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 0.9 months, 2026-11-13 to 2026-12-11 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 6 sessions (1.2 weeks) from 2026-12-04 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹430.55 on 2026-12-08, made in its first days — no later undercut | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 75.2% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹430.55 against the base's midpoint ₹445.60 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹430.55 against the 10-week average ₹424.10 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows rising, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 7.6% from the pivot ₹465.80 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹465.80 is 2.6% below the left peak ₹478.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 13.6% down from the top, 0.4 months from the start (2026-11-13) to the low (2026-11-25) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.0 weeks, 2026-11-13 to 2026-12-11 — a square box (4–7 weeks, 13.6% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-13), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 97 then 95 (first third = 100); -10.7% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 10.7% under its 52-week high (2026-11-13) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-11: the stock +13.6%, the Nifty 500 +9.6% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -1.7% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-11-13 | Right side of the W forming for 20 sessions; pivot ₹465.80 is 7.4% above the last close ₹433.70 | no | depth, vs market, base length, second bottom, rs in base |
| Flat base | 2026-11-13 | Flat base forming for 20 sessions; pivot ₹478.00 is 10.2% above the last close ₹433.70 | no | flat length, rs in base |
| Base on top of base | 2026-10-16 | Breakout on 2026-11-11 over the pivot ₹447.00 on volume +207.6% vs normal; last close ₹433.70, -3.0% from the pivot | no | on top, second length, market new lows, consolidation, rs in base, rs recovery |
| Cup with handle | 2026-09-09 | Breakout on 2026-10-07 over the pivot ₹414.40 on volume +48.2% vs normal; last close ₹433.70, +4.7% from the pivot | no | vs market, rounded, base length, shakeout, upper half, above 10wk, consolidation |
| Double bottom | 2026-07-03 | Breakout on 2026-10-07 over the pivot ₹414.40 on volume +48.2% vs normal; last close ₹433.70, +4.7% from the pivot | no | vs market, shakeout, upper half, above 10wk |
| Cup with handle | 2026-06-03 | Breakout on 2026-07-03 over the pivot ₹444.40 on volume +49.1% vs normal; last close ₹433.70, -2.4% from the pivot | no | clear uptrend, vs market, rounded, base length, upper half, handle drop, consolidation |
| Double bottom | 2026-06-03 | Breakout on 2026-07-03 over the pivot ₹444.40 on volume +49.1% vs normal; last close ₹433.70, -2.4% from the pivot | no | clear uptrend, vs market, base length, consolidation |
| High tight flag | 2026-06-03 | Breakout on 2026-07-03 over the pivot ₹446.90 on volume +49.1% vs normal; last close ₹433.70, -3.0% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, flag volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
