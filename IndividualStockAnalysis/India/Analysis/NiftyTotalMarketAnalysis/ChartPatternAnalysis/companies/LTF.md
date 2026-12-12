# LTF — L&T Finance Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-06-30 over the pivot ₹307.80 on volume +97.9% vs normal; last close ₹268.60, -12.7% from the pivot.** Does not qualify — fails flat depth.

**§11:** -12.7% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/LTF.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock -12.2%, Nifty 500 +2.0%, Nifty Midcap 150 +2.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2011-08-12 (15.3 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.85x the average day of the 10 weeks before them — about the same — week by week 1.24x → 0.61x → 0.66x (mixed), while the price went -1.3%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (6,044,954 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 7,505,742 | 1.24x | +1.6% |
| 2026-12-04 | 5 | 3,686,228 | 0.61x | -4.7% |
| 2026-12-08 (in progress) | 2 | 4,014,674 | 0.66x | +2.0% |
| **The 3 weeks** | 11 | 5,134,860 | **0.85x** | **-1.3%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹268.60 | ₹338.60 | ₹229.20 | 20.7% | ₹262.71 | ₹287.19 | 5,538,167 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −17% | 2026-06-11 | ₹256.10 |
| base high ₹307.80 | 2026-06-25 | ₹307.80 |
| Pivot | 2026-06-25 | ₹307.80 |
| Breakout | 2026-06-30 | ₹310.75 |
| Last close | 2026-12-08 | ₹268.60 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 7.4% under the year's high ₹329.45 (2026-01-06); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 91.2% from ₹159.66 (2025-05-09) to ₹305.20 (2026-05-07) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 4.0%; the stock's usual weekly range 6.7%); ranges 5.9%, 8.1%, 7.6%, 5.2%, 7.4%, 9.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-06-12) traded 93.4% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-07-03); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 36 sessions (7.2 weeks) from 2026-05-07 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 16.8% from the base's high ₹307.80 to its low ₹256.10 (2026-06-11) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 16.8% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +1.0% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +97.9% against the 50-day average on 2026-06-30 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹310.75, +1.0% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 16.1% down from the top, 1.1 months from the start (2026-05-07) to the low (2026-06-11) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 7.2 weeks, 2026-05-07 to 2026-06-29 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-05-22, 2026-06-12), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 98 then 102 (first third = 100); -0.9% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 2.0% under its 52-week high (2026-01-02) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-06-29: the stock -0.4%, the Nifty 500 -2.9% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +9.0% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-05-07 | Breakout on 2026-06-15 over the pivot ₹289.40 on volume +152.2% vs normal; last close ₹268.60, -7.2% from the pivot | no | vs market, base length, consolidation, rs in base, rs outperform |
| Flat base | 2025-11-28 | Breakout on 2025-12-31 over the pivot ₹315.35 on volume +25.5% vs normal; last close ₹268.60, -14.8% from the pivot — since fallen below the base's last low | no | flat length, breakout volume, rs in base |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
