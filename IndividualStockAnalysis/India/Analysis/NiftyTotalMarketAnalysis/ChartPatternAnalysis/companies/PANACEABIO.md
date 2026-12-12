# PANACEABIO — PANACEA BIOTEC LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 19 sessions; pivot ₹383.20 is 8.0% above the last close ₹354.95.** Does not qualify — fails clear uptrend, flat length, consolidation, rs recovery, rs outperform.

![weekly chart with the general market](../charts/PANACEABIO.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,126). It ranks 1,126 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +3.1%, Nifty 500 +1.6%, Nifty Microcap 250 +11.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1996-04-17 (30.7 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.66x the average day of the 10 weeks before them — heavier — week by week 2.60x → 0.59x → 1.98x (mixed), while the price went +5.7%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (83,149 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 215,890 | 2.60x | +5.0% |
| 2026-12-04 | 5 | 49,178 | 0.59x | -1.1% |
| 2026-12-11 | 5 | 164,819 | 1.98x | +1.7% |
| **The 3 weeks** | 14 | 138,110 | **1.66x** | **+5.7%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹354.95 | ₹647.00 | ₹292.40 | 45.1% | ₹343.26 | ₹414.59 | 94,328 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −15% | 2026-11-26 | ₹326.50 |
| base high ₹383.20 | 2026-12-08 | ₹383.20 |
| Pivot | 2026-12-08 | ₹383.20 |
| Last close | 2026-12-11 | ₹354.95 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 40.8% under the year's high ₹647.00 (2026-06-09) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 31.0% from ₹292.40 (2026-03-30) to ₹383.00 (2026-11-16) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 4 (range ≤ 5.7%; the stock's usual weekly range 9.5%); ranges 15.4%, 10.3%, 5.7%, 9.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-04) traded 34.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-27, 2026-12-11); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 19 sessions (3.8 weeks) from 2026-11-16 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 14.8% from the base's high ₹383.20 to its low ₹326.50 (2026-11-26) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 14.8% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +4.8% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -7.6% from the cup with handle pivot ₹414.50 (breakout 2026-05-19) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 14.8% down from the top, 0.3 months from the start (2026-11-16) to the low (2026-11-26) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.8 weeks, 2026-11-16 to 2026-12-11 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 2 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-20), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 101 then 102 (first third = 100); +5.1% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 42.1% over 21 weeks (2026-06-25 → 2026-11-20) and has improved for 3 weeks since; still 39.2% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-11: the stock -32.0%, the Nifty 500 +9.6% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +2.4% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2025-09-17 | Breakout on 2026-06-04 over the pivot ₹448.00 on volume +2013.1% vs normal; last close ₹354.95, -20.8% from the pivot | no | clear uptrend, vs market, base length, second bottom |
| Base on top of base | 2026-05-19 | Breakout on 2026-06-04 over the pivot ₹443.90 on volume +2013.1% vs normal; last close ₹354.95, -20.0% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, second length, market new lows, consolidation |
| Cup with handle | 2026-01-08 | Breakout on 2026-05-19 over the pivot ₹414.50 on volume +86.9% vs normal; last close ₹354.95, -14.4% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, upper half, rs recovery |
| Flat base | 2026-03-11 | Breakout on 2026-04-28 over the pivot ₹375.20 on volume +34.9% vs normal; last close ₹354.95, -5.4% from the pivot | no | clear uptrend, prior uptrend, flat depth, breakout volume, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
