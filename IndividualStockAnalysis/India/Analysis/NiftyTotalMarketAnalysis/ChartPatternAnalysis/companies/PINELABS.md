# PINELABS — Pine Labs Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 59 sessions; pivot ₹206.38 is 21.9% above the last close ₹169.28.** Does not qualify — fails clear uptrend, prior uptrend, on top, rs in base, rs recovery.

![weekly chart with the general market](../charts/PINELABS.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -32.4%, Nifty 500 +2.0%, Nifty Smallcap 250 +8.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2025-11-14 (1.1 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"). It made its 52-week low ₹134.73 on 2026-05-27, with the Nifty 500 in a correction, and is +25.6% off it, above a rising 10-week average: a newcomer bouncing back (§12).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.29x the average day of the 10 weeks before them — lighter — week by week 0.21x → 0.38x → 0.25x (mixed), while the price went +6.0%: **rising on lighter volume**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (25,713,238 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 5,274,710 | 0.21x | +2.7% |
| 2026-12-04 | 5 | 9,861,085 | 0.38x | +6.1% |
| 2026-12-08 (in progress) | 2 | 6,415,392 | 0.25x | -2.7% |
| **The 3 weeks** | 11 | 7,566,822 | **0.29x** | **+6.0%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹169.28 | ₹254.75 | ₹134.73 | 33.6% | ₹164.33 | ₹160.78 | 15,048,206 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-09-09 | ₹175.08 |
| top +19% | 2026-09-11 | ₹206.38 |
| 2nd base low | 2026-10-26 | ₹149.76 |
| Pivot | 2026-09-11 | ₹206.38 |
| Last close | 2026-12-08 | ₹169.28 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-08-11): the left peak is 39.5% under the year's high ₹284.00 (2025-11-14) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-08-11): up 27.5% from ₹134.73 (2026-05-27) to ₹171.80 (2026-08-11) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 3 tight week(s) of the last 6 (range ≤ 6.0%; the stock's usual weekly range 10.1%); ranges 7.8%, 10.0%, 11.0%, 4.3%, 5.5%, 5.7% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 17.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-09-11); 2 such down week(s) (2026-09-18, 2026-09-25) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-09-09 over ₹173.94 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +18.7% over that pivot, to ₹206.38 on 2026-09-11 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹149.76 is 13.9% under the first base's pivot ₹173.94 | ❌ **fail** |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 59 sessions (11.8 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 8 new three-month low(s) during the second base (the last on 2026-10-23) | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 27.4% down from the top, 1.5 months from the start (2026-09-11) to the low (2026-10-26) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 11.8 weeks, 2026-09-11 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-09-18); 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-09-11, 2026-10-09), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 90 then 86 (first third = 100); -21.2% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 44.0% over 27 weeks (2026-01-23 → 2026-07-31) and has improved for 19 weeks since; still 34.1% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +18.6%, the Nifty 500 +9.5% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -0.4% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Ascending base | 2026-10-15 | Ascending base forming for 37 sessions; pivot ₹178.58 is 5.5% above the last close ₹169.28 (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, market pullbacks, rs recovery |
| Base on top of base | 2026-08-11 | Breakout on 2026-09-09 over the pivot ₹173.94 on volume +103.7% vs normal; last close ₹169.28, -2.7% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, market new lows, rs recovery, rs outperform |
| Double bottom | 2026-06-25 | Breakout on 2026-08-11 over the pivot ₹163.99 on volume +95.9% vs normal; last close ₹169.28, +3.2% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, consolidation, rs recovery, rs outperform |
| Flat base | 2026-06-25 | Breakout on 2026-08-11 over the pivot ₹164.40 on volume +95.9% vs normal; last close ₹169.28, +3.0% from the pivot | no | clear uptrend, prior uptrend, flat depth, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
