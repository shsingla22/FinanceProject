# RCF — Rashtriya Chemicals & Fertilizers Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 47 sessions; pivot ₹111.90 is 10.2% above the last close ₹101.52.** Does not qualify — fails clear uptrend, prior uptrend, flat depth, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/RCF.png)

**The market around it.** It ranks 766 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -26.5%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1998-01-07 (28.9 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.60x the average day of the 10 weeks before them — lighter — week by week 0.83x → 0.47x → 0.48x (mixed), while the price went -2.3%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,095,343 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 914,444 | 0.83x | -1.3% |
| 2026-12-04 | 5 | 510,579 | 0.47x | -1.0% |
| 2026-12-08 (in progress) | 2 | 523,082 | 0.48x | -0.1% |
| **The 3 weeks** | 11 | 659,712 | **0.60x** | **-2.3%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹101.52 | ₹150.95 | ₹93.11 | 32.8% | ₹101.78 | ₹116.12 | 1,002,965 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹111.90 | 2026-09-30 | ₹111.90 |
| low −17% | 2026-10-30 | ₹93.11 |
| Pivot | 2026-09-30 | ₹111.90 |
| Last close | 2026-12-08 | ₹101.52 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 28.8% under the year's high ₹157.20 (2025-11-18) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 5.6% from ₹106.00 (2026-03-30) to ₹111.90 (2026-09-30) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.6%; the stock's usual weekly range 6.0%); ranges 9.9%, 8.6%, 5.9%, 3.9%, 4.4%, 1.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 110.4% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-13); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 47 sessions (9.4 weeks) from 2026-09-30 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 16.8% from the base's high ₹111.90 to its low ₹93.11 (2026-10-30) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 16.8% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -1.2% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -14.4% from the double bottom pivot ₹130.70 (breakout 2026-04-17) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 16.8% down from the top, 1.0 months from the start (2026-09-30) to the low (2026-10-30) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 9.4 weeks, 2026-09-30 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 93 then 90 (first third = 100); -14.5% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 32.5% over 49 weeks (2026-01-02 → 2026-12-08) and has improved for 0 weeks since; still 32.5% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock -17.5%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -2.3% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-04-17 | Breakout on 2026-06-19 over the pivot ₹136.49 on volume +186.6% vs normal; last close ₹101.52, -25.6% from the pivot — since fallen below the base's last low (the same base also meets the ascending base and flat base rules) | no | clear uptrend, market new lows, rs recovery, rs outperform |
| Double bottom | 2026-05-22 | Breakout on 2026-06-17 over the pivot ₹134.40 on volume +148.2% vs normal; last close ₹101.52, -24.5% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, base length, second bottom, consolidation, rs recovery, rs outperform |
| Double bottom | 2026-01-05 | Breakout on 2026-04-17 over the pivot ₹130.70 on volume +25.8% vs normal; last close ₹101.52, -22.3% from the pivot | no | clear uptrend, breakout volume, rs recovery, rs outperform |
| Flat base | 2026-03-11 | Breakout on 2026-04-17 over the pivot ₹131.43 on volume +25.8% vs normal; last close ₹101.52, -22.8% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, flat length, flat depth, breakout volume, consolidation, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
