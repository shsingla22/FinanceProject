# TRIDENT — Trident Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Breakout on 2026-12-10 over the pivot ₹27.34 on volume +2867.1% vs normal; last close ₹26.20, -4.2% from the pivot.** Does not qualify — fails clear uptrend, base length, three bottoms, rs in base, rs recovery, rs outperform.

**§11:** -4.2% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/TRIDENT.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -5.4%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2001-02-21 (25.8 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 5.97x the average day of the 10 weeks before them — heavier — week by week 0.64x → 11.26x → 6.07x (mixed), while the price went +10.6%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (10,705,453 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 6,897,928 | 0.64x | +1.4% |
| 2026-12-11 | 5 | 120,584,416 | 11.26x | +11.2% |
| 2026-12-15 (in progress) | 2 | 64,973,352 | 6.07x | -1.9% |
| **The 3 weeks** | 12 | 63,946,535 | **5.97x** | **+10.6%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹26.20 | ₹30.94 | ₹20.15 | 15.3% | ₹23.55 | ₹24.13 | 24,845,096 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹30.94 | 2026-02-03 | ₹30.94 |
| 1st bottom | 2026-03-17 | ₹21.98 |
| middle of the W | 2026-07-03 | ₹27.34 |
| 2nd bottom -1.7% | 2026-10-09 | ₹21.60 |
| Pivot | 2026-07-03 | ₹27.34 |
| Breakout | 2026-12-10 | ₹27.90 |
| Last close | 2026-12-15 | ₹26.20 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 10.6% under the year's high ₹34.62 (2025-05-21) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 33.9% from ₹23.11 (2025-04-07) to ₹30.94 (2026-02-03) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 3.9%; the stock's usual weekly range 6.5%); ranges 16.9%, 2.7%, 3.2%, 6.2%, 4.6%, 17.5% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-01) traded 20.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08, 2026-12-11); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 30.2% from the peak ₹30.94 (2026-02-03) to the low ₹21.60 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 30.2% against the Nifty 500's 13.7% over the same weeks: 2.2x | ✅ pass |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 10.2 months, 2026-02-03 to 2026-12-10 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹21.60 (2026-10-09) is -1.7% against the first ₹21.98 (2026-03-17) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹27.34 (2026-07-03) is 11.6% below the peak ₹30.94 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹27.34 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | +2867.1% against the 50-day average on 2026-12-10 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹27.90, +2.0% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 30.2% down from the top, 8.1 months from the start (2026-02-03) to the second bottom (2026-10-09) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 42.0 weeks, 2026-02-03 to 2026-12-09 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-07-24); 4 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 3 bottom(s) in the lowest quarter of the base (weeks to 2026-03-06, 2026-05-22, 2026-09-04), each after a weekly close back above its midpoint and 3+ weeks after the one before | ❌ **fail** |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 96 then 89 (first third = 100); -12.1% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 19.1% over 37 weeks (2026-02-06 → 2026-10-23) and has improved for 7 weeks since; still 12.1% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-09: the stock +4.4%, the Nifty 500 +8.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +7.5% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-07-03 | Breakout on 2026-12-09 over the pivot ₹25.19 on volume +1103.5% vs normal; last close ₹26.20, +4.0% from the pivot | no | clear uptrend, prior uptrend, vs market, rounded, shakeout, upper half, no wedge, rs in base, rs recovery, rs outperform |
| Flat base | 2026-11-03 | Breakout on 2026-12-09 over the pivot ₹25.19 on volume +1103.5% vs normal; last close ₹26.20, +4.0% from the pivot | no | clear uptrend, prior uptrend, rs recovery, rs outperform |
| Double bottom | 2026-11-03 | Breakout on 2026-12-08 over the pivot ₹24.17 on volume -36.2% vs normal; last close ₹26.20, +8.4% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, base length, breakout volume, rs recovery, rs outperform |
| Double bottom | 2026-05-07 | Breakout on 2026-06-18 over the pivot ₹25.40 on volume +230.9% vs normal; last close ₹26.20, +3.1% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, rs recovery, rs outperform |
| Double bottom | 2026-01-08 | Breakout on 2026-02-03 over the pivot ₹28.20 on volume +681.3% vs normal; last close ₹26.20, -7.1% from the pivot (2 other bases of the same kind, from 2025-09-22, 2025-10-23, broke out the same day) | no | clear uptrend, prior uptrend, vs market, base length, consolidation, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
