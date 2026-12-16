# FDC — FDC LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 306 sessions; pivot ₹442.00 is 28.1% above the last close ₹345.10.** Does not qualify — fails clear uptrend, vs market, base length, second bottom, middle, wide loose, heavy selling, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/FDC.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 792). It ranks 792 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -17.4%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1997-08-07 (29.4 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.65x the average day of the 10 weeks before them — lighter — week by week 0.75x → 0.47x → 0.84x (mixed), while the price went -6.4%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (209,943 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 157,231 | 0.75x | -3.4% |
| 2026-12-11 | 5 | 97,955 | 0.47x | -3.0% |
| 2026-12-15 (in progress) | 2 | 177,081 | 0.84x | -0.1% |
| **The 3 weeks** | 12 | 135,841 | **0.65x** | **-6.4%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹345.10 | ₹442.00 | ₹312.95 | 21.9% | ₹362.93 | ₹372.29 | 205,768 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹527.80 | 2025-09-19 | ₹527.80 |
| 1st bottom | 2026-03-30 | ₹312.95 |
| middle of the W | 2026-07-09 | ₹442.00 |
| 2nd bottom +2.7% | 2026-10-09 | ₹321.30 |
| Pivot | 2026-07-09 | ₹442.00 |
| Last close | 2026-12-15 | ₹345.10 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 12.6% under the year's high ₹604.15 (2024-09-16) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 44.1% from ₹366.25 (2025-03-03) to ₹527.80 (2025-09-19) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 4.0%; the stock's usual weekly range 6.6%); ranges 7.7%, 3.4%, 5.5%, 7.8%, 4.7%, 3.4% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-04-30) traded 22.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-05-22, 2026-05-29, 2026-10-30); 2 such down week(s) (2026-06-05, 2026-08-07) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 40.7% from the peak ₹527.80 (2025-09-19) to the low ₹312.95 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 40.7% against the Nifty 500's 14.8% over the same weeks: 2.7x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 14.8 months, 2025-09-19 to 2026-12-15 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹321.30 (2026-10-09) is +2.7% against the first ₹312.95 (2026-03-30) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹442.00 (2026-07-09) is 16.3% below the peak ₹527.80 | ❌ **fail** |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹442.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 40.7% down from the top, 12.6 months from the start (2025-09-19) to the second bottom (2026-10-09) — too deep and too long | ❌ **fail** |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 61.2 weeks, 2025-09-19 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 3 down week(s) on 2x+ the 10-week average volume (2026-03-27, 2026-06-05, 2026-08-07); 2 up week(s) on such volume | ❌ **fail** |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-01-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 93 then 87 (first third = 100); -31.2% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 23.4% over 23 weeks (2026-07-03 → 2026-12-11) and has improved for 1 weeks since; still 23.4% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -10.3%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -14.7% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-11-12 | Right side of the W forming for 23 sessions; pivot ₹377.70 is 9.4% above the last close ₹345.10 | no | clear uptrend, prior uptrend, vs market, base length, second bottom, rs in base, rs recovery, rs outperform |
| Base on top of base | 2026-11-04 | Second base forming for 29 sessions; pivot ₹396.85 is 15.0% above the last close ₹345.10 (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, market new lows, rs in base, rs recovery, rs outperform |
| Cup with handle | 2026-09-21 | Breakout on 2026-10-28 over the pivot ₹364.90 on volume +1219.8% vs normal; last close ₹345.10, -5.4% from the pivot | no | clear uptrend, prior uptrend, rounded, base length, upper half, above 10wk, no wedge |
| Double bottom | 2026-09-21 | Breakout on 2026-10-28 over the pivot ₹364.90 on volume +1219.8% vs normal; last close ₹345.10, -5.4% from the pivot | no | clear uptrend, prior uptrend, base length, second bottom |
| Flat base | 2026-09-21 | Breakout on 2026-10-28 over the pivot ₹365.60 on volume +1219.8% vs normal; last close ₹345.10, -5.6% from the pivot | no | clear uptrend, prior uptrend |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
