# COROMANDEL — Coromandel International Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Breakout on 2026-12-15 over the pivot ₹2,054.00 on volume +165.6% vs normal; last close ₹2,109.50, +2.7% from the pivot.** Does not qualify — fails clear uptrend, prior uptrend, vs market, base length, shakeout, upper half, no wedge, rs outperform.

**§11:** +2.7% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/COROMANDEL.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock -10.9%, Nifty 500 +2.9%, Nifty Midcap 150 +4.2%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1995-05-31 (31.5 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.91x the average day of the 10 weeks before them — about the same — week by week 0.71x → 0.74x → 1.85x (rising), while the price went +7.6%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (272,533 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 193,535 | 0.71x | -0.4% |
| 2026-12-11 | 5 | 200,351 | 0.74x | +2.1% |
| 2026-12-15 (in progress) | 2 | 504,568 | 1.85x | +5.8% |
| **The 3 weeks** | 12 | 248,214 | **0.91x** | **+7.6%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,109.50 | ₹2,499.00 | ₹1,651.10 | 15.6% | ₹1,896.55 | ₹1,933.72 | 263,351 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹2,197.90 | 2026-04-10 | ₹2,197.90 |
| 1st bottom | 2026-06-08 | ₹1,706.50 |
| middle of the W | 2026-08-04 | ₹2,129.90 |
| 2nd bottom -3.2% | 2026-10-09 | ₹1,651.10 |
| Pivot | 2026-11-11 | ₹2,054.00 |
| Breakout | 2026-12-15 | ₹2,109.50 |
| Last close | 2026-12-15 | ₹2,109.50 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 19.2% under the year's high ₹2,718.90 (2025-07-31) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 20.9% from ₹1,818.10 (2026-03-23) to ₹2,197.90 (2026-04-10) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 4.1%; the stock's usual weekly range 6.8%); ranges 14.1%, 4.7%, 4.2%, 5.7%, 3.8%, 7.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 56.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-13); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 24.9% from the peak ₹2,197.90 (2026-04-10) to the low ₹1,651.10 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 24.9% against the Nifty 500's 9.2% over the same weeks: 2.7x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 8.2 months, 2026-04-10 to 2026-12-15 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹1,651.10 (2026-10-09) is -3.2% against the first ₹1,706.50 (2026-06-08) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹2,129.90 (2026-08-04) is 3.1% below the peak ₹2,197.90 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | a handle formed: its high ₹2,054.00 (2026-11-11) is the pivot | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 23 sessions (4.6 weeks) from 2026-11-11 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹1,893.90 on 2026-12-02, -2.2% under its first days' low | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 56.6% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹1,893.90 against the base's midpoint ₹1,924.50 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹1,893.90 against the 10-week average ₹1,831.35 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 7.8% from the pivot ₹2,054.00 (a big base: up to 15.0% allowed) | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | +165.6% against the 50-day average on 2026-12-15 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹2,109.50, +2.7% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 24.9% down from the top, 6.0 months from the start (2026-04-10) to the second bottom (2026-10-09) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 33.8 weeks, 2026-04-10 to 2026-12-14 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-08-28); 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-05-22, 2026-10-01), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 101 then 94 (first third = 100); -12.3% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 21.8% over 22 weeks (2025-12-26 → 2026-05-29) and has improved for 29 weeks since; still 14.6% under its high | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-14: the stock +6.9%, the Nifty 500 +7.2% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +8.8% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-11-11 | Breakout on 2026-12-15 over the pivot ₹2,054.00 on volume +165.6% vs normal; last close ₹2,109.50, +2.7% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, market new lows, rs outperform |
| Cup with handle | 2026-09-18 | Breakout on 2026-11-05 over the pivot ₹1,850.00 on volume +57.3% vs normal; last close ₹2,109.50, +14.0% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, upper half, above 10wk, no wedge, consolidation, rs outperform |
| Double bottom | 2026-09-18 | Breakout on 2026-11-05 over the pivot ₹1,850.00 on volume +57.3% vs normal; last close ₹2,109.50, +14.0% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, consolidation, rs outperform |
| Cup with handle | 2026-04-10 | Breakout on 2026-08-03 over the pivot ₹2,102.90 on volume -42.2% vs normal; last close ₹2,109.50, +0.3% from the pivot | no | clear uptrend, prior uptrend, vs market, rounded, no wedge, breakout volume, rs recovery, rs outperform |
| Double bottom | 2026-02-18 | Breakout on 2026-08-03 over the pivot ₹2,102.90 on volume -42.2% vs normal; last close ₹2,109.50, +0.3% from the pivot | no | clear uptrend, upper half, no wedge, breakout volume, rs recovery, rs outperform |
| Flat base | 2026-06-16 | Breakout on 2026-08-03 over the pivot ₹2,102.90 on volume -42.2% vs normal; last close ₹2,109.50, +0.3% from the pivot | no | clear uptrend, prior uptrend, breakout volume, rs recovery, rs outperform |
| Double bottom | 2025-12-19 | Breakout on 2026-02-17 over the pivot ₹2,363.00 on volume -2.4% vs normal; last close ₹2,109.50, -10.7% from the pivot — since fallen below the base's last low | no | depth, vs market, base length, second bottom, upper half, above 10wk, breakout volume, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
