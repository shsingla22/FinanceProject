# SANSERA — Sansera Engineering Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-04-22 over the pivot ₹2,478.00 on volume +181.9% vs normal; last close ₹5,413.10, +118.4% from the pivot (the same base also meets the flat base rules).** Qualifies — every core rule passes.

**§11 — the time to sell:** +118.5% above the pivot, its RS line at a 52-week high: "the time to sell is when the stock has advanced rapidly, is extended materially from its base and is showing high relative price strength".

![weekly chart with the general market](../charts/SANSERA.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +221.9%, Nifty 500 +2.9%, Nifty Smallcap 250 +10.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2021-09-24 (5.2 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.10x the average day of the 10 weeks before them — about the same — week by week 1.01x → 1.22x → 1.05x (mixed), while the price went +14.1%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (275,257 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 277,417 | 1.01x | +7.5% |
| 2026-12-11 | 5 | 336,182 | 1.22x | +6.0% |
| 2026-12-15 (in progress) | 2 | 288,879 | 1.05x | +0.2% |
| **The 3 weeks** | 12 | 303,813 | **1.10x** | **+14.1%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹5,413.10 | ₹5,500.00 | ₹1,597.60 | 1.6% | ₹4,679.09 | ₹3,955.65 | 240,547 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-02-11 | ₹2,190.20 |
| top +11% | 2026-02-23 | ₹2,387.40 |
| 2nd base low | 2026-03-13 | ₹1,946.10 |
| Pivot | 2026-04-17 | ₹2,478.00 |
| Breakout | 2026-04-22 | ₹2,547.00 |
| Last close | 2026-12-15 | ₹5,413.10 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-01-07): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-01-07): up 101.4% from ₹972.20 (2025-04-07) to ₹1,958.30 (2026-01-07) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 4.4%; the stock's usual weekly range 7.3%); ranges 12.9%, 9.2%, 7.9%, 12.4%, 8.9%, 13.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-04-02) traded 55.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-02-13); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-02-11 over ₹2,142.90 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +11.4% over that pivot, to ₹2,387.40 on 2026-02-23 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹1,946.10 is 9.2% under the first base's pivot ₹2,142.90 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 37 sessions (7.4 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 8 new three-month low(s) during the second base (the last on 2026-03-30) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-04-22 the stock closed at a 52-week high; the Nifty 500 stood 4.6% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +181.9% against the 50-day average on 2026-04-22 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹2,547.00, +2.8% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 18.5% down from the top, 0.6 months from the start (2026-02-23) to the low (2026-03-13) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 7.4 weeks, 2026-02-23 to 2026-04-21 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-03-13, 2026-04-02), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 106 then 107 (first third = 100); +1.9% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 1.5% under its 52-week high (2026-04-10) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-04-21: the stock +69.8%, the Nifty 500 -0.6% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +12.9% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-11-09 | Breakout on 2026-11-30 over the pivot ₹4,849.90 on volume +43.8% vs normal; last close ₹5,413.10, +11.6% from the pivot (the same base also meets the ascending base and flat base rules) | no | second length, market new lows, consolidation |
| Double bottom | 2026-09-23 | Breakout on 2026-11-04 over the pivot ₹4,330.50 on volume +4.7% vs normal; last close ₹5,413.10, +25.0% from the pivot | no | vs market, base length, second bottom, breakout volume, consolidation |
| Ascending base | 2026-08-10 | Breakout on 2026-09-18 over the pivot ₹4,183.60 on volume +22.4% vs normal; last close ₹5,413.10, +29.4% from the pivot | no | three pullbacks, market pullbacks, breakout volume |
| Ascending base | 2026-05-07 | Breakout on 2026-08-04 over the pivot ₹3,457.50 on volume -17.4% vs normal; last close ₹5,413.10, +56.6% from the pivot | no | three pullbacks, market pullbacks, breakout volume |
| Base on top of base | 2026-05-21 | Breakout on 2026-06-23 over the pivot ₹3,037.00 on volume +285.9% vs normal; last close ₹5,413.10, +78.2% from the pivot | no | market new lows |
| Double bottom | 2026-04-28 | Breakout on 2026-05-21 over the pivot ₹2,627.40 on volume +1219.1% vs normal; last close ₹5,413.10, +106.0% from the pivot | no | vs market, base length, second bottom, consolidation |
| Base on top of base | 2026-04-27 | Breakout on 2026-05-21 over the pivot ₹2,672.50 on volume +1219.1% vs normal; last close ₹5,413.10, +102.5% from the pivot (the same base also meets the flat base rules) | no | second length, market new lows, consolidation |
| Cup with handle | 2026-02-24 | Breakout on 2026-04-08 over the pivot ₹2,228.40 on volume +37.3% vs normal; last close ₹5,413.10, +142.9% from the pivot | no | rounded, base length, shakeout, upper half, above 10wk, no wedge, breakout volume, consolidation |
| Ascending base | 2026-02-03 | Breakout on 2026-04-08 over the pivot ₹2,228.40 on volume +37.3% vs normal; last close ₹5,413.10, +142.9% from the pivot | no | three pullbacks, market pullbacks, breakout volume |
| Base on top of base | 2026-01-05 | Breakout on 2026-02-11 over the pivot ₹2,142.90 on volume +429.9% vs normal; last close ₹5,413.10, +152.6% from the pivot (the same base also meets the flat base rules) | no | consolidation |
| Ascending base | 2025-09-18 | Breakout on 2026-02-10 over the pivot ₹1,958.30 on volume +841.1% vs normal; last close ₹5,413.10, +176.4% from the pivot | no | clear uptrend, three pullbacks, market pullbacks |
| Base on top of base | 2025-11-27 | Breakout on 2026-01-02 over the pivot ₹1,794.80 on volume +273.5% vs normal; last close ₹5,413.10, +201.6% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, market new lows |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
