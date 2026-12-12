# VGUARD — V-Guard Industries Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Double bottom: Breakout on 2026-08-17 over the pivot ₹341.95 on volume +74.6% vs normal; last close ₹296.90, -13.2% from the pivot.** Does not qualify — fails clear uptrend, prior uptrend, vs market, base length, second bottom, rs in base, rs recovery, rs outperform.

**§11:** -13.2% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/VGUARD.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -13.8%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2008-03-13 (18.7 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.28x the average day of the 10 weeks before them — lighter — week by week 0.18x → 0.35x → 0.29x (mixed), while the price went -2.1%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,340,291 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 239,230 | 0.18x | -2.3% |
| 2026-12-04 | 5 | 469,301 | 0.35x | +2.7% |
| 2026-12-08 (in progress) | 2 | 392,532 | 0.29x | -2.4% |
| **The 3 weeks** | 11 | 371,681 | **0.28x** | **-2.1%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹296.90 | ₹356.45 | ₹252.45 | 16.7% | ₹292.24 | ₹305.68 | 1,281,064 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹356.45 | 2026-02-02 | ₹356.45 |
| 1st bottom | 2026-03-02 | ₹290.00 |
| middle of the W | 2026-05-06 | ₹341.95 |
| 2nd bottom +2.1% | 2026-06-02 | ₹296.20 |
| Pivot | 2026-05-06 | ₹341.95 |
| Breakout | 2026-08-17 | ₹343.95 |
| Last close | 2026-12-08 | ₹296.90 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 13.0% under the year's high ₹409.75 (2025-07-24) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 19.6% from ₹298.00 (2026-01-16) to ₹356.45 (2026-02-02) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.0%; the stock's usual weekly range 5.0%); ranges 3.7%, 2.7%, 4.9%, 15.3%, 6.7%, 9.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-03-06) traded 60.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-07-31, 2026-08-07, 2026-08-14); 3 such down week(s) (2026-03-27, 2026-05-15, 2026-05-22) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 18.6% from the peak ₹356.45 (2026-02-02) to the low ₹290.00 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 18.6% against the Nifty 500's 4.0% over the same weeks: 4.7x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 6.4 months, 2026-02-02 to 2026-08-17 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹296.20 (2026-06-02) is +2.1% against the first ₹290.00 (2026-03-02) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹341.95 (2026-05-06) is 4.1% below the peak ₹356.45 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹341.95 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | +74.6% against the 50-day average on 2026-08-17 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹343.95, +0.6% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 18.6% down from the top, 3.9 months from the start (2026-02-02) to the second bottom (2026-06-02) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 26.4 weeks, 2026-02-02 to 2026-08-14 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 2 down week(s) on 2x+ the 10-week average volume (2026-03-27, 2026-05-15); 2 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-03-06), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 97 then 92 (first third = 100); -3.2% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 22.2% over 43 weeks (2025-09-26 → 2026-07-24) and has improved for 3 weeks since; still 15.1% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-08-14: the stock -5.0%, the Nifty 500 -0.4% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +6.5% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-05-06 | Breakout on 2026-08-06 over the pivot ₹317.65 on volume +201.2% vs normal; last close ₹296.90, -6.5% from the pivot | no | clear uptrend, prior uptrend, vs market, rs in base, rs recovery, rs outperform |
| Flat base | 2026-01-01 | Breakout on 2026-01-30 over the pivot ₹351.20 on volume +74.8% vs normal; last close ₹296.90, -15.5% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, flat length, flat depth, consolidation, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
