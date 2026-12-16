# MANINDS — MAN INDUSTRIES (I) LTD.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-08-18 over the pivot ₹638.70 on volume +30.2% vs normal; last close ₹616.00, -3.6% from the pivot.** Does not qualify — fails flat depth, breakout volume.

**§11:** -3.5% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/MANINDS.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 669). Its size segment is the Nifty Microcap 250. Over the last year: the stock +39.6%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2005-06-24 (21.5 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.55x the average day of the 10 weeks before them — lighter — week by week 0.74x → 0.30x → 0.67x (mixed), while the price went -10.9%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (930,655 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 690,636 | 0.74x | +2.6% |
| 2026-12-11 | 5 | 278,943 | 0.30x | -7.1% |
| 2026-12-15 (in progress) | 2 | 622,332 | 0.67x | -6.6% |
| **The 3 weeks** | 12 | 507,713 | **0.55x** | **-10.9%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹616.00 | ₹1,039.70 | ₹302.05 | 40.8% | ₹736.71 | ₹693.34 | 582,167 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −21% | 2026-07-23 | ₹507.55 |
| base high ₹638.70 | 2026-08-12 | ₹638.70 |
| Pivot | 2026-08-12 | ₹638.70 |
| Breakout | 2026-08-18 | ₹645.15 |
| Last close | 2026-12-15 | ₹616.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 106.5% from ₹302.05 (2026-02-02) to ₹623.70 (2026-06-18) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 6.3%; the stock's usual weekly range 10.5%); ranges 8.0%, 6.7%, 4.7%, 6.2%, 15.9%, 18.9% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-31) traded 22.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-08-14, 2026-08-21); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 42 sessions (8.4 weeks) from 2026-06-18 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 20.5% from the base's high ₹638.70 to its low ₹507.55 (2026-07-23) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 20.5% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -4.9% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +30.2% against the 50-day average on 2026-08-18 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹645.15, +1.0% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 18.6% down from the top, 1.1 months from the start (2026-06-18) to the low (2026-07-23) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 8.4 weeks, 2026-06-18 to 2026-08-17 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-07-17), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 92 then 101 (first third = 100); +5.4% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 0.0% under its 52-week high (2026-08-17) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-08-17: the stock +67.1%, the Nifty 500 -0.8% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +10.3% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-04-27 | Breakout on 2026-05-20 over the pivot ₹575.00 on volume +194.1% vs normal; last close ₹616.00, +7.1% from the pivot | no | flat length, consolidation |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
