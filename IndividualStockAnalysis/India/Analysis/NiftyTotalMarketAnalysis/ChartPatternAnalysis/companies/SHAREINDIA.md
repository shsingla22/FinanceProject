# SHAREINDIA — Share India Securities Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 25 sessions; pivot ₹195.00 is 12.8% above the last close ₹172.86.** Does not qualify — fails clear uptrend, rs in base, rs recovery.

![weekly chart with the general market](../charts/SHAREINDIA.png)

**The market around it.** It ranks 878 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +3.9%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2020-09-21 (6.2 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.12x the average day of the 10 weeks before them — lighter — week by week 0.12x → 0.14x → 0.11x (mixed), while the price went -3.6%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (2,850,101 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 329,241 | 0.12x | -3.0% |
| 2026-12-04 | 5 | 396,973 | 0.14x | +0.1% |
| 2026-12-08 (in progress) | 2 | 305,908 | 0.11x | -0.7% |
| **The 3 weeks** | 11 | 355,786 | **0.12x** | **-3.6%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹172.86 | ₹233.35 | ₹115.36 | 25.9% | ₹179.55 | ₹172.78 | 1,319,093 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹195.00 | 2026-11-03 | ₹195.00 |
| low −12% | 2026-12-04 | ₹171.20 |
| Pivot | 2026-11-03 | ₹195.00 |
| Last close | 2026-12-08 | ₹172.86 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 16.4% under the year's high ₹233.35 (2026-09-18) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 69.0% from ₹115.36 (2026-03-30) to ₹195.00 (2026-11-03) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 5.2%; the stock's usual weekly range 8.6%); ranges 17.9%, 7.9%, 7.0%, 6.3%, 6.6%, 1.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-08) traded 9.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 25 sessions (5.0 weeks) from 2026-11-03 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 12.2% from the base's high ₹195.00 to its low ₹171.20 (2026-12-04) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 12.2% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -8.8% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +37.5% from the cup with handle pivot ₹141.79 (breakout 2026-07-07) to the base's start | ✅ pass |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 12.2% down from the top, 1.0 months from the start (2026-11-03) to the low (2026-12-04) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 5.0 weeks, 2026-11-03 to 2026-12-08 — a flat base of 5+ weeks | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-08), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 93 then 91 (first third = 100); -11.7% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 28.7% over 12 weeks (2026-09-18 → 2026-12-08) and has improved for 0 weeks since; still 28.7% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +31.4%, the Nifty 500 +9.5% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -11.4% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-07-08 | Breakout on 2026-09-17 over the pivot ₹212.33 on volume +483.7% vs normal; last close ₹172.86, -18.6% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, short advance |
| Double bottom | 2026-07-27 | Breakout on 2026-09-09 over the pivot ₹178.85 on volume +634.7% vs normal; last close ₹172.86, -3.3% from the pivot | no | clear uptrend, vs market, base length, second bottom, upper half, above 10wk, consolidation |
| Cup with handle | 2026-02-10 | Breakout on 2026-07-07 over the pivot ₹154.95 on volume +11552.1% vs normal; last close ₹172.86, +11.6% from the pivot (another base of the same kind, from 2026-05-20, broke out the same day) | no | clear uptrend, prior uptrend, handle length, upper half, above 10wk, handle drop, rs outperform |
| Double bottom | 2026-04-22 | Breakout on 2026-07-07 over the pivot ₹154.95 on volume +11552.1% vs normal; last close ₹172.86, +11.6% from the pivot | no | clear uptrend, depth, vs market, base length, handle length, upper half, above 10wk, handle drop, rs in base, rs outperform |
| Base on top of base | 2026-04-15 | Breakout on 2026-07-07 over the pivot ₹154.95 on volume +11552.1% vs normal; last close ₹172.86, +11.6% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, on top, market new lows, rs in base, rs outperform |
| Double bottom | 2026-02-10 | Breakout on 2026-04-09 over the pivot ₹139.92 on volume -16.9% vs normal; last close ₹172.86, +23.5% from the pivot | no | clear uptrend, prior uptrend, base length, second bottom, breakout volume, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
