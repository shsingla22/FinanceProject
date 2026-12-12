# GREENPLY — GREENPLY INDUSTRIES LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 19 sessions; pivot ₹284.00 is 14.4% above the last close ₹248.15.** Does not qualify — fails clear uptrend, flat length, consolidation, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/GREENPLY.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 953). It ranks 953 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -12.5%, Nifty 500 +1.6%, Nifty Microcap 250 +11.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1996-03-06 (30.8 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.63x the average day of the 10 weeks before them — lighter — week by week 0.37x → 1.02x → 0.44x (mixed), while the price went -7.5%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (238,184 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 88,881 | 0.37x | +1.0% |
| 2026-12-04 | 5 | 242,464 | 1.02x | -2.5% |
| 2026-12-11 | 5 | 104,361 | 0.44x | -6.1% |
| **The 3 weeks** | 14 | 149,261 | **0.63x** | **-7.5%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹248.15 | ₹334.40 | ₹176.42 | 25.8% | ₹278.05 | ₹287.41 | 212,371 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹284.00 | 2026-11-16 | ₹284.00 |
| low −13% | 2026-12-11 | ₹246.65 |
| Pivot | 2026-11-16 | ₹284.00 |
| Last close | 2026-12-11 | ₹248.15 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 15.1% under the year's high ₹334.40 (2026-07-22) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 61.0% from ₹176.42 (2026-03-30) to ₹284.00 (2026-11-16) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 4 (range ≤ 5.2%; the stock's usual weekly range 8.6%); ranges 9.2%, 3.5%, 6.3%, 7.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-11) traded 76.2% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 19 sessions (3.8 weeks) from 2026-11-16 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 13.2% from the base's high ₹284.00 to its low ₹246.65 (2026-12-11) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 13.2% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -7.2% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -0.4% from the double bottom pivot ₹285.00 (breakout 2026-06-05) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 13.2% down from the top, 0.8 months from the start (2026-11-16) to the low (2026-12-11) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.8 weeks, 2026-11-16 to 2026-12-11 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-12-11), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 98 then 91 (first third = 100); -8.1% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 27.0% over 9 weeks (2026-10-09 → 2026-12-11) and has improved for 0 weeks since; still 27.0% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-11: the stock -15.2%, the Nifty 500 +9.6% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -20.7% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-09-07 | Breakout on 2026-10-05 over the pivot ₹306.80 on volume -8.5% vs normal; last close ₹248.15, -19.1% from the pivot (another base of the same kind, from 2026-07-22, broke out the same day) | no | vs market, base length, breakout volume, consolidation |
| Base on top of base | 2026-07-06 | Breakout on 2026-07-22 over the pivot ₹329.00 on volume +44.4% vs normal; last close ₹248.15, -24.6% from the pivot — since fallen below the base's last low | no | clear uptrend, second length, market new lows, consolidation |
| Base on top of base | 2026-06-05 | Breakout on 2026-07-06 over the pivot ₹317.10 on volume -83.5% vs normal; last close ₹248.15, -21.7% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, market new lows, breakout volume, rs recovery |
| Double bottom | 2026-04-29 | Breakout on 2026-06-05 over the pivot ₹285.00 on volume -20.4% vs normal; last close ₹248.15, -12.9% from the pivot | no | clear uptrend, vs market, base length, second bottom, breakout volume, consolidation, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
