# GRSE — Garden Reach Shipbuilders & Engineers Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 23 sessions; pivot ₹2,304.00 is 6.8% above the last close ₹2,157.00.** Does not qualify — fails clear uptrend, prior uptrend, flat length, rs recovery, rs outperform.

![weekly chart with the general market](../charts/GRSE.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -11.8%, Nifty 500 +2.9%, Nifty Smallcap 250 +10.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2018-10-10 (8.2 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.92x the average day of the 10 weeks before them — about the same — week by week 1.06x → 0.96x → 0.47x (falling), while the price went +0.6%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (633,821 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 670,092 | 1.06x | +3.7% |
| 2026-12-11 | 5 | 606,417 | 0.96x | -0.1% |
| 2026-12-15 (in progress) | 2 | 299,582 | 0.47x | -3.0% |
| **The 3 weeks** | 12 | 581,809 | **0.92x** | **+0.6%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,157.00 | ₹3,339.00 | ₹1,842.00 | 35.4% | ₹2,107.60 | ₹2,400.02 | 664,640 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −13% | 2026-11-23 | ₹2,003.10 |
| base high ₹2,304.00 | 2026-12-10 | ₹2,304.00 |
| Pivot | 2026-12-10 | ₹2,304.00 |
| Last close | 2026-12-15 | ₹2,157.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 31.9% under the year's high ₹3,339.00 (2026-04-29) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 23.5% from ₹1,842.00 (2026-10-26) to ₹2,274.20 (2026-11-12) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 4.6%; the stock's usual weekly range 7.7%); ranges 6.8%, 6.3%, 7.7%, 5.2%, 4.9%, 4.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-20) traded 47.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 23 sessions (4.6 weeks) from 2026-11-12 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 13.1% from the base's high ₹2,304.00 to its low ₹2,003.10 (2026-11-23) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 13.1% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +5.9% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 11.9% down from the top, 0.4 months from the start (2026-11-12) to the low (2026-11-23) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.6 weeks, 2026-11-12 to 2026-12-15 — a square box (4–7 weeks, 11.9% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-20), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 102 then 102 (first third = 100); -3.2% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 35.2% over 28 weeks (2026-05-08 → 2026-11-20) and has improved for 4 weeks since; still 32.5% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -19.2%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -2.9% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2025-11-17 | Breakout on 2026-01-29 over the pivot ₹2,579.70 on volume +174.4% vs normal; last close ₹2,157.00, -16.4% from the pivot | no | clear uptrend, vs market, base length, rs recovery, rs outperform |
| Flat base | 2025-12-29 | Breakout on 2026-01-29 over the pivot ₹2,579.70 on volume +174.4% vs normal; last close ₹2,157.00, -16.4% from the pivot — since fallen below the base's last low | no | clear uptrend, flat length, flat depth, consolidation, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
