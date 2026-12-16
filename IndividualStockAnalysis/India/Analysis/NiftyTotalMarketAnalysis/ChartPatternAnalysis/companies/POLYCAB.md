# POLYCAB — Polycab India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 45 sessions; pivot ₹8,469.00 is 13.6% above the last close ₹7,458.00.** Does not qualify — fails clear uptrend, prior uptrend, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/POLYCAB.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +3.7%, Nifty 500 +2.9%, Nifty 100 +1.6%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2019-04-16 (7.7 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.79x the average day of the 10 weeks before them — about the same — week by week 0.77x → 0.87x → 0.60x (mixed), while the price went +0.4%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (470,412 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 363,589 | 0.77x | -1.1% |
| 2026-12-11 | 5 | 411,114 | 0.87x | +1.1% |
| 2026-12-15 (in progress) | 2 | 280,148 | 0.60x | +0.4% |
| **The 3 weeks** | 12 | 369,485 | **0.79x** | **+0.4%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹7,458.00 | ₹10,126.00 | ₹6,663.00 | 26.4% | ₹7,642.30 | ₹8,550.30 | 446,889 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹8,469.00 | 2026-10-12 | ₹8,469.00 |
| low −15% | 2026-11-19 | ₹7,238.00 |
| Pivot | 2026-10-12 | ₹8,469.00 |
| Last close | 2026-12-15 | ₹7,458.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 16.4% under the year's high ₹10,126.00 (2026-06-22) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 27.1% from ₹6,663.00 (2026-01-27) to ₹8,469.00 (2026-10-12) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.0%; the stock's usual weekly range 5.0%); ranges 6.3%, 9.9%, 4.8%, 4.9%, 5.1%, 2.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-15) traded 27.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-11-20) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 45 sessions (9.0 weeks) from 2026-10-12 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 14.5% from the base's high ₹8,469.00 to its low ₹7,238.00 (2026-11-19) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 14.5% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -9.5% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 14.5% down from the top, 1.2 months from the start (2026-10-12) to the low (2026-11-19) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 9.0 weeks, 2026-10-12 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23, 2026-11-20), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 91 then 87 (first third = 100); -16.5% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 29.9% over 24 weeks (2026-06-19 → 2026-12-04) and has improved for 2 weeks since; still 29.3% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -22.0%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -7.7% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-11-12 | Second base forming for 23 sessions; pivot ₹8,277.00 is 11.0% above the last close ₹7,458.00 | no | clear uptrend, prior uptrend, market new lows, rs in base, rs recovery, rs outperform |
| Cup with handle | 2026-10-12 | Breakout on 2026-11-12 over the pivot ₹7,975.00 on volume +30.9% vs normal; last close ₹7,458.00, -6.5% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge, breakout volume, rs in base, rs recovery, rs outperform |
| Double bottom | 2026-10-12 | Breakout on 2026-11-12 over the pivot ₹7,975.00 on volume +30.9% vs normal; last close ₹7,458.00, -6.5% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, second bottom, breakout volume, rs in base, rs recovery, rs outperform |
| Flat base | 2025-10-31 | Breakout on 2026-02-23 over the pivot ₹7,948.00 on volume -23.5% vs normal; last close ₹7,458.00, -6.2% from the pivot | no | flat depth, breakout volume, heavy selling |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
