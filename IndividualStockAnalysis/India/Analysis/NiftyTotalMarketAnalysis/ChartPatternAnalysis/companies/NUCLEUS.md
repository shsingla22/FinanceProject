# NUCLEUS — NUCLEUS SOFTWARE EXPORTS

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 73 sessions; pivot ₹673.95 is 6.2% above the last close ₹634.45.** Does not qualify — fails clear uptrend, prior uptrend, second bottom, upper half, above 10wk, handle drop, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/NUCLEUS.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,221). It ranks 1,221 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -30.6%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2002-12-19 (24.0 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.76x the average day of the 10 weeks before them — about the same — week by week 0.51x → 0.66x → 1.52x (rising), while the price went +3.8%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (15,497 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 7,844 | 0.51x | +0.9% |
| 2026-12-04 | 5 | 10,295 | 0.66x | -2.5% |
| 2026-12-08 (in progress) | 2 | 23,544 | 1.52x | +5.6% |
| **The 3 weeks** | 11 | 11,812 | **0.76x** | **+3.8%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹634.45 | ₹999.85 | ₹591.05 | 36.5% | ₹633.63 | ₹697.76 | 15,123 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹758.90 | 2026-08-24 | ₹758.90 |
| 1st bottom | 2026-10-08 | ₹609.30 |
| middle of the W | 2026-10-16 | ₹695.00 |
| 2nd bottom +3.0% | 2026-10-23 | ₹627.30 |
| Pivot | 2026-10-27 | ₹673.95 |
| Last close | 2026-12-08 | ₹634.45 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 30.0% under the year's high ₹1,084.80 (2025-09-18) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 11.3% from ₹682.00 (2026-07-31) to ₹758.90 (2026-08-24) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.7%; the stock's usual weekly range 6.1%); ranges 6.0%, 3.6%, 4.6%, 4.1%, 4.5%, 7.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 59.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 19.7% from the peak ₹758.90 (2026-08-24) to the low ₹609.30 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 19.7% against the Nifty 500's 8.5% over the same weeks: 2.3x | ✅ pass |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 3.5 months, 2026-08-24 to 2026-12-08 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹627.30 (2026-10-23) is +3.0% against the first ₹609.30 (2026-10-08) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹695.00 (2026-10-16) is 8.4% below the peak ₹758.90 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | a handle formed: its high ₹673.95 (2026-10-27) is the pivot | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 30 sessions (6.0 weeks) from 2026-10-27 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹591.05 on 2026-12-04, 8.9% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 29.4% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹591.05 against the base's midpoint ₹684.10 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹591.05 against the 10-week average ₹634.88 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 12.3% from the pivot ₹673.95 | ❌ **fail** |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 19.7% down from the top, 2.0 months from the start (2026-08-24) to the second bottom (2026-10-23) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 14.6 weeks, 2026-08-24 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-01), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 96 then 84 (first third = 100); -17.5% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 37.6% over 44 weeks (2026-02-01 → 2026-12-04) and has improved for 1 weeks since; still 34.8% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock -8.8%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -12.4% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-10-16 | Right side of the W forming for 36 sessions; pivot ₹646.05 is 1.8% above the last close ₹634.45 | no | clear uptrend, prior uptrend, vs market, base length, second bottom, upper half, above 10wk, rs in base, rs recovery, rs outperform |
| Flat base | 2026-10-16 | Flat base forming for 36 sessions; pivot ₹695.00 is 9.5% above the last close ₹634.45 | no | clear uptrend, prior uptrend, rs in base, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
