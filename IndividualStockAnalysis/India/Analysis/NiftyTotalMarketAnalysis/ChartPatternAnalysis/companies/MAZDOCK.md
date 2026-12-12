# MAZDOCK — Mazagoan Dock Shipbuilders Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Double bottom: Breakout on 2026-08-26 over the pivot ₹2,597.00 on volume +105.1% vs normal; last close ₹1,948.00, -25.0% from the pivot.** Does not qualify — fails clear uptrend, vs market.

**§11:** -25.0% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/MAZDOCK.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock -26.5%, Nifty 500 +2.0%, Nifty Midcap 150 +2.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2020-10-12 (6.2 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.27x the average day of the 10 weeks before them — heavier — week by week 1.21x → 1.38x → 1.11x (mixed), while the price went +5.8%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (877,964 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 1,064,127 | 1.21x | +2.6% |
| 2026-12-04 | 5 | 1,215,778 | 1.38x | +2.4% |
| 2026-12-08 (in progress) | 2 | 973,774 | 1.11x | +0.7% |
| **The 3 weeks** | 11 | 1,116,632 | **1.27x** | **+5.8%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,948.00 | ₹2,810.00 | ₹1,687.50 | 30.7% | ₹1,903.08 | ₹2,244.08 | 943,136 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹2,810.00 | 2026-04-29 | ₹2,810.00 |
| 1st bottom | 2026-06-11 | ₹2,315.10 |
| middle of the W | 2026-07-03 | ₹2,597.00 |
| 2nd bottom -1.9% | 2026-07-30 | ₹2,270.10 |
| Pivot | 2026-07-03 | ₹2,597.00 |
| Breakout | 2026-08-26 | ₹2,625.00 |
| Last close | 2026-12-08 | ₹1,948.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 25.6% under the year's high ₹3,775.00 (2025-05-29) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 36.6% from ₹2,057.40 (2026-03-30) to ₹2,810.00 (2026-04-29) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 4.3%; the stock's usual weekly range 7.2%); ranges 5.5%, 8.2%, 4.6%, 3.2%, 5.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-24) traded 45.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-08-07); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 19.2% from the peak ₹2,810.00 (2026-04-29) to the low ₹2,270.10 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 19.2% against the Nifty 500's 4.7% over the same weeks: 4.1x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 3.9 months, 2026-04-29 to 2026-08-26 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹2,270.10 (2026-07-30) is -1.9% against the first ₹2,315.10 (2026-06-11) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹2,597.00 (2026-07-03) is 7.6% below the peak ₹2,810.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹2,597.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | +105.1% against the 50-day average on 2026-08-26 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹2,625.00, +1.1% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 19.2% down from the top, 3.0 months from the start (2026-04-29) to the second bottom (2026-07-30) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 16.4 weeks, 2026-04-29 to 2026-08-25 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-05-22, 2026-07-10), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 95 then 95 (first third = 100); -8.3% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 24.4% over 23 weeks (2025-09-19 → 2026-02-27) and has improved for 26 weeks since; still 13.0% under its high | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-08-25: the stock +9.3%, the Nifty 500 -0.1% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +10.1% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2025-11-20 | Breakout on 2026-04-21 over the pivot ₹2,635.90 on volume +3.3% vs normal; last close ₹1,948.00, -26.1% from the pivot | no | clear uptrend, vs market, breakout volume, rs recovery, rs outperform |
| Double bottom | 2026-02-01 | Breakout on 2026-04-16 over the pivot ₹2,560.00 on volume -9.1% vs normal; last close ₹1,948.00, -23.9% from the pivot | no | clear uptrend, base length, breakout volume, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
