# ANANTRAJ — Anant Raj Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 23 sessions; pivot ₹468.05 is 10.9% above the last close ₹422.10.** Does not qualify — fails clear uptrend, prior uptrend, vs market, base length, second bottom, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/ANANTRAJ.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -16.4%, Nifty 500 +2.9%, Nifty Smallcap 250 +10.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2006-09-27 (20.2 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.67x the average day of the 10 weeks before them — lighter — week by week 0.52x → 0.79x → 0.77x (mixed), while the price went -5.6%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,738,567 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 897,763 | 0.52x | +0.1% |
| 2026-12-11 | 5 | 1,379,469 | 0.79x | +0.1% |
| 2026-12-15 (in progress) | 2 | 1,338,998 | 0.77x | -5.9% |
| **The 3 weeks** | 12 | 1,172,013 | **0.67x** | **-5.6%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹422.10 | ₹649.00 | ₹403.00 | 35.0% | ₹457.15 | ₹541.66 | 1,626,337 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹488.00 | 2026-11-12 | ₹488.00 |
| 1st bottom | 2026-11-23 | ₹439.05 |
| middle of the W | 2026-12-10 | ₹468.05 |
| 2nd bottom -4.6% | 2026-12-15 | ₹418.90 |
| Pivot | 2026-12-10 | ₹468.05 |
| Last close | 2026-12-15 | ₹422.10 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 24.8% under the year's high ₹649.00 (2026-08-20) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 21.1% from ₹403.00 (2026-03-30) to ₹488.00 (2026-11-12) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 1 (range ≤ 5.4%; the stock's usual weekly range 9.0%); ranges 8.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-15) traded 48.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 14.2% from the peak ₹488.00 (2026-11-12) to the low ₹418.90 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 14.2% against the Nifty 500's 1.4% over the same weeks: 10.0x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 1.1 months, 2026-11-12 to 2026-12-15 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹418.90 (2026-12-15) is -4.6% against the first ₹439.05 (2026-11-23) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹468.05 (2026-12-10) is 4.1% below the peak ₹488.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹468.05 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 14.2% down from the top, 1.1 months from the start (2026-11-12) to the second bottom (2026-12-15) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.6 weeks, 2026-11-12 to 2026-12-15 — a square box (4–7 weeks, 14.2% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-12-15), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 96 then 92 (first third = 100); -13.5% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 36.1% over 12 weeks (2026-09-25 → 2026-12-15) and has improved for 0 weeks since; still 36.1% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -21.4%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -10.3% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-12 | Flat base forming for 23 sessions; pivot ₹488.00 is 15.6% above the last close ₹422.10 | no | clear uptrend, prior uptrend, flat length, rs in base, rs recovery, rs outperform |
| Base on top of base | 2026-06-04 | Breakout on 2026-07-20 over the pivot ₹598.80 on volume +29.3% vs normal; last close ₹422.10, -29.5% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, market new lows, breakout volume, rs recovery |
| Flat base | 2026-05-07 | Breakout on 2026-06-04 over the pivot ₹564.85 on volume +347.7% vs normal; last close ₹422.10, -25.3% from the pivot — since fallen below the base's last low | no | clear uptrend, flat length, flat depth, consolidation, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
