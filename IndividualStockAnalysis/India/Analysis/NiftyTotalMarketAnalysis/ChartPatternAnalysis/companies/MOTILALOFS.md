# MOTILALOFS — Motilal Oswal Financial Services Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-12-09 over the pivot ₹1,277.80 on volume +189.9% vs normal; last close ₹1,304.80, +2.1% from the pivot (the same base also meets the flat base rules).** Does not qualify — fails second length, market new lows, consolidation.

**§11:** +2.1% from the pivot, its RS line at a 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/MOTILALOFS.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +53.6%, Nifty 500 +2.9%, Nifty Midcap 150 +4.2%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2007-09-11 (19.3 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.05x the average day of the 10 weeks before them — about the same — week by week 0.81x → 1.24x → 1.19x (mixed), while the price went +6.8%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,386,894 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 1,125,775 | 0.81x | +1.5% |
| 2026-12-11 | 5 | 1,717,442 | 1.24x | +4.4% |
| 2026-12-15 (in progress) | 2 | 1,656,586 | 1.19x | +0.7% |
| **The 3 weeks** | 12 | 1,460,771 | **1.05x** | **+6.8%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,304.80 | ₹1,330.00 | ₹614.90 | 1.9% | ₹1,155.80 | ₹1,021.34 | 1,469,017 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-05 | ₹1,095.00 |
| top +17% | 2026-11-17 | ₹1,277.80 |
| 2nd base low | 2026-11-20 | ₹1,186.80 |
| Pivot | 2026-11-17 | ₹1,277.80 |
| Breakout | 2026-12-09 | ₹1,279.50 |
| Last close | 2026-12-15 | ₹1,304.80 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-10-07): the left peak is 0.6% under the year's high ₹1,097.10 (2025-10-28); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-10-07): up 77.3% from ₹614.90 (2026-03-23) to ₹1,090.25 (2026-10-07) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 4.1%; the stock's usual weekly range 6.8%); ranges 7.5%, 5.2%, 4.6%, 7.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-04) traded 78.2% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08, 2026-11-13); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-11-05 over ₹1,090.25 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +17.2% over that pivot, to ₹1,277.80 on 2026-11-17 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹1,186.80 is 8.9% above the first base's pivot ₹1,090.25 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 15 sessions (3.0 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-12-09 the stock closed at a 52-week high; the Nifty 500 stood 0.3% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +189.9% against the 50-day average on 2026-12-09 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,279.50, +0.1% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 7.1% down from the top, 0.1 months from the start (2026-11-17) to the low (2026-11-20) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.0 weeks, 2026-11-17 to 2026-12-08 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-11-20, 2026-12-08), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 102 then 100 (first third = 100); +0.8% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 2.2% under its 52-week high (2026-12-04) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +49.2%, the Nifty 500 +9.5% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +17.2% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-10-07 | Breakout on 2026-11-05 over the pivot ₹1,090.25 on volume +206.0% vs normal; last close ₹1,304.80, +19.7% from the pivot | no | flat length, flat depth, consolidation |
| Base on top of base | 2026-09-07 | Breakout on 2026-10-06 over the pivot ₹1,060.20 on volume +67.8% vs normal; last close ₹1,304.80, +23.1% from the pivot (the same base also meets the ascending base and flat base rules) | no | clear uptrend, second length, consolidation |
| Base on top of base | 2026-06-15 | Breakout on 2026-08-21 over the pivot ₹989.75 on volume +45.8% vs normal; last close ₹1,304.80, +31.8% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, market new lows |
| Base on top of base | 2026-05-06 | Breakout on 2026-06-15 over the pivot ₹909.00 on volume +111.6% vs normal; last close ₹1,304.80, +43.5% from the pivot (the same base also meets the ascending base and flat base rules) | no | clear uptrend, market new lows, rs recovery |
| Cup with handle | 2026-02-11 | Breakout on 2026-05-04 over the pivot ₹835.50 on volume +178.6% vs normal; last close ₹1,304.80, +56.2% from the pivot | no | clear uptrend, base length, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
