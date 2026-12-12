# CHOLAHLDNG — Cholamandalam Financial Holdings Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 249 sessions; pivot ₹1,809.90 is 27.3% above the last close ₹1,422.00.** Does not qualify — fails clear uptrend, base length, second bottom, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/CHOLAHLDNG.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -25.8%, Nifty 500 +1.6%, Nifty Smallcap 250 +9.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2017-09-25 (9.2 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.73x the average day of the 10 weeks before them — lighter — week by week 1.07x → 0.64x → 0.54x (falling), while the price went +1.5%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (206,732 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 222,178 | 1.07x | -2.3% |
| 2026-12-04 | 5 | 133,010 | 0.64x | +1.0% |
| 2026-12-11 | 5 | 110,653 | 0.54x | +2.9% |
| **The 3 weeks** | 14 | 150,502 | **0.73x** | **+1.5%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,422.00 | ₹1,978.90 | ₹1,236.70 | 28.1% | ₹1,390.12 | ₹1,495.35 | 177,013 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹1,978.90 | 2025-12-10 | ₹1,978.90 |
| 1st bottom | 2026-03-23 | ₹1,305.00 |
| middle of the W | 2026-05-08 | ₹1,809.90 |
| 2nd bottom +1.9% | 2026-10-01 | ₹1,330.10 |
| Pivot | 2026-05-08 | ₹1,809.90 |
| Last close | 2026-12-11 | ₹1,422.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 11.3% under the year's high ₹2,231.60 (2025-07-02) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 45.8% from ₹1,357.35 (2025-04-07) to ₹1,978.90 (2025-12-10) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 5.0%; the stock's usual weekly range 8.3%); ranges 11.0%, 5.7%, 5.7%, 7.2%, 4.2%, 4.4% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-04-02) traded 42.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 4 up week(s) on volume ≥ 1.5x the 10-week average (2026-04-10, 2026-05-08, 2026-07-31, 2026-11-08); 1 such down week(s) (2026-08-14) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 34.1% from the peak ₹1,978.90 (2025-12-10) to the low ₹1,305.00 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 34.1% against the Nifty 500's 14.3% over the same weeks: 2.4x | ✅ pass |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 12.0 months, 2025-12-10 to 2026-12-11 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹1,330.10 (2026-10-01) is +1.9% against the first ₹1,305.00 (2026-03-23) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹1,809.90 (2026-05-08) is 8.5% below the peak ₹1,978.90 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹1,809.90 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 34.1% down from the top, 9.7 months from the start (2025-12-10) to the second bottom (2026-10-01) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 49.8 weeks, 2025-12-10 to 2026-12-11 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 2 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-03-13), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 95 then 85 (first third = 100); -28.1% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 26.9% over 48 weeks (2025-12-26 → 2026-11-27) and has improved for 2 weeks since; still 24.9% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-11: the stock -0.3%, the Nifty 500 +9.6% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -4.9% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-11-06 | Right side of the W forming for 25 sessions; pivot ₹1,488.60 is 4.7% above the last close ₹1,422.00 | no | clear uptrend, prior uptrend, vs market, base length, second bottom, rs recovery, rs outperform |
| Flat base | 2026-11-06 | Flat base forming for 25 sessions; pivot ₹1,512.90 is 6.4% above the last close ₹1,422.00 | no | clear uptrend, prior uptrend, rs recovery, rs outperform |
| Flat base | 2026-04-08 | Breakout on 2026-05-08 over the pivot ₹1,769.20 on volume +2.0% vs normal; last close ₹1,422.00, -19.6% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, flat length, flat depth, breakout volume, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
