# NELCO — NELCO LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 19 sessions; pivot ₹844.15 is 15.7% above the last close ₹729.30.** Does not qualify — fails clear uptrend, flat length, sideways, consolidation, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/NELCO.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,140). It ranks 1,140 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -12.2%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2003-05-28 (23.5 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.31x the average day of the 10 weeks before them — lighter — week by week 0.34x → 0.27x → 0.37x (mixed), while the price went -6.0%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (193,066 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 65,016 | 0.34x | -4.9% |
| 2026-12-04 | 5 | 51,467 | 0.27x | -1.4% |
| 2026-12-08 (in progress) | 2 | 70,562 | 0.37x | +0.2% |
| **The 3 weeks** | 11 | 59,866 | **0.31x** | **-6.0%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹729.30 | ₹1,120.00 | ₹500.10 | 34.9% | ₹756.02 | ₹845.29 | 139,511 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹844.15 | 2026-11-11 | ₹844.15 |
| low −15% | 2026-12-07 | ₹720.00 |
| Pivot | 2026-11-11 | ₹844.15 |
| Last close | 2026-12-08 | ₹729.30 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 24.6% under the year's high ₹1,120.00 (2026-08-17) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 68.8% from ₹500.10 (2026-03-30) to ₹844.15 (2026-11-11) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 5.3%; the stock's usual weekly range 8.8%); ranges 12.4%, 6.5%, 6.4%, 4.4%, 5.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-08) traded 30.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 19 sessions (3.8 weeks) from 2026-11-11 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 14.7% from the base's high ₹844.15 to its low ₹720.00 (2026-12-07) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 14.7% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -13.3% across the base | ❌ **fail** |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +13.3% from the double bottom pivot ₹745.00 (breakout 2026-06-18) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 14.7% down from the top, 0.9 months from the start (2026-11-11) to the low (2026-12-07) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.8 weeks, 2026-11-11 to 2026-12-08 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-13), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 93 then 91 (first third = 100); -10.7% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 32.2% over 12 weeks (2026-09-18 → 2026-12-08) and has improved for 0 weeks since; still 32.2% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +6.7%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -2.8% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-06-19 | Breakout on 2026-07-31 over the pivot ₹993.80 on volume +301.9% vs normal; last close ₹729.30, -26.6% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, short advance, market new lows, consolidation |
| Double bottom | 2026-06-19 | Breakout on 2026-07-28 over the pivot ₹958.05 on volume -23.9% vs normal; last close ₹729.30, -23.9% from the pivot | no | clear uptrend, vs market, base length, breakout volume, consolidation |
| Double bottom | 2026-04-21 | Breakout on 2026-06-18 over the pivot ₹745.00 on volume +1930.2% vs normal; last close ₹729.30, -2.1% from the pivot | no | clear uptrend, vs market, base length, rs recovery, rs outperform |
| Flat base | 2026-04-21 | Breakout on 2026-06-18 over the pivot ₹766.90 on volume +1930.2% vs normal; last close ₹729.30, -4.9% from the pivot | no | clear uptrend, flat depth, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
