# IFBIND — IFB Industries Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 41 sessions; pivot ₹1,251.00 is 3.5% above the last close ₹1,208.60.** Does not qualify — fails clear uptrend, flat depth, rs outperform.

![weekly chart with the general market](../charts/IFBIND.png)

**The market around it.** It ranks 837 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -21.7%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1995-03-29 (31.7 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.15x the average day of the 10 weeks before them — about the same — week by week 0.70x → 1.03x → 2.56x (rising), while the price went +7.2%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (32,389 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 22,704 | 0.70x | +0.1% |
| 2026-12-11 | 5 | 33,508 | 1.03x | +6.5% |
| 2026-12-15 (in progress) | 2 | 82,984 | 2.56x | +0.5% |
| **The 3 weeks** | 12 | 37,252 | **1.15x** | **+7.2%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,208.60 | ₹1,729.50 | ₹883.20 | 30.1% | ₹1,131.65 | ₹1,239.53 | 33,405 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −19% | 2026-10-30 | ₹1,011.70 |
| base high ₹1,251.00 | 2026-12-15 | ₹1,251.00 |
| Pivot | 2026-12-15 | ₹1,251.00 |
| Last close | 2026-12-15 | ₹1,208.60 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 39.0% under the year's high ₹2,019.80 (2025-10-31) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 39.5% from ₹883.20 (2026-03-30) to ₹1,232.50 (2026-10-16) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 5.0%; the stock's usual weekly range 8.3%); ranges 6.4%, 5.1%, 4.8%, 5.1%, 7.6%, 5.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-08) traded 90.1% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 41 sessions (8.2 weeks) from 2026-10-16 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 19.1% from the base's high ₹1,251.00 to its low ₹1,011.70 (2026-10-30) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 19.1% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +9.4% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 17.9% down from the top, 0.5 months from the start (2026-10-16) to the low (2026-10-30) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 8.2 weeks, 2026-10-16 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 95 then 99 (first third = 100); -7.6% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 33.5% over 13 weeks (2025-12-26 → 2026-03-27) and has improved for 38 weeks since; still 26.1% under its high | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -4.7%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +4.6% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-05-29 | Breakout on 2026-07-10 over the pivot ₹1,347.00 on volume +296.4% vs normal; last close ₹1,208.60, -10.3% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, market new lows, rs recovery, rs outperform |
| Flat base | 2026-05-06 | Breakout on 2026-05-29 over the pivot ₹1,250.00 on volume +544.2% vs normal; last close ₹1,208.60, -3.3% from the pivot | no | clear uptrend, flat length, flat depth, sideways, consolidation, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
