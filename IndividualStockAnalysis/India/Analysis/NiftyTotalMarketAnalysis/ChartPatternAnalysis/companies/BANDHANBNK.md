# BANDHANBNK — Bandhan Bank Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 101 sessions; pivot ₹193.00 is 22.2% above the last close ₹157.90.** Does not qualify — fails vs market, rs recovery, rs outperform.

![weekly chart with the general market](../charts/BANDHANBNK.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +5.4%, Nifty 500 +2.0%, Nifty Smallcap 250 +8.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2018-03-27 (8.7 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.58x the average day of the 10 weeks before them — lighter — week by week 0.74x → 0.48x → 0.47x (falling), while the price went -9.8%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (13,065,824 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 9,692,728 | 0.74x | -4.8% |
| 2026-12-04 | 5 | 6,334,527 | 0.48x | -5.7% |
| 2026-12-08 (in progress) | 2 | 6,167,610 | 0.47x | +0.5% |
| **The 3 weeks** | 11 | 7,525,343 | **0.58x** | **-9.8%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹157.90 | ₹220.76 | ₹134.25 | 28.5% | ₹162.38 | ₹179.50 | 10,967,719 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹220.76 | 2026-07-15 | ₹220.76 |
| 1st bottom | 2026-09-02 | ₹159.24 |
| middle of the W | 2026-09-23 | ₹193.00 |
| 2nd bottom -3.4% | 2026-10-09 | ₹153.79 |
| Pivot | 2026-09-23 | ₹193.00 |
| Last close | 2026-12-08 | ₹157.90 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 64.4% from ₹134.25 (2025-12-09) to ₹220.76 (2026-07-15) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.8%; the stock's usual weekly range 6.4%); ranges 8.1%, 8.6%, 4.7%, 7.5%, 9.9%, 3.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-08) traded 20.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-16); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 30.3% from the peak ₹220.76 (2026-07-15) to the low ₹153.79 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 30.3% against the Nifty 500's 9.2% over the same weeks: 3.3x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 4.8 months, 2026-07-15 to 2026-12-08 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹153.79 (2026-10-09) is -3.4% against the first ₹159.24 (2026-09-02) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹193.00 (2026-09-23) is 12.6% below the peak ₹220.76 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹193.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 30.3% down from the top, 2.8 months from the start (2026-07-15) to the second bottom (2026-10-09) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 20.2 weeks, 2026-07-15 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-07-24); 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-07-24, 2026-10-09), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 101 then 92 (first third = 100); -28.9% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 29.3% over 28 weeks (2026-05-29 → 2026-12-08) and has improved for 0 weeks since; still 29.3% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock -22.2%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -7.8% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-12 | Flat base forming for 18 sessions; pivot ₹178.50 is 13.0% above the last close ₹157.90 | no | clear uptrend, flat length, sideways, consolidation, rs in base, rs recovery, rs outperform |
| Flat base | 2026-08-07 | Breakout on 2026-09-22 over the pivot ₹181.26 on volume +67.5% vs normal; last close ₹157.90, -12.9% from the pivot — since fallen below the base's last low | no | clear uptrend, rs recovery |
| Double bottom | 2026-06-16 | Breakout on 2026-07-15 over the pivot ₹214.22 on volume +124.1% vs normal; last close ₹157.90, -26.3% from the pivot | no | depth, vs market, base length, second bottom |
| Flat base | 2026-05-04 | Breakout on 2026-06-16 over the pivot ₹214.94 on volume +16.7% vs normal; last close ₹157.90, -26.5% from the pivot — since fallen below the base's last low | no | breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
