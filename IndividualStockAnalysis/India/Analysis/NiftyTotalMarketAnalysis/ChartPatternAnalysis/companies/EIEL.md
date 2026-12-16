# EIEL — Enviro Infra Engineers Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 28 sessions; pivot ₹185.99 is 11.5% above the last close ₹166.75.** Does not qualify — fails clear uptrend, rs recovery, rs outperform.

![weekly chart with the general market](../charts/EIEL.png)

**The market around it.** It ranks 964 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -17.3%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2024-11-29 (2.0 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 2.18x the average day of the 10 weeks before them — heavier — week by week 2.61x → 2.44x → 0.45x (falling), while the price went +2.2%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (673,210 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 1,756,004 | 2.61x | +4.3% |
| 2026-12-11 | 5 | 1,641,121 | 2.44x | +0.7% |
| 2026-12-15 (in progress) | 2 | 303,205 | 0.45x | -2.8% |
| **The 3 weeks** | 12 | 1,466,003 | **2.18x** | **+2.2%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹166.75 | ₹247.40 | ₹134.71 | 32.6% | ₹169.50 | ₹193.10 | 877,268 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹185.99 | 2026-11-05 | ₹185.99 |
| low −15% | 2026-11-25 | ₹158.85 |
| Pivot | 2026-11-05 | ₹185.99 |
| Last close | 2026-12-15 | ₹166.75 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 27.8% under the year's high ₹257.66 (2025-10-30) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 38.1% from ₹134.71 (2026-03-09) to ₹185.99 (2026-11-05) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 3 tight week(s) of the last 6 (range ≤ 5.5%; the stock's usual weekly range 9.2%); ranges 4.9%, 5.0%, 7.8%, 11.1%, 9.3%, 4.3% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 48.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-12-04, 2026-12-11); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 28 sessions (5.6 weeks) from 2026-11-05 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 14.6% from the base's high ₹185.99 to its low ₹158.85 (2026-11-25) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 14.6% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -4.3% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -12.9% from the double bottom pivot ₹213.49 (breakout 2026-06-22) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 14.6% down from the top, 0.7 months from the start (2026-11-05) to the low (2026-11-25) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 5.6 weeks, 2026-11-05 to 2026-12-15 — a flat base of 5+ weeks | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 2 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-08), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 96 then 97 (first third = 100); -7.2% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 34.9% over 20 weeks (2026-07-10 → 2026-11-27) and has improved for 3 weeks since; still 34.2% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -11.7%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -7.2% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Saucer with handle | 2025-10-30 | Breakout on 2026-07-03 over the pivot ₹233.90 on volume +405.7% vs normal; last close ₹166.75, -28.7% from the pivot — since fallen below the base's last low | no | clear uptrend, saucer shallow, vs market, shakeout, no wedge, rs recovery |
| Base on top of base | 2026-04-15 | Breakout on 2026-07-03 over the pivot ₹233.90 on volume +405.7% vs normal; last close ₹166.75, -28.7% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, short advance, market new lows, rs recovery |
| Double bottom | 2026-04-29 | Breakout on 2026-06-22 over the pivot ₹213.49 on volume +311.6% vs normal; last close ₹166.75, -21.9% from the pivot | no | clear uptrend, vs market, base length, second bottom, rs recovery |
| Flat base | 2026-03-12 | Breakout on 2026-04-13 over the pivot ₹177.50 on volume +3434.0% vs normal; last close ₹166.75, -6.1% from the pivot | no | clear uptrend, prior uptrend, flat length, flat depth, sideways, consolidation, rs recovery, rs outperform |
| Double bottom | 2026-02-09 | Breakout on 2026-04-08 over the pivot ₹170.00 on volume -31.4% vs normal; last close ₹166.75, -1.9% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, second bottom, breakout volume, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
