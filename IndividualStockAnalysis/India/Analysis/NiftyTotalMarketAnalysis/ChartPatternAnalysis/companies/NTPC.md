# NTPC — NTPC Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-04-20 over the pivot ₹397.25 on volume -22.1% vs normal; last close ₹319.00, -19.7% from the pivot — since fallen below the base's last low.** Does not qualify — fails prior uptrend, flat length, breakout volume, rs in base.

**§11:** -19.7% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/NTPC.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock -0.3%, Nifty 500 +2.9%, Nifty 100 +1.6%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2004-11-05 (22.1 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.32x the average day of the 10 weeks before them — heavier — week by week 1.62x → 1.22x → 0.81x (falling), while the price went -0.2%: **heavier volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (9,261,774 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 14,986,091 | 1.62x | +0.7% |
| 2026-12-11 | 5 | 11,316,383 | 1.22x | -1.2% |
| 2026-12-15 (in progress) | 2 | 7,507,748 | 0.81x | +0.3% |
| **The 3 weeks** | 12 | 12,210,655 | **1.32x** | **-0.2%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹319.00 | ₹414.40 | ₹292.05 | 23.0% | ₹317.16 | ₹334.17 | 10,160,953 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −11% | 2026-04-02 | ₹352.00 |
| base high ₹397.25 | 2026-04-16 | ₹397.25 |
| Pivot | 2026-04-16 | ₹397.25 |
| Breakout | 2026-04-20 | ₹398.00 |
| Last close | 2026-12-15 | ₹319.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 25.0% from ₹315.55 (2025-12-09) to ₹394.50 (2026-03-13) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 2.1%; the stock's usual weekly range 3.4%); ranges 6.0%, 4.0%, 3.1%, 8.3%, 7.6%, 5.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-04-02) traded 79.1% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 22 sessions (4.4 weeks) from 2026-03-13 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 11.4% from the base's high ₹397.25 to its low ₹352.00 (2026-04-02) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 11.4% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +1.7% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +11.2% from the cup with handle pivot ₹354.80 (breakout 2026-01-29) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | -22.1% against the 50-day average on 2026-04-20 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹398.00, +0.2% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 10.8% down from the top, 0.7 months from the start (2026-03-13) to the low (2026-04-02) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.4 weeks, 2026-03-13 to 2026-04-17 — a square box (4–7 weeks, 10.8% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-04-02), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 98 then 96 (first third = 100); -4.2% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 4.2% under its 52-week high (2026-03-13) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-04-17: the stock +15.9%, the Nifty 500 -2.0% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +1.7% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-02-04 | Breakout on 2026-02-20 over the pivot ₹372.00 on volume +92.8% vs normal; last close ₹319.00, -14.2% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, second length, market new lows, consolidation, rs recovery |
| Cup with handle | 2025-09-25 | Breakout on 2026-01-29 over the pivot ₹354.80 on volume +129.6% vs normal; last close ₹319.00, -10.1% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, depth, vs market, rs recovery |
| Base on top of base | 2026-01-02 | Breakout on 2026-01-29 over the pivot ₹354.80 on volume +129.6% vs normal; last close ₹319.00, -10.1% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, second length, consolidation, rs recovery |
| Flat base | 2025-10-29 | Breakout on 2026-01-02 over the pivot ₹350.00 on volume +186.8% vs normal; last close ₹319.00, -8.9% from the pivot | no | clear uptrend, prior uptrend, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
