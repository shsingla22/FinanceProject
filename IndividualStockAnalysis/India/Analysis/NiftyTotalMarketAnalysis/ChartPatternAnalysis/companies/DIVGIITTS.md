# DIVGIITTS — DIVGI TORQTRANSFER SYST L

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-08-11 over the pivot ₹1,074.25 on volume -34.8% vs normal; last close ₹720.05, -33.0% from the pivot — since fallen below the base's last low.** Does not qualify — fails flat depth, breakout volume.

**§11:** -33.0% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/DIVGIITTS.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 960). It ranks 960 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +18.6%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2023-03-14 (3.8 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.34x the average day of the 10 weeks before them — heavier — week by week 1.35x → 1.42x → 1.14x (mixed), while the price went -4.7%: **selling — heavier volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (117,328 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 158,809 | 1.35x | +2.3% |
| 2026-12-11 | 5 | 166,036 | 1.42x | -5.4% |
| 2026-12-15 (in progress) | 2 | 133,290 | 1.14x | -1.6% |
| **The 3 weeks** | 12 | 157,567 | **1.34x** | **-4.7%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹720.05 | ₹1,329.80 | ₹574.00 | 45.9% | ₹838.36 | ₹964.02 | 122,566 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −17% | 2026-07-21 | ₹890.00 |
| base high ₹1,074.25 | 2026-08-10 | ₹1,074.25 |
| Pivot | 2026-08-10 | ₹1,074.25 |
| Breakout | 2026-08-11 | ₹1,076.40 |
| Last close | 2026-12-15 | ₹720.05 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 86.1% from ₹572.30 (2025-06-23) to ₹1,065.00 (2026-07-01) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 4.7%; the stock's usual weekly range 7.9%); ranges 9.4%, 10.5%, 8.0%, 6.7%, 9.2%, 21.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-24) traded 7.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-08-14); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 29 sessions (5.8 weeks) from 2026-07-01 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 17.2% from the base's high ₹1,074.25 to its low ₹890.00 (2026-07-21) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 17.2% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +2.3% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +70.5% from the cup with handle pivot ₹624.50 (breakout 2026-02-04) to the base's start | ✅ pass |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | -34.8% against the 50-day average on 2026-08-11 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,076.40, +0.2% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 16.4% down from the top, 0.7 months from the start (2026-07-01) to the low (2026-07-21) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 5.8 weeks, 2026-07-01 to 2026-08-10 — a flat base of 5+ weeks | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-07-03), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 99 then 107 (first third = 100); +1.5% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 0.0% under its 52-week high (2026-08-10) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-08-10: the stock +71.4%, the Nifty 500 +1.3% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +1.5% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-02-16 | Breakout on 2026-06-15 over the pivot ₹850.00 on volume +282.9% vs normal; last close ₹720.05, -15.3% from the pivot (the same base also meets the ascending base rules) | no | short advance |
| Double bottom | 2026-02-16 | Breakout on 2026-04-15 over the pivot ₹774.40 on volume +1048.6% vs normal; last close ₹720.05, -7.0% from the pivot | no | base length, second bottom, rs in base |
| Double bottom | 2025-08-25 | Breakout on 2026-02-13 over the pivot ₹673.65 on volume +4858.3% vs normal; last close ₹720.05, +6.9% from the pivot (another base of the same kind, from 2025-09-25, broke out the same day) | no | clear uptrend, vs market, rs outperform |
| Base on top of base | 2025-08-20 | Breakout on 2026-02-13 over the pivot ₹700.00 on volume +4858.3% vs normal; last close ₹720.05, +2.9% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, on top, rs outperform |
| Cup with handle | 2025-11-17 | Breakout on 2026-02-04 over the pivot ₹624.50 on volume +10.0% vs normal; last close ₹720.05, +15.3% from the pivot | no | vs market, base length, upper half, above 10wk, no wedge, breakout volume, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
