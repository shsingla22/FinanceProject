# RUBICON — Rubicon Research Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-04-09 over the pivot ₹822.00 on volume +248.1% vs normal; last close ₹2,051.20, +149.5% from the pivot (the same base also meets the flat base rules).** Qualifies — every core rule passes.

**§11 — the time to sell:** +149.5% above the pivot, its RS line at a 52-week high: "the time to sell is when the stock has advanced rapidly, is extended materially from its base and is showing high relative price strength".

![weekly chart with the general market](../charts/RUBICON.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +222.9%, Nifty 500 +2.9%, Nifty Smallcap 250 +10.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2025-10-16 (1.2 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.99x the average day of the 10 weeks before them — about the same — week by week 1.37x → 0.62x → 0.98x (mixed), while the price went +9.7%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (253,480 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 346,738 | 1.37x | +5.9% |
| 2026-12-11 | 5 | 157,398 | 0.62x | -0.0% |
| 2026-12-15 (in progress) | 2 | 248,158 | 0.98x | +3.6% |
| **The 3 weeks** | 12 | 251,416 | **0.99x** | **+9.7%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,051.20 | ₹2,070.00 | ₹609.25 | 0.9% | ₹1,755.07 | ₹1,597.79 | 238,272 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-02-03 | ₹721.90 |
| top +17% | 2026-02-05 | ₹822.00 |
| 2nd base low | 2026-03-05 | ₹732.05 |
| Pivot | 2026-02-05 | ₹822.00 |
| Breakout | 2026-04-09 | ₹856.20 |
| Last close | 2026-12-15 | ₹2,051.20 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2025-11-17): only 20 sessions of history before the left peak | — n/a |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2025-11-17): only 20 sessions of history before the left peak | — n/a |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 4.8%; the stock's usual weekly range 8.0%); ranges 7.4%, 11.5%, 5.7%, 7.3%, 5.3%, 14.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-03-20) traded 48.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-02-06, 2026-04-10); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-02-03 over ₹704.65 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +16.7% over that pivot, to ₹822.00 on 2026-02-05 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹732.05 is 3.9% above the first base's pivot ₹704.65 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 41 sessions (8.2 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 8 new three-month low(s) during the second base (the last on 2026-03-30) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-04-09 the stock closed at a 52-week high; the Nifty 500 stood 8.6% under its own | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +248.1% against the 50-day average on 2026-04-09 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹856.20, +4.2% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 10.9% down from the top, 0.9 months from the start (2026-02-05) to the low (2026-03-05) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 8.2 weeks, 2026-02-05 to 2026-04-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-02-06, 2026-03-06), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 106 then 109 (first third = 100); +7.7% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 2.5% under its 52-week high (2026-04-02) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | under six months of history | — n/a |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +7.1% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-08-28 | Breakout on 2026-11-26 over the pivot ₹1,777.90 on volume +105.6% vs normal; last close ₹2,051.20, +15.4% from the pivot | no | vs market, rounded, upper half, rs recovery |
| Base on top of base | 2026-05-06 | Breakout on 2026-06-01 over the pivot ₹1,020.00 on volume +1496.7% vs normal; last close ₹2,051.20, +101.1% from the pivot | no | short advance, second length, market new lows, consolidation |
| Cup with handle | 2026-02-05 | Breakout on 2026-04-09 over the pivot ₹820.40 on volume +248.1% vs normal; last close ₹2,051.20, +150.0% from the pivot | no | depth, rounded, base length, shakeout, upper half, no wedge |
| Double bottom | 2026-02-05 | Breakout on 2026-04-09 over the pivot ₹820.40 on volume +248.1% vs normal; last close ₹2,051.20, +150.0% from the pivot | no | depth, base length, shakeout, upper half, no wedge |
| Flat base | 2025-11-17 | Breakout on 2026-02-04 over the pivot ₹754.80 on volume +703.7% vs normal; last close ₹2,051.20, +171.8% from the pivot | no | flat depth |
| Cup with handle | 2025-11-17 | Breakout on 2026-02-03 over the pivot ₹704.65 on volume +96.6% vs normal; last close ₹2,051.20, +191.1% from the pivot | no | vs market, base length, upper half, above 10wk |
| Double bottom | 2025-11-17 | Breakout on 2026-02-03 over the pivot ₹704.65 on volume +96.6% vs normal; last close ₹2,051.20, +191.1% from the pivot | no | vs market, base length, second bottom |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
