# SIGMAADV — SIGMA ADVANCED SYSTEM LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-12-01 over the pivot ₹979.90 on volume -34.6% vs normal; last close ₹1,050.20, +7.2% from the pivot.** Does not qualify — fails clear uptrend, flat length, flat depth, breakout volume, consolidation, rs recovery.

**§11:** +7.2% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/SIGMAADV.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 415). Its size segment is the Nifty Smallcap 250. Over the last year: the stock +427.1%, Nifty 500 +2.0%, Nifty Smallcap 250 +8.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2007-07-19 (19.4 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.94x the average day of the 10 weeks before them — about the same — week by week 0.39x → 1.45x → 0.77x (mixed), while the price went +14.2%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (331,596 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 129,576 | 0.39x | +0.9% |
| 2026-12-04 | 5 | 479,777 | 1.45x | +14.0% |
| 2026-12-08 (in progress) | 2 | 254,566 | 0.77x | -0.8% |
| **The 3 weeks** | 11 | 311,484 | **0.94x** | **+14.2%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,050.20 | ₹1,165.00 | ₹140.10 | 9.8% | ₹938.03 | ₹745.19 | 325,691 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹979.90 | 2026-11-05 | ₹979.90 |
| low −19% | 2026-11-16 | ₹790.85 |
| Pivot | 2026-11-05 | ₹979.90 |
| Breakout | 2026-12-01 | ₹1,023.60 |
| Last close | 2026-12-08 | ₹1,050.20 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 15.9% under the year's high ₹1,165.00 (2026-10-06) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 599.4% from ₹140.10 (2026-03-16) to ₹979.90 (2026-11-05) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 8.5%; the stock's usual weekly range 14.1%); ranges 13.5%, 14.1%, 19.7%, 7.8%, 12.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-13) traded 78.6% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-12-04); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 17 sessions (3.4 weeks) from 2026-11-05 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 19.3% from the base's high ₹979.90 to its low ₹790.85 (2026-11-16) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 19.3% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +2.8% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | -34.6% against the 50-day average on 2026-12-01 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,023.60, +4.5% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 19.3% down from the top, 0.4 months from the start (2026-11-05) to the low (2026-11-16) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.4 weeks, 2026-11-05 to 2026-11-30 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-13), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 102 then 106 (first third = 100); -1.4% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 28.8% over 6 weeks (2026-10-01 → 2026-11-13) and has improved for 3 weeks since; still 18.9% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-11-30: the stock +129.5%, the Nifty 500 +7.6% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +9.6% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| High tight flag | 2026-06-25 | Breakout on 2026-08-03 over the pivot ₹638.10 on volume -58.6% vs normal; last close ₹1,050.20, +64.6% from the pivot | no | pole weeks, flag depth, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
