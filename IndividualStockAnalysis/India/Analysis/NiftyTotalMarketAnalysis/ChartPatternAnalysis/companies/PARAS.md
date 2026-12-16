# PARAS — Paras Defence and Space Technologies Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Breakout on 2026-12-04 over the pivot ₹1,444.90 on volume +3031.7% vs normal; last close ₹1,442.80, -0.1% from the pivot.** Does not qualify — fails vs market, rs in base, rs recovery.

**§11:** -0.1% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/PARAS.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +114.7%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2021-10-01 (5.2 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings). It made its 52-week low ₹580.50 on 2026-03-23, with the Nifty 500 in a correction, and is +148.5% off it, above a rising 10-week average: a newcomer bouncing back (§12).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 5.69x the average day of the 10 weeks before them — heavier — week by week 9.15x → 3.94x → 1.41x (falling), while the price went +10.8%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (687,439 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 6,290,924 | 9.15x | +17.7% |
| 2026-12-11 | 5 | 2,706,935 | 3.94x | -0.2% |
| 2026-12-15 (in progress) | 2 | 966,802 | 1.41x | -5.7% |
| **The 3 weeks** | 12 | 3,910,241 | **5.69x** | **+10.8%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,442.80 | ₹1,638.90 | ₹580.50 | 12.0% | ₹1,332.72 | ₹1,290.11 | 1,464,877 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹1,585.00 | 2026-08-21 | ₹1,585.00 |
| 1st bottom | 2026-09-16 | ₹1,252.00 |
| middle of the W | 2026-09-22 | ₹1,444.90 |
| 2nd bottom -2.9% | 2026-10-09 | ₹1,215.20 |
| Pivot | 2026-09-22 | ₹1,444.90 |
| Breakout | 2026-12-04 | ₹1,533.50 |
| Last close | 2026-12-15 | ₹1,442.80 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 173.0% from ₹580.50 (2026-03-23) to ₹1,585.00 (2026-08-21) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 5.5%; the stock's usual weekly range 9.1%); ranges 15.4%, 8.1%, 7.4%, 5.6%, 7.1%, 21.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-20) traded 25.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-30, 2026-12-04); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 23.3% from the peak ₹1,585.00 (2026-08-21) to the low ₹1,215.20 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 23.3% against the Nifty 500's 8.5% over the same weeks: 2.8x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 3.4 months, 2026-08-21 to 2026-12-04 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹1,215.20 (2026-10-09) is -2.9% against the first ₹1,252.00 (2026-09-16) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹1,444.90 (2026-09-22) is 8.8% below the peak ₹1,585.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹1,444.90 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | +3031.7% against the 50-day average on 2026-12-04 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,533.50, +6.1% over the pivot, in the lower half of the day's range | ❌ **fail** |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 23.3% down from the top, 1.6 months from the start (2026-08-21) to the second bottom (2026-10-09) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 14.2 weeks, 2026-08-21 to 2026-12-03 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-09-18), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 94 then 89 (first third = 100); -6.6% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 18.6% over 13 weeks (2026-08-21 → 2026-11-20) and has improved for 2 weeks since; still 6.6% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-03: the stock +70.6%, the Nifty 500 +7.1% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +8.4% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-10-29 | Breakout on 2026-11-30 over the pivot ₹1,329.30 on volume +308.7% vs normal; last close ₹1,442.80, +8.5% from the pivot | no | clear uptrend, depth, vs market, rounded, base length, upper half, above 10wk, rs recovery |
| Flat base | 2026-10-29 | Breakout on 2026-11-30 over the pivot ₹1,349.90 on volume +308.7% vs normal; last close ₹1,442.80, +6.9% from the pivot | no | clear uptrend, flat length, rs recovery |
| Double bottom | 2026-06-19 | Breakout on 2026-08-18 over the pivot ₹1,415.00 on volume +66.0% vs normal; last close ₹1,442.80, +2.0% from the pivot | no | vs market, base length |
| High tight flag | 2026-06-19 | Breakout on 2026-08-18 over the pivot ₹1,443.00 on volume +66.0% vs normal; last close ₹1,442.80, -0.0% from the pivot | no | pole weeks |
| Cup with handle | 2026-05-08 | Breakout on 2026-06-04 over the pivot ₹881.95 on volume +338.3% vs normal; last close ₹1,442.80, +63.6% from the pivot | no | vs market, rounded, base length, consolidation |
| Flat base | 2026-05-08 | Breakout on 2026-06-04 over the pivot ₹888.00 on volume +338.3% vs normal; last close ₹1,442.80, +62.5% from the pivot | no | flat length, flat depth, consolidation |
| Saucer with handle | 2025-07-07 | Breakout on 2026-05-07 over the pivot ₹849.50 on volume +130.8% vs normal; last close ₹1,442.80, +69.8% from the pivot | no | saucer shallow, vs market, rs recovery |
| Base on top of base | 2026-04-17 | Breakout on 2026-05-07 over the pivot ₹849.50 on volume +130.8% vs normal; last close ₹1,442.80, +69.8% from the pivot | no | second length, market new lows, consolidation, rs in base, rs recovery |
| Double bottom | 2025-07-07 | Breakout on 2026-04-17 over the pivot ₹790.00 on volume +9.7% vs normal; last close ₹1,442.80, +82.6% from the pivot | no | vs market, base length, second bottom, middle, breakout volume, rs recovery |
| Double bottom | 2025-11-14 | Breakout on 2026-03-05 over the pivot ₹716.50 on volume +411.4% vs normal; last close ₹1,442.80, +101.4% from the pivot | no | clear uptrend, vs market, rs recovery |
| Double bottom | 2026-02-01 | Breakout on 2026-03-04 over the pivot ₹688.00 on volume +2728.1% vs normal; last close ₹1,442.80, +109.7% from the pivot | no | clear uptrend, vs market, base length, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
