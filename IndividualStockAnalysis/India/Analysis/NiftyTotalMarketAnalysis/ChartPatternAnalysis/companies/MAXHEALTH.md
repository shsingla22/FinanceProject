# MAXHEALTH — Max Healthcare Institute Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Double bottom: Breakout on 2026-06-25 over the pivot ₹1,111.00 on volume +116.9% vs normal; last close ₹1,072.20, -3.5% from the pivot (another base of the same kind, from 2025-11-24, broke out the same day).** Does not qualify — fails clear uptrend, prior uptrend, second bottom, rs recovery.

**§11:** -3.5% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/MAXHEALTH.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock -4.1%, Nifty 500 +2.0%, Nifty Midcap 150 +2.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2020-08-21 (6.3 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings). It made its 52-week low ₹797.00 on 2026-10-22, with the Nifty 500 in a correction, and is +34.5% off it, above a rising 10-week average: a newcomer bouncing back (§12).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.78x the average day of the 10 weeks before them — about the same — week by week 0.97x → 0.78x → 0.38x (falling), while the price went -0.8%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (4,136,854 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 4,005,747 | 0.97x | -0.9% |
| 2026-12-04 | 5 | 3,230,489 | 0.78x | +1.5% |
| 2026-12-08 (in progress) | 2 | 1,576,072 | 0.38x | -1.4% |
| **The 3 weeks** | 11 | 3,211,598 | **0.78x** | **-0.8%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,072.20 | ₹1,167.90 | ₹797.00 | 8.2% | ₹959.02 | ₹1,014.54 | 4,313,053 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹1,112.55 | 2026-02-26 | ₹1,112.55 |
| 1st bottom | 2026-04-07 | ₹903.00 |
| middle of the W | 2026-05-21 | ₹1,111.00 |
| 2nd bottom +1.9% | 2026-06-02 | ₹919.80 |
| Pivot | 2026-05-21 | ₹1,111.00 |
| Breakout | 2026-06-25 | ₹1,123.35 |
| Last close | 2026-12-08 | ₹1,072.20 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 15.4% under the year's high ₹1,314.30 (2025-07-04) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 19.1% from ₹933.80 (2026-02-02) to ₹1,112.55 (2026-02-26) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 3.6%; the stock's usual weekly range 6.0%); ranges 6.1%, 6.5%, 8.4%, 6.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-04-30) traded 45.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-04-10); 2 such down week(s) (2026-05-22, 2026-05-29) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 18.8% from the peak ₹1,112.55 (2026-02-26) to the low ₹903.00 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 18.8% against the Nifty 500's 12.5% over the same weeks: 1.5x | ✅ pass |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 3.9 months, 2026-02-26 to 2026-06-25 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹919.80 (2026-06-02) is +1.9% against the first ₹903.00 (2026-04-07) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹1,111.00 (2026-05-21) is 0.1% below the peak ₹1,112.55 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹1,111.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | +116.9% against the 50-day average on 2026-06-25 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,123.35, +1.1% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 18.8% down from the top, 3.2 months from the start (2026-02-26) to the second bottom (2026-06-02) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 15.6 weeks, 2026-02-26 to 2026-06-24 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-03-20), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 96 then 98 (first third = 100); -0.8% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 23.4% over 44 weeks (2025-07-25 → 2026-05-29) and has improved for 4 weeks since; still 15.9% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-06-24: the stock +4.9%, the Nifty 500 -1.6% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +0.4% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-02-26 | Breakout on 2026-06-25 over the pivot ₹1,112.55 on volume +116.9% vs normal; last close ₹1,072.20, -3.6% from the pivot | no | clear uptrend, prior uptrend, flat depth, rs recovery |
| Base on top of base | 2026-05-21 | Breakout on 2026-06-25 over the pivot ₹1,111.00 on volume +116.9% vs normal; last close ₹1,072.20, -3.5% from the pivot | no | clear uptrend, prior uptrend, on top, market new lows, consolidation, rs recovery |
| Cup with handle | 2026-02-26 | Breakout on 2026-05-11 over the pivot ₹1,029.10 on volume -0.4% vs normal; last close ₹1,072.20, +4.2% from the pivot | no | clear uptrend, prior uptrend, rounded, base length, shakeout, upper half, above 10wk, no wedge, breakout volume, rs in base, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
