# IBULLSLTD — INDIABULLS LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 47 sessions; pivot ₹33.60 is 22.6% above the last close ₹27.41.** Does not qualify — fails vs market, base length, second bottom, rs in base, rs recovery.

![weekly chart with the general market](../charts/IBULLSLTD.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 709). Its size segment is the Nifty Microcap 250. Over the last year: the stock +50.2%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2011-08-18 (15.3 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.42x the average day of the 10 weeks before them — lighter — week by week 0.46x → 0.42x → 0.31x (falling), while the price went -3.1%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (20,093,723 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 9,195,532 | 0.46x | +4.8% |
| 2026-12-11 | 5 | 8,443,889 | 0.42x | -5.8% |
| 2026-12-15 (in progress) | 2 | 6,172,824 | 0.31x | -1.9% |
| **The 3 weeks** | 12 | 8,378,563 | **0.42x** | **-3.1%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹27.41 | ₹38.89 | ₹8.90 | 29.5% | ₹30.12 | ₹28.45 | 18,504,112 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹38.89 | 2026-10-08 | ₹38.89 |
| 1st bottom | 2026-11-02 | ₹29.52 |
| middle of the W | 2026-11-05 | ₹33.60 |
| 2nd bottom -5.5% | 2026-11-18 | ₹27.90 |
| Pivot | 2026-11-05 | ₹33.60 |
| Last close | 2026-12-15 | ₹27.41 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 337.0% from ₹8.90 (2026-03-09) to ₹38.89 (2026-10-08) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 5 (range ≤ 7.6%; the stock's usual weekly range 12.6%); ranges 8.8%, 5.1%, 8.9%, 9.3%, 4.6% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-15) traded 14.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 28.3% from the peak ₹38.89 (2026-10-08) to the low ₹27.90 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 28.3% against the Nifty 500's 3.8% over the same weeks: 7.5x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 2.2 months, 2026-10-08 to 2026-12-15 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹27.90 (2026-11-18) is -5.5% against the first ₹29.52 (2026-11-02) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹33.60 (2026-11-05) is 13.6% below the peak ₹38.89 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹33.60 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 28.3% down from the top, 1.3 months from the start (2026-10-08) to the second bottom (2026-11-18) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 9.4 weeks, 2026-10-08 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-10-09, 2026-10-30), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 81 then 77 (first third = 100); -32.4% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 32.4% over 10 weeks (2026-10-09 → 2026-12-15) and has improved for 0 weeks since; still 32.4% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +15.3%, the Nifty 500 +5.7% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -15.0% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-10-08 | Second base forming for 47 sessions; pivot ₹38.89 is 41.9% above the last close ₹27.41 | no | short advance, on top, rs in base, rs recovery |
| Double bottom | 2026-07-14 | Breakout on 2026-10-07 over the pivot ₹31.43 on volume +51.9% vs normal; last close ₹27.41, -12.8% from the pivot — since fallen below the base's last low | no | vs market, upper half, no wedge |
| Base on top of base | 2026-09-18 | Breakout on 2026-10-07 over the pivot ₹31.43 on volume +51.9% vs normal; last close ₹27.41, -12.8% from the pivot — since fallen below the base's last low | no | second length, consolidation |
| Double bottom | 2026-08-07 | Breakout on 2026-09-17 over the pivot ₹29.22 on volume +146.3% vs normal; last close ₹27.41, -6.2% from the pivot | no | vs market, base length, second bottom, consolidation |
| High tight flag | 2026-05-05 | Breakout on 2026-06-02 over the pivot ₹22.78 on volume -0.4% vs normal; last close ₹27.41, +20.3% from the pivot | no | clear uptrend, flag depth, breakout volume |
| Flat base | 2026-03-11 | Breakout on 2026-04-10 over the pivot ₹11.66 on volume +242.2% vs normal; last close ₹27.41, +135.1% from the pivot | no | clear uptrend, prior uptrend, flat length, flat depth, consolidation, rs recovery, rs outperform |
| Double bottom | 2026-03-11 | Breakout on 2026-04-08 over the pivot ₹10.84 on volume -33.7% vs normal; last close ₹27.41, +152.9% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, second bottom, breakout volume, consolidation, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
