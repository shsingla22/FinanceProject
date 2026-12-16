# SURYAROSNI — Surya Roshni Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 154 sessions; pivot ₹275.79 is 42.3% above the last close ₹193.80.** Does not qualify — fails clear uptrend, vs market, base length, heavy selling, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/SURYAROSNI.png)

**The market around it.** It ranks 840 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -23.1%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1995-05-10 (31.6 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.41x the average day of the 10 weeks before them — lighter — week by week 0.38x → 0.32x → 0.72x (mixed), while the price went -9.0%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (474,740 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 181,668 | 0.38x | -3.5% |
| 2026-12-11 | 5 | 151,426 | 0.32x | -1.9% |
| 2026-12-15 (in progress) | 2 | 342,200 | 0.72x | -3.9% |
| **The 3 weeks** | 12 | 195,822 | **0.41x** | **-9.0%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹193.80 | ₹282.55 | ₹187.35 | 31.4% | ₹205.98 | ₹226.74 | 390,744 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹282.55 | 2026-05-06 | ₹282.55 |
| 1st bottom | 2026-05-25 | ₹213.00 |
| middle of the W | 2026-06-22 | ₹275.79 |
| 2nd bottom +0.1% | 2026-09-02 | ₹213.11 |
| Pivot | 2026-06-22 | ₹275.79 |
| Last close | 2026-12-15 | ₹193.80 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 21.3% under the year's high ₹359.00 (2025-06-25) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 50.8% from ₹187.35 (2026-03-30) to ₹282.55 (2026-05-06) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 4.3%; the stock's usual weekly range 7.2%); ranges 7.3%, 8.2%, 6.3%, 5.5%, 3.8%, 6.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-05-29) traded 323.4% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-06-05); 2 such down week(s) (2026-05-29, 2026-08-14) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 24.6% from the peak ₹282.55 (2026-05-06) to the low ₹213.00 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 24.6% against the Nifty 500's 3.9% over the same weeks: 6.3x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 7.3 months, 2026-05-06 to 2026-12-15 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹213.11 (2026-09-02) is +0.1% against the first ₹213.00 (2026-05-25) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹275.79 (2026-06-22) is 2.4% below the peak ₹282.55 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹275.79 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 24.6% down from the top, 3.9 months from the start (2026-05-06) to the second bottom (2026-09-02) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 30.8 weeks, 2026-05-06 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 2 down week(s) on 2x+ the 10-week average volume (2026-05-29, 2026-08-14); 1 up week(s) on such volume | ❌ **fail** |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-05-29), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 88 then 80 (first third = 100); -30.4% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 31.6% over 49 weeks (2026-01-09 → 2026-12-15) and has improved for 0 weeks since; still 31.6% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -27.4%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -9.3% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-10-01 | Right side of the W forming for 51 sessions; pivot ₹221.95 is 14.5% above the last close ₹193.80 | no | clear uptrend, prior uptrend, vs market, base length, rs in base, rs recovery, rs outperform |
| Flat base | 2026-10-01 | Flat base forming for 51 sessions; pivot ₹229.66 is 18.5% above the last close ₹193.80 | no | clear uptrend, prior uptrend, flat depth, rs in base, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
