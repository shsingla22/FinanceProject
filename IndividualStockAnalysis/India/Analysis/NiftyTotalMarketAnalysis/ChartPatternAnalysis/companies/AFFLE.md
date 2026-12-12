# AFFLE — Affle 3i Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 228 sessions; pivot ₹1,716.70 is 7.1% above the last close ₹1,603.00.** Does not qualify — fails clear uptrend, base length, second bottom, heavy selling, rs outperform.

![weekly chart with the general market](../charts/AFFLE.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -3.3%, Nifty 500 +2.0%, Nifty Smallcap 250 +8.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2019-08-08 (7.3 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings). It made its 52-week low ₹1,251.30 on 2026-03-23, with the Nifty 500 in a correction, and is +28.1% off it, above a rising 10-week average: a newcomer bouncing back (§12).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.56x the average day of the 10 weeks before them — lighter — week by week 0.56x → 0.63x → 0.40x (mixed), while the price went +0.2%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (287,488 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 161,612 | 0.56x | +2.8% |
| 2026-12-04 | 5 | 182,073 | 0.63x | -1.8% |
| 2026-12-08 (in progress) | 2 | 114,736 | 0.40x | -0.7% |
| **The 3 weeks** | 11 | 162,389 | **0.56x** | **+0.2%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,603.00 | ₹1,829.10 | ₹1,251.30 | 12.4% | ₹1,517.40 | ₹1,529.38 | 280,405 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹1,829.10 | 2026-01-06 | ₹1,829.10 |
| 1st bottom | 2026-03-23 | ₹1,251.30 |
| middle of the W | 2026-08-24 | ₹1,748.20 |
| 2nd bottom +2.5% | 2026-10-26 | ₹1,283.00 |
| Pivot | 2026-11-30 | ₹1,716.70 |
| Last close | 2026-12-08 | ₹1,603.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 16.3% under the year's high ₹2,185.90 (2025-09-22) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 46.8% from ₹1,246.00 (2025-04-07) to ₹1,829.10 (2026-01-06) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 4.2%; the stock's usual weekly range 6.9%); ranges 20.5%, 5.0%, 5.3%, 3.3%, 8.3%, 3.3% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 30.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-03-27, 2026-07-31, 2026-11-08); 2 such down week(s) (2026-05-15, 2026-09-04) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 31.6% from the peak ₹1,829.10 (2026-01-06) to the low ₹1,251.30 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 31.6% against the Nifty 500's 14.0% over the same weeks: 2.3x | ✅ pass |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 11.0 months, 2026-01-06 to 2026-12-08 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹1,283.00 (2026-10-26) is +2.5% against the first ₹1,251.30 (2026-03-23) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹1,748.20 (2026-08-24) is 4.4% below the peak ₹1,829.10 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | a handle formed: its high ₹1,716.70 (2026-11-30) is the pivot | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 7 sessions (1.4 weeks) from 2026-11-30 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹1,583.20 on 2026-12-04, 1.4% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 32.0% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹1,583.20 against the base's midpoint ₹1,540.20 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹1,583.20 against the 10-week average ₹1,502.06 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 7.8% from the pivot ₹1,716.70 (a big base: up to 15.0% allowed) | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 31.6% down from the top, 9.6 months from the start (2026-01-06) to the second bottom (2026-10-26) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 45.6 weeks, 2026-01-06 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 3 down week(s) on 2x+ the 10-week average volume (2026-02-27, 2026-05-15, 2026-09-04); 2 up week(s) on such volume | ❌ **fail** |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-02-27, 2026-10-09), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 99 then 101 (first third = 100); -13.2% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 21.8% over 7 weeks (2026-01-09 → 2026-02-27) and has improved for 41 weeks since; still 13.2% under its high | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +7.1%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +7.7% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-05 | Flat base forming for 23 sessions; pivot ₹1,716.70 is 7.1% above the last close ₹1,603.00 | no | clear uptrend, flat length, rs in base, rs outperform |
| Cup with handle | 2026-02-11 | Breakout on 2026-08-20 over the pivot ₹1,720.10 on volume -39.6% vs normal; last close ₹1,603.00, -6.8% from the pivot | no | clear uptrend, shakeout, no wedge, breakout volume, heavy selling |
| Base on top of base | 2026-05-11 | Breakout on 2026-08-20 over the pivot ₹1,720.10 on volume -39.6% vs normal; last close ₹1,603.00, -6.8% from the pivot (the same base also meets the base on top of base and flat base rules) | no | clear uptrend, prior uptrend, market new lows, breakout volume |
| Cup with handle | 2026-05-11 | Breakout on 2026-07-28 over the pivot ₹1,590.00 on volume +2012.5% vs normal; last close ₹1,603.00, +0.8% from the pivot | no | clear uptrend, vs market, base length, upper half, above 10wk, rs recovery, rs outperform |
| Base on top of base | 2026-07-13 | Breakout on 2026-07-28 over the pivot ₹1,590.00 on volume +2012.5% vs normal; last close ₹1,603.00, +0.8% from the pivot (the same base also meets the ascending base rules) | no | clear uptrend, second length, market new lows, consolidation, rs recovery, rs outperform |
| Double bottom | 2026-05-11 | Breakout on 2026-07-13 over the pivot ₹1,535.00 on volume +265.6% vs normal; last close ₹1,603.00, +4.4% from the pivot | no | clear uptrend, vs market, base length, upper half, above 10wk, rs in base, rs recovery, rs outperform |
| Flat base | 2026-04-17 | Breakout on 2026-05-11 over the pivot ₹1,532.60 on volume +2473.5% vs normal; last close ₹1,603.00, +4.6% from the pivot | no | clear uptrend, prior uptrend, flat length, consolidation, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
