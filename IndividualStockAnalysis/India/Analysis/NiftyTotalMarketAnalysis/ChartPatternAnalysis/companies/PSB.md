# PSB — PUNJAB & SIND BANK

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 38 sessions; pivot ₹22.95 is 4.5% above the last close ₹21.97.** Does not qualify — fails clear uptrend, prior uptrend, flat depth, sideways, rs recovery, rs outperform.

![weekly chart with the general market](../charts/PSB.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 440). Its size segment is the Nifty Smallcap 250. Over the last year: the stock -22.4%, Nifty 500 +1.6%, Nifty Smallcap 250 +9.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2010-12-30 (15.9 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.04x the average day of the 10 weeks before them — about the same — week by week 1.01x → 0.46x → 1.65x (mixed), while the price went -2.0%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (2,220,450 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 2,232,837 | 1.01x | -5.8% |
| 2026-12-04 | 5 | 1,028,049 | 0.46x | -0.0% |
| 2026-12-11 | 5 | 3,670,109 | 1.65x | +4.0% |
| **The 3 weeks** | 14 | 2,315,867 | **1.04x** | **-2.0%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹21.97 | ₹29.79 | ₹18.00 | 26.2% | ₹20.82 | ₹22.65 | 2,521,291 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −22% | 2026-10-23 | ₹18.00 |
| base high ₹22.95 | 2026-12-10 | ₹22.95 |
| Pivot | 2026-12-10 | ₹22.95 |
| Last close | 2026-12-11 | ₹21.97 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 30.7% under the year's high ₹32.46 (2025-10-31) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 9.7% from ₹20.50 (2026-03-30) to ₹22.49 (2026-10-19) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.5%; the stock's usual weekly range 5.8%); ranges 9.6%, 8.4%, 6.7%, 9.4%, 3.3%, 8.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-08) traded 60.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 4 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-30, 2026-11-13, 2026-11-20, 2026-12-11); 1 such down week(s) (2026-10-23) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 38 sessions (7.6 weeks) from 2026-10-19 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 21.6% from the base's high ₹22.95 to its low ₹18.00 (2026-10-23) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 21.6% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +12.6% across the base | ❌ **fail** |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -13.5% from the cup with handle pivot ₹26.00 (breakout 2026-05-07) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 20.0% down from the top, 0.1 months from the start (2026-10-19) to the low (2026-10-23) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 7.6 weeks, 2026-10-19 to 2026-12-11 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 2 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 106 then 104 (first third = 100); +6.7% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 31.2% over 40 weeks (2026-01-16 → 2026-10-23) and has improved for 7 weeks since; still 26.5% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-11: the stock -6.1%, the Nifty 500 +9.6% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +6.4% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-02-19 | Breakout on 2026-05-07 over the pivot ₹26.00 on volume +23.9% vs normal; last close ₹21.97, -15.5% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, rounded, base length, shakeout, breakout volume, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
