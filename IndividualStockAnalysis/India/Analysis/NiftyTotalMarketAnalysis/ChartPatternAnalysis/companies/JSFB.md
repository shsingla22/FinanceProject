# JSFB — Jana Small Finance Bank Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 19 sessions; pivot ₹434.00 is 13.0% above the last close ₹383.95.** Does not qualify — fails clear uptrend, flat length, sideways, consolidation, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/JSFB.png)

**The market around it.** It ranks 788 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -13.0%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2024-02-14 (2.8 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.34x the average day of the 10 weeks before them — lighter — week by week 0.37x → 0.36x → 0.22x (falling), while the price went -9.0%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (701,731 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 260,268 | 0.37x | -4.5% |
| 2026-12-11 | 5 | 253,920 | 0.36x | -2.6% |
| 2026-12-15 (in progress) | 2 | 151,440 | 0.22x | -2.1% |
| **The 3 weeks** | 12 | 239,485 | **0.34x** | **-9.0%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹383.95 | ₹606.95 | ₹330.00 | 36.7% | ₹409.78 | ₹478.13 | 508,288 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹434.00 | 2026-11-18 | ₹434.00 |
| low −12% | 2026-12-15 | ₹382.65 |
| Pivot | 2026-11-18 | ₹434.00 |
| Last close | 2026-12-15 | ₹383.95 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 28.5% under the year's high ₹606.95 (2026-08-21) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 31.5% from ₹330.00 (2026-03-23) to ₹434.00 (2026-11-18) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 5 (range ≤ 4.8%; the stock's usual weekly range 8.0%); ranges 6.0%, 3.9%, 7.9%, 5.3%, 3.7% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-15) traded 27.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 19 sessions (3.8 weeks) from 2026-11-18 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 11.8% from the base's high ₹434.00 to its low ₹382.65 (2026-12-15) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 11.8% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -11.1% across the base | ❌ **fail** |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -9.7% from the double bottom pivot ₹480.80 (breakout 2026-07-13) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 11.8% down from the top, 0.9 months from the start (2026-11-18) to the low (2026-12-15) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.8 weeks, 2026-11-18 to 2026-12-15 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-12-11), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 93 then 90 (first third = 100); -10.6% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 35.9% over 17 weeks (2026-08-21 → 2026-12-15) and has improved for 0 weeks since; still 35.9% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -19.5%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -8.3% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-04-28 | Breakout on 2026-07-20 over the pivot ₹521.05 on volume +412.0% vs normal; last close ₹383.95, -26.3% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, market new lows |
| Double bottom | 2026-05-27 | Breakout on 2026-07-13 over the pivot ₹480.80 on volume +48.5% vs normal; last close ₹383.95, -20.1% from the pivot | no | clear uptrend, vs market, base length |
| Flat base | 2026-02-10 | Breakout on 2026-04-21 over the pivot ₹413.90 on volume +586.2% vs normal; last close ₹383.95, -7.2% from the pivot | no | clear uptrend, prior uptrend, flat depth, rs recovery, rs outperform |
| Ascending base | 2026-03-11 | Breakout on 2026-04-21 over the pivot ₹408.00 on volume +586.2% vs normal; last close ₹383.95, -5.9% from the pivot | no | clear uptrend, prior uptrend, three pullbacks, market pullbacks, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
