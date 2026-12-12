# ADANIENT — Adani Enterprises Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 23 sessions; pivot ₹2,785.80 is 8.5% above the last close ₹2,566.80.** Does not qualify — fails clear uptrend, flat length, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/ADANIENT.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +14.6%, Nifty 500 +2.0%, Nifty 100 +0.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1997-06-04 (29.5 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.35x the average day of the 10 weeks before them — heavier — week by week 1.23x → 1.53x → 1.13x (mixed), while the price went -5.2%: **selling — heavier volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,442,375 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 1,776,135 | 1.23x | -2.5% |
| 2026-12-04 | 5 | 2,205,884 | 1.53x | -1.0% |
| 2026-12-08 (in progress) | 2 | 1,630,922 | 1.13x | -1.8% |
| **The 3 weeks** | 11 | 1,945,073 | **1.35x** | **-5.2%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,566.80 | ₹3,245.00 | ₹1,753.00 | 20.9% | ₹2,633.09 | ₹2,885.66 | 1,610,375 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹2,785.80 | 2026-11-05 | ₹2,785.80 |
| low −9% | 2026-12-08 | ₹2,547.10 |
| Pivot | 2026-11-05 | ₹2,785.80 |
| Last close | 2026-12-08 | ₹2,566.80 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 14.2% under the year's high ₹3,245.00 (2026-07-06) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 58.9% from ₹1,753.00 (2026-03-30) to ₹2,785.80 (2026-11-05) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 3.8%; the stock's usual weekly range 6.4%); ranges 7.7%, 3.7%, 4.3%, 5.8%, 5.9%, 3.2% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-08) traded 50.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 23 sessions (4.6 weeks) from 2026-11-05 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 8.6% from the base's high ₹2,785.80 to its low ₹2,547.10 (2026-12-08) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 8.6% deep | ✅ pass |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -5.8% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 8.6% down from the top, 1.1 months from the start (2026-11-05) to the low (2026-12-08) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.6 weeks, 2026-11-05 to 2026-12-08 — a square box (4–7 weeks, 8.6% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-11-08, 2026-12-04), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 97 then 93 (first third = 100); -9.1% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 23.3% over 23 weeks (2026-07-03 → 2026-12-08) and has improved for 0 weeks since; still 23.3% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock -13.6%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -10.3% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-06-05 | Breakout on 2026-07-01 over the pivot ₹3,105.00 on volume +27.4% vs normal; last close ₹2,566.80, -17.3% from the pivot — since fallen below the base's last low | no | clear uptrend, flat length, breakout volume, consolidation |
| Double bottom | 2026-01-05 | Breakout on 2026-04-23 over the pivot ₹2,288.00 on volume +47.4% vs normal; last close ₹2,566.80, +12.2% from the pivot | no | clear uptrend, prior uptrend, second bottom, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
