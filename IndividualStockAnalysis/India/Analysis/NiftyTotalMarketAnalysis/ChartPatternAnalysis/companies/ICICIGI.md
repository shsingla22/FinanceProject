# ICICIGI — ICICI Lombard General Insurance Company Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 86 sessions; pivot ₹1,786.00 is 4.3% above the last close ₹1,711.70.** Does not qualify — fails clear uptrend, prior uptrend, flat depth, rs recovery, rs outperform.

![weekly chart with the general market](../charts/ICICIGI.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock -13.8%, Nifty 500 +2.0%, Nifty Midcap 150 +2.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2017-09-27 (9.2 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.00x the average day of the 10 weeks before them — about the same — week by week 0.73x → 1.44x → 0.40x (mixed), while the price went -1.4%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (887,909 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 649,979 | 0.73x | +0.1% |
| 2026-12-04 | 5 | 1,282,072 | 1.44x | -3.0% |
| 2026-12-08 (in progress) | 2 | 356,270 | 0.40x | +1.5% |
| **The 3 weeks** | 11 | 883,892 | **1.00x** | **-1.4%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,711.70 | ₹2,021.50 | ₹1,423.10 | 15.3% | ₹1,674.01 | ₹1,666.17 | 834,840 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −20% | 2026-09-15 | ₹1,423.10 |
| base high ₹1,786.00 | 2026-10-15 | ₹1,786.00 |
| Pivot | 2026-10-15 | ₹1,786.00 |
| Last close | 2026-12-08 | ₹1,711.70 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 14.2% under the year's high ₹2,064.90 (2025-11-13) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 14.7% from ₹1,544.60 (2026-07-16) to ₹1,771.00 (2026-08-05) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 2.8%; the stock's usual weekly range 4.6%); ranges 7.5%, 5.7%, 5.5%, 3.7%, 5.9%, 2.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-11) traded 58.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 2 such down week(s) (2026-10-16, 2026-12-04) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 86 sessions (17.2 weeks) from 2026-08-05 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 20.3% from the base's high ₹1,786.00 to its low ₹1,423.10 (2026-09-15) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 20.3% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +8.6% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 19.6% down from the top, 1.3 months from the start (2026-08-05) to the low (2026-09-15) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 17.2 weeks, 2026-08-05 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-09-04), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 110 then 107 (first third = 100); +2.0% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 25.7% over 27 weeks (2026-03-13 → 2026-09-18) and has improved for 12 weeks since; still 17.9% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock -1.5%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -2.4% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-11-23 | Second base forming for 11 sessions; pivot ₹1,774.80 is 3.7% above the last close ₹1,711.70 | no | clear uptrend, prior uptrend, second length, market new lows, consolidation, rs recovery, rs outperform |
| Cup with handle | 2026-10-15 | Breakout on 2026-11-20 over the pivot ₹1,731.00 on volume -6.9% vs normal; last close ₹1,711.70, -1.1% from the pivot | no | clear uptrend, prior uptrend, vs market, rounded, base length, upper half, breakout volume, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
