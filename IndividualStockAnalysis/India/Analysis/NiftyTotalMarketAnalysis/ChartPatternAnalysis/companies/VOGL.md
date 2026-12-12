# VOGL — VEDANTA OIL AND GAS LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 30 sessions; pivot ₹32.90 is 13.7% above the last close ₹28.93.** Does not qualify — fails clear uptrend, prior uptrend, rs in base, rs recovery.

![weekly chart with the general market](../charts/VOGL.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 499). Its size segment is the Nifty Smallcap 250. Over the last year: the stock -19.9%, Nifty 500 +5.8%, Nifty Smallcap 250 +4.6%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2026-06-15 (0.5 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.33x the average day of the 10 weeks before them — lighter — week by week 0.32x → 0.36x → 0.30x (mixed), while the price went -0.9%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (24,698,858 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 7,811,937 | 0.32x | +0.8% |
| 2026-12-04 | 5 | 9,000,183 | 0.36x | -0.3% |
| 2026-12-11 | 5 | 7,337,577 | 0.30x | -1.4% |
| **The 3 weeks** | 14 | 8,066,896 | **0.33x** | **-0.9%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹28.93 | ₹47.60 | ₹26.41 | 39.2% | ₹29.76 | — | 19,953,319 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹32.90 | 2026-10-30 | ₹32.90 |
| low −13% | 2026-11-25 | ₹28.51 |
| Pivot | 2026-10-30 | ₹32.90 |
| Last close | 2026-12-11 | ₹28.93 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 30.9% under the year's high ₹47.60 (2026-07-03) — a lower high: the stock was not rising into the base | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 24.6% from ₹26.41 (2026-10-23) to ₹32.90 (2026-10-30) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 5 tight week(s) of the last 6 (range ≤ 7.1%; the stock's usual weekly range 11.8%); ranges 8.0%, 3.7%, 6.1%, 4.6%, 5.9%, 5.2% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 32.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 30 sessions (6.0 weeks) from 2026-10-30 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 13.3% from the base's high ₹32.90 to its low ₹28.51 (2026-11-25) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 13.3% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -7.4% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 13.3% down from the top, 0.9 months from the start (2026-10-30) to the low (2026-11-25) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 6.0 weeks, 2026-10-30 to 2026-12-11 — a flat base of 5+ weeks | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-10-30, 2026-11-20), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 91 then 90 (first third = 100); -13.5% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 35.0% over 23 weeks (2026-07-03 → 2026-12-11) and has improved for 0 weeks since; still 35.0% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | under six months of history | — n/a |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -13.5% over the base's last 6 weeks | ❌ **fail** |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
