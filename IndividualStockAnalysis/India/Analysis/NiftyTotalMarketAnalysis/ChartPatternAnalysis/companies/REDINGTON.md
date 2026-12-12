# REDINGTON — Redington Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 52 sessions; pivot ₹378.95 is 20.4% above the last close ₹314.80.** Does not qualify — fails vs market, base length, rs in base, rs recovery.

![weekly chart with the general market](../charts/REDINGTON.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +12.3%, Nifty 500 +2.0%, Nifty Smallcap 250 +8.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2007-02-15 (19.8 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.81x the average day of the 10 weeks before them — about the same — week by week 0.52x → 0.53x → 2.09x (rising), while the price went -5.0%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (4,681,614 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 2,428,496 | 0.52x | +1.2% |
| 2026-12-04 | 5 | 2,469,685 | 0.53x | -7.5% |
| 2026-12-08 (in progress) | 2 | 9,806,246 | 2.09x | +1.5% |
| **The 3 weeks** | 11 | 3,788,628 | **0.81x** | **-5.0%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹314.80 | ₹419.50 | ₹191.31 | 25.0% | ₹342.76 | ₹323.40 | 4,267,647 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹419.50 | 2026-09-23 | ₹419.50 |
| 1st bottom | 2026-11-02 | ₹315.00 |
| middle of the W | 2026-11-05 | ₹378.95 |
| 2nd bottom -2.4% | 2026-12-04 | ₹307.50 |
| Pivot | 2026-11-05 | ₹378.95 |
| Last close | 2026-12-08 | ₹314.80 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 119.3% from ₹191.31 (2026-04-02) to ₹419.50 (2026-09-23) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 2 (range ≤ 5.0%; the stock's usual weekly range 8.3%); ranges 9.7%, 7.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 50.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 26.7% from the peak ₹419.50 (2026-09-23) to the low ₹307.50 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 26.7% against the Nifty 500's 6.6% over the same weeks: 4.1x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 2.5 months, 2026-09-23 to 2026-12-08 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹307.50 (2026-12-04) is -2.4% against the first ₹315.00 (2026-11-02) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹378.95 (2026-11-05) is 9.7% below the peak ₹419.50 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹378.95 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 26.7% down from the top, 2.4 months from the start (2026-09-23) to the second bottom (2026-12-04) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 10.4 weeks, 2026-09-23 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-30), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 86 then 76 (first third = 100); -28.1% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 29.2% over 9 weeks (2026-10-01 → 2026-12-04) and has improved for 1 weeks since; still 28.8% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +37.1%, the Nifty 500 +9.5% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -13.2% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-05 | Flat base forming for 23 sessions; pivot ₹378.95 is 20.4% above the last close ₹314.80 | no | flat length, flat depth, consolidation, rs in base, rs recovery |
| Base on top of base | 2026-08-03 | Breakout on 2026-08-24 over the pivot ₹364.50 on volume +41.9% vs normal; last close ₹314.80, -13.6% from the pivot — since fallen below the base's last low | no | clear uptrend, short advance, second length, market new lows, consolidation |
| Double bottom | 2026-06-25 | Breakout on 2026-07-30 over the pivot ₹288.20 on volume +1005.5% vs normal; last close ₹314.80, +9.2% from the pivot | no | clear uptrend, vs market, base length, second bottom, rs in base |
| Flat base | 2026-06-25 | Breakout on 2026-07-30 over the pivot ₹291.17 on volume +1005.5% vs normal; last close ₹314.80, +8.1% from the pivot | no | clear uptrend, flat length, rs in base |
| Base on top of base | 2026-06-04 | Breakout on 2026-06-18 over the pivot ₹254.90 on volume +769.1% vs normal; last close ₹314.80, +23.5% from the pivot | no | clear uptrend, prior uptrend, second length, market new lows, consolidation, rs recovery, rs outperform |
| Flat base | 2026-04-17 | Breakout on 2026-06-04 over the pivot ₹244.00 on volume +2.2% vs normal; last close ₹314.80, +29.0% from the pivot | no | clear uptrend, prior uptrend, breakout volume, rs recovery, rs outperform |
| Double bottom | 2026-04-17 | Breakout on 2026-06-01 over the pivot ₹226.45 on volume +731.6% vs normal; last close ₹314.80, +39.0% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
