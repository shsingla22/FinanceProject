# TDPOWERSYS — TD Power Systems Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Breakout on 2026-09-11 over the pivot ₹793.50 on volume +56.9% vs normal; last close ₹617.25, -22.2% from the pivot.** Does not qualify — fails depth, vs market, base length, second bottom, consolidation.

**§11:** -22.2% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/TDPOWERSYS.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +78.0%, Nifty 500 +2.9%, Nifty Smallcap 250 +10.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2011-09-08 (15.3 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.58x the average day of the 10 weeks before them — lighter — week by week 0.72x → 0.48x → 0.48x (mixed), while the price went -0.1%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (5,973,264 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 4,283,522 | 0.72x | +10.8% |
| 2026-12-11 | 5 | 2,852,059 | 0.48x | -4.3% |
| 2026-12-15 (in progress) | 2 | 2,861,801 | 0.48x | -5.7% |
| **The 3 weeks** | 12 | 3,450,126 | **0.58x** | **-0.1%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹617.25 | ₹856.10 | ₹301.20 | 27.9% | ₹652.85 | ₹668.36 | 5,886,715 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹798.85 | 2026-08-18 | ₹798.85 |
| 1st bottom | 2026-08-20 | ₹747.70 |
| middle of the W | 2026-08-24 | ₹793.50 |
| 2nd bottom -4.1% | 2026-09-03 | ₹717.20 |
| Pivot | 2026-08-24 | ₹793.50 |
| Breakout | 2026-09-11 | ₹804.90 |
| Last close | 2026-12-15 | ₹617.25 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 242.7% from ₹233.12 (2025-08-08) to ₹798.85 (2026-08-18) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 2 (range ≤ 6.2%; the stock's usual weekly range 10.4%); ranges 10.2%, 10.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-04) traded 75.5% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 10.2% from the peak ₹798.85 (2026-08-18) to the low ₹717.20 | ❌ **fail** |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 10.2% against the Nifty 500's 1.6% over the same weeks: 6.2x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 0.8 months, 2026-08-18 to 2026-09-11 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹717.20 (2026-09-03) is -4.1% against the first ₹747.70 (2026-08-20) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹793.50 (2026-08-24) is 0.7% below the peak ₹798.85 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹793.50 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | +56.9% against the 50-day average on 2026-09-11 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹804.90, +1.4% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 10.2% down from the top, 0.5 months from the start (2026-08-18) to the second bottom (2026-09-03) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.6 weeks, 2026-08-18 to 2026-09-10 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-08-21), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 99 then 103 (first third = 100); +1.9% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 0.0% under its 52-week high (2026-09-10) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-09-10: the stock +80.4%, the Nifty 500 +4.1% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +37.9% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-08-18 | Breakout on 2026-09-11 over the pivot ₹798.85 on volume +56.9% vs normal; last close ₹617.25, -22.7% from the pivot — since fallen below the base's last low | no | flat length, consolidation |
| Base on top of base | 2026-02-10 | Breakout on 2026-04-16 over the pivot ₹482.85 on volume +81.8% vs normal; last close ₹617.25, +27.8% from the pivot (the same base also meets the flat base rules) | no | clear uptrend |
| Flat base | 2025-12-22 | Breakout on 2026-02-03 over the pivot ₹383.98 on volume +251.7% vs normal; last close ₹617.25, +60.8% from the pivot | no | clear uptrend, flat depth |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
