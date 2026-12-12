# TATASTEEL — Tata Steel Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-01-14 over the pivot ₹187.85 on volume +128.4% vs normal; last close ₹165.60, -11.8% from the pivot.** Qualifies — every core rule passes.

**§11:** -11.8% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/TATASTEEL.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock -1.3%, Nifty 500 +2.0%, Nifty 100 +0.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1998-11-18 (28.1 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 2.48x the average day of the 10 weeks before them — heavier — week by week 4.14x → 1.64x → 1.23x (falling), while the price went -7.0%: **selling — heavier volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (25,122,383 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 104,130,822 | 4.14x | -7.9% |
| 2026-12-04 | 5 | 41,232,192 | 1.64x | -1.2% |
| 2026-12-08 (in progress) | 2 | 30,920,676 | 1.23x | +2.3% |
| **The 3 weeks** | 11 | 62,229,600 | **2.48x** | **-7.0%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹165.60 | ₹224.40 | ₹156.70 | 26.2% | ₹173.09 | ₹184.78 | 33,069,284 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −15% | 2025-12-09 | ₹160.06 |
| base high ₹187.85 | 2026-01-06 | ₹187.85 |
| Pivot | 2026-01-06 | ₹187.85 |
| Breakout | 2026-01-14 | ₹189.25 |
| Last close | 2026-12-08 | ₹165.60 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 52.5% from ₹122.62 (2025-01-13) to ₹186.94 (2025-10-29) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 2.8%; the stock's usual weekly range 4.6%); ranges 7.2%, 3.3%, 2.3%, 8.0%, 5.9%, 7.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2025-12-05) traded 72.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-01-02); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 53 sessions (10.6 weeks) from 2025-10-29 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 14.8% from the base's high ₹187.85 to its low ₹160.06 (2025-12-09) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 14.8% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +0.1% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +30.3% from the cup with handle pivot ₹143.45 (breakout 2025-05-06) to the base's start | ✅ pass |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +128.4% against the 50-day average on 2026-01-14 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹189.25, +0.7% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 14.4% down from the top, 1.3 months from the start (2025-10-29) to the low (2025-12-09) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 10.6 weeks, 2025-10-29 to 2026-01-13 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2025-11-28), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 95 then 101 (first third = 100); +0.8% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 0.0% under its 52-week high (2026-01-13) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-01-13: the stock +14.2%, the Nifty 500 +0.9% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +10.9% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-05-15 | Right side of the W forming for 142 sessions; pivot ₹194.00 is 17.1% above the last close ₹165.60 (another base of the same kind, from 2026-08-06, forming too) | no | vs market, base length, second bottom, rs in base, rs recovery, rs outperform |
| Base on top of base | 2026-11-08 | Second base forming for 21 sessions; pivot ₹194.00 is 17.1% above the last close ₹165.60 (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, on top, market new lows, consolidation, rs in base, rs recovery, rs outperform |
| Double bottom | 2026-09-24 | Breakout on 2026-11-04 over the pivot ₹178.20 on volume -19.5% vs normal; last close ₹165.60, -7.1% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, second bottom, breakout volume, rs in base, rs recovery, rs outperform |
| Flat base | 2026-02-25 | Breakout on 2026-05-13 over the pivot ₹219.20 on volume +48.0% vs normal; last close ₹165.60, -24.5% from the pivot — since fallen below the base's last low | no | flat depth |
| Ascending base | 2025-10-29 | Breakout on 2026-05-07 over the pivot ₹216.45 on volume -33.8% vs normal; last close ₹165.60, -23.5% from the pivot — since fallen below the base's last low | no | higher lows, market pullbacks, breakout volume |
| Base on top of base | 2026-02-10 | Breakout on 2026-02-25 over the pivot ₹211.39 on volume +59.5% vs normal; last close ₹165.60, -21.7% from the pivot — since fallen below the base's last low | no | second length, market new lows, consolidation |
| Cup with handle | 2025-10-29 | Breakout on 2026-01-14 over the pivot ₹187.85 on volume +128.4% vs normal; last close ₹165.60, -11.8% from the pivot — since fallen below the base's last low | no | vs market, base length |
| Double bottom | 2025-10-29 | Breakout on 2026-01-05 over the pivot ₹184.00 on volume +17.7% vs normal; last close ₹165.60, -10.0% from the pivot | no | depth, vs market, base length, second bottom, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
