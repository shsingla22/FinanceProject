# PTC — PTC India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 49 sessions; pivot ₹158.70 is 18.9% above the last close ₹133.47.** Does not qualify — fails clear uptrend, prior uptrend, flat depth, sideways, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/PTC.png)

**The market around it.** It ranks 875 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -13.1%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2004-04-07 (22.7 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.58x the average day of the 10 weeks before them — lighter — week by week 0.71x → 0.46x → 0.54x (mixed), while the price went -2.9%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,381,708 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 977,820 | 0.71x | -0.9% |
| 2026-12-11 | 5 | 632,233 | 0.46x | -0.8% |
| 2026-12-15 (in progress) | 2 | 751,719 | 0.54x | -1.3% |
| **The 3 weeks** | 12 | 796,142 | **0.58x** | **-2.9%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹133.47 | ₹229.51 | ₹131.50 | 41.9% | ₹138.00 | ₹158.89 | 1,270,498 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹158.70 | 2026-10-06 | ₹158.70 |
| low −17% | 2026-10-26 | ₹131.50 |
| Pivot | 2026-10-06 | ₹158.70 |
| Last close | 2026-12-15 | ₹133.47 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 30.9% under the year's high ₹229.51 (2026-05-07) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 6.1% from ₹149.59 (2026-01-21) to ₹158.70 (2026-10-06) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 4 tight week(s) of the last 6 (range ≤ 3.3%; the stock's usual weekly range 5.5%); ranges 3.4%, 3.2%, 2.9%, 4.0%, 2.8%, 2.1% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-15) traded 26.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 49 sessions (9.8 weeks) from 2026-10-06 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 17.1% from the base's high ₹158.70 to its low ₹131.50 (2026-10-26) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 17.1% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -11.1% across the base | ❌ **fail** |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -19.7% from the cup with handle pivot ₹197.75 (breakout 2026-04-28) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 17.1% down from the top, 0.7 months from the start (2026-10-06) to the low (2026-10-26) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 9.8 weeks, 2026-10-06 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 90 then 86 (first third = 100); -18.5% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 42.8% over 32 weeks (2026-05-08 → 2026-12-15) and has improved for 0 weeks since; still 42.8% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -30.0%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -8.7% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-06-16 | Breakout on 2026-08-05 over the pivot ₹197.30 on volume +1641.8% vs normal; last close ₹133.47, -32.4% from the pivot — since fallen below the base's last low | no | clear uptrend, flat depth, sideways, rs recovery |
| Cup with handle | 2026-02-11 | Breakout on 2026-04-28 over the pivot ₹197.75 on volume +295.7% vs normal; last close ₹133.47, -32.5% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, base length |
| Base on top of base | 2026-02-10 | Breakout on 2026-04-28 over the pivot ₹197.75 on volume +295.7% vs normal; last close ₹133.47, -32.5% from the pivot — since fallen below the base's last low | no | clear uptrend, on top |
| Flat base | 2025-10-29 | Breakout on 2026-01-28 over the pivot ₹173.74 on volume +198.4% vs normal; last close ₹133.47, -23.2% from the pivot — since fallen below the base's last low | no | clear uptrend, rs recovery, rs outperform |
| Base on top of base | 2026-01-02 | Breakout on 2026-01-28 over the pivot ₹173.00 on volume +198.4% vs normal; last close ₹133.47, -22.8% from the pivot — since fallen below the base's last low | no | clear uptrend, second length, consolidation, rs recovery, rs outperform |
| Cup with handle | 2025-10-29 | Breakout on 2026-01-02 over the pivot ₹164.20 on volume +67.3% vs normal; last close ₹133.47, -18.7% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, base length, shakeout, upper half, above 10wk, no wedge, rs recovery, rs outperform |
| Double bottom | 2025-10-29 | Breakout on 2026-01-02 over the pivot ₹164.20 on volume +67.3% vs normal; last close ₹133.47, -18.7% from the pivot | no | clear uptrend, vs market, base length, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
