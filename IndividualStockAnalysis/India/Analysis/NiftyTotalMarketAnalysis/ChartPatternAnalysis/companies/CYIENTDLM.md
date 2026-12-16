# CYIENTDLM — CYIENT DLM LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 21 sessions; pivot ₹910.80 is 6.6% above the last close ₹854.25.** Does not qualify — fails clear uptrend, flat length, flat depth, consolidation.

![weekly chart with the general market](../charts/CYIENTDLM.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 686). Its size segment is the Nifty Microcap 250. Over the last year: the stock +103.1%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2023-07-10 (3.4 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.40x the average day of the 10 weeks before them — lighter — week by week 0.50x → 0.37x → 0.21x (falling), while the price went +8.5%: **rising on lighter volume**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (586,097 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 295,655 | 0.50x | +6.0% |
| 2026-12-11 | 5 | 214,884 | 0.37x | +5.0% |
| 2026-12-15 (in progress) | 2 | 124,891 | 0.21x | -2.5% |
| **The 3 weeks** | 12 | 233,540 | **0.40x** | **+8.5%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹854.25 | ₹1,061.00 | ₹265.20 | 19.5% | ₹820.88 | ₹728.25 | 539,579 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −19% | 2026-11-25 | ₹740.00 |
| base high ₹910.80 | 2026-12-08 | ₹910.80 |
| Pivot | 2026-12-08 | ₹910.80 |
| Last close | 2026-12-15 | ₹854.25 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 15.7% under the year's high ₹1,061.00 (2026-10-14) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 237.2% from ₹265.20 (2026-03-30) to ₹894.30 (2026-11-16) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 6.0%; the stock's usual weekly range 10.0%); ranges 10.4%, 11.1%, 11.9%, 9.8%, 5.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 78.2% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 21 sessions (4.2 weeks) from 2026-11-16 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 18.8% from the base's high ₹910.80 to its low ₹740.00 (2026-11-25) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 18.8% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +8.2% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -7.7% from the cup with handle pivot ₹968.70 (breakout 2026-10-07) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 17.3% down from the top, 0.3 months from the start (2026-11-16) to the low (2026-11-25) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.2 weeks, 2026-11-16 to 2026-12-15 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-27), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 106 then 106 (first third = 100); +3.9% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 24.6% over 4 weeks (2026-10-09 → 2026-11-08) and has improved for 6 weeks since; still 19.0% under its high | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +82.3%, the Nifty 500 +5.7% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +7.4% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| High tight flag | 2026-09-08 | Breakout on 2026-10-14 over the pivot ₹1,020.00 on volume +17.8% vs normal; last close ₹854.25, -16.2% from the pivot (the same base also meets the flat base rules) | no | pole gain, pole weeks, breakout volume |
| Cup with handle | 2026-09-08 | Breakout on 2026-10-07 over the pivot ₹968.70 on volume +106.5% vs normal; last close ₹854.25, -11.8% from the pivot — since fallen below the base's last low | no | vs market, rounded, base length, upper half, consolidation |
| Flat base | 2026-07-22 | Breakout on 2026-08-17 over the pivot ₹737.00 on volume -26.8% vs normal; last close ₹854.25, +15.9% from the pivot | no | flat length, flat depth, breakout volume, consolidation |
| Base on top of base | 2026-06-02 | Breakout on 2026-07-03 over the pivot ₹499.30 on volume +540.2% vs normal; last close ₹854.25, +71.1% from the pivot | no | clear uptrend, market new lows |
| Flat base | 2026-05-08 | Breakout on 2026-06-02 over the pivot ₹445.95 on volume -54.3% vs normal; last close ₹854.25, +91.6% from the pivot | no | clear uptrend, flat length, breakout volume, consolidation, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
