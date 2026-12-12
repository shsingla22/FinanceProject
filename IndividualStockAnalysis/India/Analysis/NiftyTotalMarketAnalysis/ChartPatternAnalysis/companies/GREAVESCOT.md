# GREAVESCOT — Greaves Cotton Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Double bottom: Breakout on 2026-11-17 over the pivot ₹240.40 on volume +487.3% vs normal; last close ₹345.25, +43.6% from the pivot.** Does not qualify — fails vs market, second bottom.

**§11 — the time to sell:** +43.6% above the pivot, its RS line at a 52-week high: "the time to sell is when the stock has advanced rapidly, is extended materially from its base and is showing high relative price strength".

![weekly chart with the general market](../charts/GREAVESCOT.png)

**The market around it.** It ranks 799 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +75.5%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2004-09-09 (22.2 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 3.03x the average day of the 10 weeks before them — heavier — week by week 5.84x → 1.70x → 0.74x (falling), while the price went +28.7%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (4,082,486 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 23,852,149 | 5.84x | +20.3% |
| 2026-12-04 | 5 | 6,943,118 | 1.70x | +7.0% |
| 2026-12-08 (in progress) | 2 | 3,025,171 | 0.74x | +0.0% |
| **The 3 weeks** | 11 | 12,379,503 | **3.03x** | **+28.7%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹345.25 | ₹366.20 | ₹119.99 | 5.7% | ₹250.84 | ₹223.31 | 6,029,181 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹271.90 | 2026-07-14 | ₹271.90 |
| 1st bottom | 2026-09-16 | ₹178.71 |
| middle of the W | 2026-09-30 | ₹240.40 |
| 2nd bottom -4.0% | 2026-10-29 | ₹171.52 |
| Pivot | 2026-09-30 | ₹240.40 |
| Breakout | 2026-11-17 | ₹243.50 |
| Last close | 2026-12-08 | ₹345.25 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 126.6% from ₹119.99 (2026-03-30) to ₹271.90 (2026-07-14) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 5.2%; the stock's usual weekly range 8.7%); ranges 18.1%, 7.5%, 12.3%, 22.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-11) traded 25.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-30, 2026-11-20); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 36.9% from the peak ₹271.90 (2026-07-14) to the low ₹171.52 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 36.9% against the Nifty 500's 10.0% over the same weeks: 3.7x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 4.1 months, 2026-07-14 to 2026-11-17 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹171.52 (2026-10-29) is -4.0% against the first ₹178.71 (2026-09-16) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹240.40 (2026-09-30) is 11.6% below the peak ₹271.90 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹240.40 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | +487.3% against the 50-day average on 2026-11-17 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹243.50, +1.3% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 36.9% down from the top, 3.5 months from the start (2026-07-14) to the second bottom (2026-10-29) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 17.4 weeks, 2026-07-14 to 2026-11-16 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 2 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-08-07, 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 100 then 99 (first third = 100); -10.2% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 27.5% over 6 weeks (2026-07-10 → 2026-08-21) and has improved for 13 weeks since; still 14.9% under its high | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-11-16: the stock +37.6%, the Nifty 500 +5.4% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +1.3% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Ascending base | 2026-03-25 | Breakout on 2026-06-19 over the pivot ₹195.95 on volume +115.8% vs normal; last close ₹345.25, +76.2% from the pivot | no | clear uptrend, prior uptrend, market pullbacks, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
