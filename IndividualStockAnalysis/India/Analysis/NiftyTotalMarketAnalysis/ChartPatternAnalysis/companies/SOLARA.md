# SOLARA — SOLARA ACTIVE PHA SCI LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 17 sessions; pivot ₹718.90 is 15.9% above the last close ₹620.30.** Does not qualify — fails flat length, flat depth, consolidation, rs in base, rs recovery.

![weekly chart with the general market](../charts/SOLARA.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 962). It ranks 962 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +18.4%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2018-06-27 (8.4 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.33x the average day of the 10 weeks before them — lighter — week by week 0.33x → 0.31x → 0.38x (mixed), while the price went -1.3%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (439,351 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 143,074 | 0.33x | +0.7% |
| 2026-12-04 | 5 | 134,507 | 0.31x | -3.1% |
| 2026-12-08 (in progress) | 2 | 165,978 | 0.38x | +1.2% |
| **The 3 weeks** | 11 | 143,345 | **0.33x** | **-1.3%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹620.30 | ₹774.00 | ₹422.00 | 19.9% | ₹642.37 | ₹611.33 | 364,539 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹718.90 | 2026-11-13 | ₹718.90 |
| low −16% | 2026-11-25 | ₹602.15 |
| Pivot | 2026-11-13 | ₹718.90 |
| Last close | 2026-12-08 | ₹620.30 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 7.1% under the year's high ₹774.00 (2026-09-15); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 70.4% from ₹422.00 (2026-03-30) to ₹718.90 (2026-11-13) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 5.2%; the stock's usual weekly range 8.7%); ranges 11.4%, 10.4%, 5.9%, 7.7%, 4.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-08) traded 38.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 17 sessions (3.4 weeks) from 2026-11-13 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 16.2% from the base's high ₹718.90 to its low ₹602.15 (2026-11-25) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 16.2% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -5.5% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +15.9% from the saucer with handle pivot ₹620.35 (breakout 2026-08-20) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 16.2% down from the top, 0.4 months from the start (2026-11-13) to the low (2026-11-25) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.4 weeks, 2026-11-13 to 2026-12-08 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-20), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 94 then 93 (first third = 100); -12.1% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 22.2% over 12 weeks (2026-09-11 → 2026-12-04) and has improved for 1 weeks since; still 22.0% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +18.2%, the Nifty 500 +9.5% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -11.6% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-08-20 | Breakout on 2026-09-07 over the pivot ₹674.00 on volume +421.1% vs normal; last close ₹620.30, -8.0% from the pivot | no | clear uptrend, second length, market new lows, consolidation |
| Saucer with handle | 2025-12-10 | Breakout on 2026-08-20 over the pivot ₹620.35 on volume +2481.8% vs normal; last close ₹620.30, -0.0% from the pivot | no | clear uptrend, saucer shallow, handle length, upper half, above 10wk, handle drop |
| Cup with handle | 2025-11-03 | Breakout on 2025-12-09 over the pivot ₹595.85 on volume +1875.5% vs normal; last close ₹620.30, +4.1% from the pivot | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, handle drop, consolidation |
| Double bottom | 2025-11-03 | Breakout on 2025-12-09 over the pivot ₹595.85 on volume +1875.5% vs normal; last close ₹620.30, +4.1% from the pivot | no | clear uptrend, vs market, base length, second bottom, consolidation |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
