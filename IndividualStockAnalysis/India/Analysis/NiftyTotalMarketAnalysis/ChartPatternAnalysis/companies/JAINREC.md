# JAINREC — Jain Resource Recycling Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 52 sessions; pivot ₹299.50 is 9.1% above the last close ₹274.50.** Does not qualify — fails clear uptrend, prior uptrend, depth, vs market, base length, upper half, above 10wk, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/JAINREC.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -27.7%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2025-10-01 (1.2 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.38x the average day of the 10 weeks before them — lighter — week by week 0.54x → 0.31x → 0.24x (falling), while the price went -4.7%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,213,761 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 659,784 | 0.54x | -2.7% |
| 2026-12-04 | 5 | 377,904 | 0.31x | -2.3% |
| 2026-12-08 (in progress) | 2 | 293,700 | 0.24x | +0.1% |
| **The 3 weeks** | 11 | 465,096 | **0.38x** | **-4.7%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹274.50 | ₹593.95 | ₹264.30 | 53.8% | ₹282.45 | ₹309.88 | 710,159 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹308.30 | 2026-09-23 | ₹308.30 |
| 1st bottom | 2026-09-29 | ₹277.10 |
| middle of the W | 2026-10-07 | ₹300.90 |
| 2nd bottom +0.1% | 2026-10-21 | ₹277.50 |
| Pivot | 2026-11-18 | ₹299.50 |
| Last close | 2026-12-08 | ₹274.50 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 48.1% under the year's high ₹593.95 (2026-05-08) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 24.5% from ₹247.57 (2025-10-01) to ₹308.30 (2026-09-23) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 3 tight week(s) of the last 6 (range ≤ 6.1%; the stock's usual weekly range 10.2%); ranges 8.8%, 3.5%, 8.9%, 6.9%, 4.2%, 2.1% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-13) traded 25.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 10.1% from the peak ₹308.30 (2026-09-23) to the low ₹277.10 | ❌ **fail** |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 10.1% against the Nifty 500's 3.6% over the same weeks: 2.8x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 2.5 months, 2026-09-23 to 2026-12-08 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹277.50 (2026-10-21) is +0.1% against the first ₹277.10 (2026-09-29) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹300.90 (2026-10-07) is 2.4% below the peak ₹308.30 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | a handle formed: its high ₹299.50 (2026-11-18) is the pivot | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 14 sessions (2.8 weeks) from 2026-11-18 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹272.55 on 2026-11-25, 2.3% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 27.2% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹272.55 against the base's midpoint ₹292.70 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹272.55 against the 10-week average ₹284.47 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 9.0% from the pivot ₹299.50 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 10.1% down from the top, 0.9 months from the start (2026-09-23) to the second bottom (2026-10-21) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 10.4 weeks, 2026-09-23 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-09-25), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 96 then 89 (first third = 100); -10.9% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 55.0% over 30 weeks (2026-05-15 → 2026-12-08) and has improved for 0 weeks since; still 55.0% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock -19.1%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -8.3% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-09-23 | Flat base forming for 52 sessions; pivot ₹308.30 is 12.3% above the last close ₹274.50 | no | clear uptrend, prior uptrend, three bottoms, rs in base, rs recovery, rs outperform |
| Base on top of base | 2026-03-24 | Breakout on 2026-05-07 over the pivot ₹481.75 on volume +363.3% vs normal; last close ₹274.50, -43.0% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | market new lows, rs recovery |
| Double bottom | 2025-11-18 | Breakout on 2026-03-18 over the pivot ₹435.00 on volume +108.3% vs normal; last close ₹274.50, -36.9% from the pivot | no | vs market, second bottom |
| Flat base | 2026-01-05 | Breakout on 2026-03-18 over the pivot ₹437.95 on volume +108.3% vs normal; last close ₹274.50, -37.3% from the pivot — since fallen below the base's last low | no | flat depth |
| Double bottom | 2026-01-05 | Breakout on 2026-03-11 over the pivot ₹427.00 on volume -24.8% vs normal; last close ₹274.50, -35.7% from the pivot | no | vs market, base length, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
