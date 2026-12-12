# AGI — AGI GREENPAC LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 18 sessions; pivot ₹722.00 is 14.6% above the last close ₹629.95.** Does not qualify — fails clear uptrend, flat length, sideways, consolidation, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/AGI.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 817). It ranks 817 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -18.3%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2000-05-31 (26.5 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.52x the average day of the 10 weeks before them — lighter — week by week 0.32x → 0.63x → 0.64x (rising), while the price went -4.6%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (131,589 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 41,476 | 0.32x | -1.7% |
| 2026-12-04 | 5 | 82,789 | 0.63x | -3.0% |
| 2026-12-08 (in progress) | 2 | 84,150 | 0.64x | +0.0% |
| **The 3 weeks** | 11 | 68,014 | **0.52x** | **-4.6%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹629.95 | ₹851.00 | ₹465.00 | 26.0% | ₹679.79 | ₹697.04 | 90,940 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹722.00 | 2026-11-12 | ₹722.00 |
| low −13% | 2026-12-08 | ₹625.15 |
| Pivot | 2026-11-12 | ₹722.00 |
| Last close | 2026-12-08 | ₹629.95 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 15.2% under the year's high ₹851.00 (2026-09-22) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 55.3% from ₹465.00 (2026-03-23) to ₹722.00 (2026-11-12) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 4.9%; the stock's usual weekly range 8.2%); ranges 7.7%, 8.0%, 5.4%, 6.9%, 2.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 57.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 18 sessions (3.6 weeks) from 2026-11-12 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 13.4% from the base's high ₹722.00 to its low ₹625.15 (2026-12-08) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 13.4% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -10.0% across the base | ❌ **fail** |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +3.4% from the cup with handle pivot ₹698.00 (breakout 2026-06-16) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 13.4% down from the top, 0.9 months from the start (2026-11-12) to the low (2026-12-08) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.6 weeks, 2026-11-12 to 2026-12-08 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-20), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 94 then 91 (first third = 100); -11.8% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 28.3% over 10 weeks (2026-10-01 → 2026-12-08) and has improved for 0 weeks since; still 28.3% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +5.0%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -11.4% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-08-28 | Breakout on 2026-09-21 over the pivot ₹806.80 on volume +545.1% vs normal; last close ₹629.95, -21.9% from the pivot — since fallen below the base's last low | no | clear uptrend, second length, consolidation |
| Cup with handle | 2026-06-19 | Breakout on 2026-08-21 over the pivot ₹743.95 on volume +357.6% vs normal; last close ₹629.95, -15.3% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge, rs recovery |
| Double bottom | 2026-06-19 | Breakout on 2026-08-21 over the pivot ₹743.95 on volume +357.6% vs normal; last close ₹629.95, -15.3% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, base length, shakeout, upper half, above 10wk, no wedge, rs recovery |
| Base on top of base | 2026-06-17 | Breakout on 2026-08-21 over the pivot ₹748.00 on volume +357.6% vs normal; last close ₹629.95, -15.8% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, market new lows, rs recovery |
| Cup with handle | 2026-01-02 | Breakout on 2026-06-16 over the pivot ₹698.00 on volume +29.2% vs normal; last close ₹629.95, -9.7% from the pivot | no | clear uptrend, prior uptrend, vs market, handle length, upper half, handle drop, breakout volume, heavy selling, rs recovery, rs outperform |
| Flat base | 2026-04-29 | Breakout on 2026-06-16 over the pivot ₹698.00 on volume +29.2% vs normal; last close ₹629.95, -9.7% from the pivot | no | clear uptrend, flat depth, breakout volume, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
