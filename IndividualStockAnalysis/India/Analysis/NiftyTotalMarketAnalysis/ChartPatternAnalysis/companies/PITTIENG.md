# PITTIENG — PITTI ENGINEERING LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 20 sessions; pivot ₹970.40 is 7.4% above the last close ₹903.45.** Does not qualify — fails clear uptrend, flat length, rs recovery, rs outperform.

![weekly chart with the general market](../charts/PITTIENG.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 889). It ranks 889 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +7.8%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2007-02-02 (19.8 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 5.49x the average day of the 10 weeks before them — heavier — week by week 13.88x → 0.78x → 0.47x (falling), while the price went +2.7%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (82,962 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 1,151,520 | 13.88x | +0.8% |
| 2026-12-04 | 5 | 64,646 | 0.78x | -0.1% |
| 2026-12-08 (in progress) | 2 | 38,674 | 0.47x | +2.0% |
| **The 3 weeks** | 11 | 455,151 | **5.49x** | **+2.7%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹903.45 | ₹1,228.00 | ₹675.00 | 26.4% | ₹920.38 | ₹986.15 | 159,972 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹970.40 | 2026-11-09 | ₹970.40 |
| low −14% | 2026-11-25 | ₹835.55 |
| Pivot | 2026-11-09 | ₹970.40 |
| Last close | 2026-12-08 | ₹903.45 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 21.0% under the year's high ₹1,228.00 (2026-09-07) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 43.8% from ₹675.00 (2026-01-21) to ₹970.40 (2026-11-09) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 4.9%; the stock's usual weekly range 8.2%); ranges 7.0%, 6.7%, 13.8%, 5.9%, 4.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 423.3% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-27); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 20 sessions (4.0 weeks) from 2026-11-09 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 13.9% from the base's high ₹970.40 to its low ₹835.55 (2026-11-25) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 13.9% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -5.6% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -0.4% from the cup with handle pivot ₹974.00 (breakout 2026-06-12) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 13.9% down from the top, 0.5 months from the start (2026-11-09) to the low (2026-11-25) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.0 weeks, 2026-11-09 to 2026-12-08 — a square box (4–7 weeks, 13.9% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-27), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 98 then 98 (first third = 100); -4.8% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 29.0% over 8 weeks (2026-09-25 → 2026-11-20) and has improved for 3 weeks since; still 27.7% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock -1.3%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -4.5% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-06-22 | Breakout on 2026-08-12 over the pivot ₹980.00 on volume +1587.1% vs normal; last close ₹903.45, -7.8% from the pivot | no | vs market, base length |
| Base on top of base | 2026-06-12 | Breakout on 2026-08-12 over the pivot ₹1,035.25 on volume +1587.1% vs normal; last close ₹903.45, -12.7% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, market new lows, rs in base |
| Cup with handle | 2026-05-05 | Breakout on 2026-06-12 over the pivot ₹974.00 on volume +55.7% vs normal; last close ₹903.45, -7.2% from the pivot | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, consolidation |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
