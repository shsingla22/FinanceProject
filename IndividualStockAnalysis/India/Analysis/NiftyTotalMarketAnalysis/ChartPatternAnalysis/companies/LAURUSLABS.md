# LAURUSLABS — Laurus Labs Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-06-23 over the pivot ₹1,457.00 on volume +94.9% vs normal; last close ₹2,750.00, +88.7% from the pivot.** Does not qualify — fails short advance, second length, market new lows, consolidation.

**§11 — the time to sell:** +88.7% above the pivot, its RS line at a 52-week high: "the time to sell is when the stock has advanced rapidly, is extended materially from its base and is showing high relative price strength".

![weekly chart with the general market](../charts/LAURUSLABS.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +169.6%, Nifty 500 +2.0%, Nifty 100 +0.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2016-12-19 (10.0 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.11x the average day of the 10 weeks before them — about the same — week by week 1.16x → 0.94x → 1.43x (mixed), while the price went +19.8%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (2,301,224 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 2,672,811 | 1.16x | +9.1% |
| 2026-12-04 | 5 | 2,167,966 | 0.94x | +3.5% |
| 2026-12-08 (in progress) | 2 | 3,294,014 | 1.43x | +6.1% |
| **The 3 weeks** | 11 | 2,556,282 | **1.11x** | **+19.8%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,750.00 | ₹2,776.60 | ₹917.95 | 1.0% | ₹2,340.72 | ₹1,899.00 | 2,405,890 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-05-04 | ₹1,166.40 |
| top +27% | 2026-06-05 | ₹1,450.10 |
| 2nd base low | 2026-06-16 | ₹1,342.90 |
| Pivot | 2026-06-08 | ₹1,457.00 |
| Breakout | 2026-06-23 | ₹1,481.00 |
| Last close | 2026-12-08 | ₹2,750.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-01-07): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-01-07): up 127.7% from ₹501.15 (2025-01-27) to ₹1,141.00 (2026-01-07) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 3.5%; the stock's usual weekly range 5.9%); ranges 6.4%, 6.0%, 5.8%, 5.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-06-19) traded 103.6% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-05-08, 2026-05-15); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-05-04 over ₹1,144.85 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +26.7% over that pivot, to ₹1,450.10 on 2026-06-05 | ❌ **fail** |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹1,342.90 is 17.3% above the first base's pivot ₹1,144.85 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 12 sessions (2.4 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-06-23 the stock closed at a 52-week high; the Nifty 500 stood 4.5% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +94.9% against the 50-day average on 2026-06-23 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,481.00, +1.6% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 7.4% down from the top, 0.4 months from the start (2026-06-05) to the low (2026-06-16) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 2.4 weeks, 2026-06-05 to 2026-06-22 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-06-05), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 97 then 98 (first third = 100); -4.2% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 4.2% under its 52-week high (2026-06-05) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-06-22: the stock +42.9%, the Nifty 500 -2.0% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +5.1% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-04-16 | Breakout on 2026-05-04 over the pivot ₹1,144.85 on volume +180.2% vs normal; last close ₹2,750.00, +140.2% from the pivot (the same base also meets the flat base rules) | no | second length, market new lows, consolidation, rs in base |
| Double bottom | 2026-01-07 | Breakout on 2026-04-15 over the pivot ₹1,103.55 on volume +1.3% vs normal; last close ₹2,750.00, +149.2% from the pivot | no | vs market, second bottom, breakout volume |
| Base on top of base | 2025-11-17 | Breakout on 2025-12-19 over the pivot ₹1,040.20 on volume +41.6% vs normal; last close ₹2,750.00, +164.4% from the pivot | no | market new lows |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
