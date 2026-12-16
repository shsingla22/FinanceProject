# GLAND — Gland Pharma Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-10-07 over the pivot ₹3,042.00 on volume +59.9% vs normal; last close ₹3,355.40, +10.3% from the pivot (the same base also meets the ascending base and flat base rules).** Qualifies — every core rule passes.

**§11:** +10.3% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/GLAND.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +95.7%, Nifty 500 +2.9%, Nifty Midcap 150 +4.2%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2020-11-20 (6.1 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings). It made its 52-week low ₹1,573.60 on 2026-03-16, with the Nifty 500 in a correction, and is +113.2% off it, above a rising 10-week average: a newcomer bouncing back (§12).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.66x the average day of the 10 weeks before them — lighter — week by week 0.73x → 0.50x → 0.88x (mixed), while the price went -0.2%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (453,794 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 329,397 | 0.73x | +2.3% |
| 2026-12-11 | 5 | 228,806 | 0.50x | -3.4% |
| 2026-12-15 (in progress) | 2 | 398,954 | 0.88x | +1.1% |
| **The 3 weeks** | 12 | 299,077 | **0.66x** | **-0.2%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹3,355.40 | ₹3,533.90 | ₹1,573.60 | 5.1% | ₹3,224.12 | ₹2,825.40 | 429,766 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-08-10 | ₹2,667.30 |
| top +13% | 2026-08-11 | ₹2,988.40 |
| 2nd base low | 2026-08-25 | ₹2,776.10 |
| Pivot | 2026-09-07 | ₹3,042.00 |
| Breakout | 2026-10-07 | ₹3,150.60 |
| Last close | 2026-12-15 | ₹3,355.40 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-07-08): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-07-08): up 63.5% from ₹1,573.60 (2026-03-16) to ₹2,573.50 (2026-07-08) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.8%; the stock's usual weekly range 6.4%); ranges 5.7%, 5.5%, 6.3%, 4.6%, 6.4%, 10.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-08-28) traded 19.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-08-14, 2026-09-04); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-08-10 over ₹2,634.30 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +13.4% over that pivot, to ₹2,988.40 on 2026-08-11 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹2,776.10 is 5.4% above the first base's pivot ₹2,634.30 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 39 sessions (7.8 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 6 new three-month low(s) during the second base (the last on 2026-10-01) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-10-07 the stock closed at a 52-week high; the Nifty 500 stood 8.5% under its own | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +59.9% against the 50-day average on 2026-10-07 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹3,150.60, +3.6% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 7.1% down from the top, 0.5 months from the start (2026-08-11) to the low (2026-08-25) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 7.8 weeks, 2026-08-11 to 2026-10-06 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-08-14, 2026-09-04), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 104 then 107 (first third = 100); +7.6% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 0.0% under its 52-week high (2026-10-06) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-10-06: the stock +78.0%, the Nifty 500 +6.0% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +10.3% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-12-01 | Second base forming for 11 sessions; pivot ₹3,533.90 is 5.3% above the last close ₹3,355.40 | no | second length, market new lows, consolidation |
| Base on top of base | 2026-10-07 | Breakout on 2026-11-09 over the pivot ₹3,208.60 on volume +230.6% vs normal; last close ₹3,355.40, +4.6% from the pivot (the same base also meets the flat base rules) | no | rs in base |
| Base on top of base | 2026-07-07 | Breakout on 2026-08-10 over the pivot ₹2,634.30 on volume +11.3% vs normal; last close ₹3,355.40, +27.4% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, market new lows, breakout volume |
| Base on top of base | 2026-05-21 | Breakout on 2026-06-30 over the pivot ₹2,396.00 on volume +273.4% vs normal; last close ₹3,355.40, +40.0% from the pivot (the same base also meets the ascending base and flat base rules) | no | market new lows |
| Double bottom | 2025-09-29 | Breakout on 2026-05-18 over the pivot ₹1,984.90 on volume +5538.0% vs normal; last close ₹3,355.40, +69.0% from the pivot | no | base length, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
