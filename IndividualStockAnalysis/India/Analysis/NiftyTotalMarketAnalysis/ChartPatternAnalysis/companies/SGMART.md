# SGMART — SG MART LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-11-13 over the pivot ₹928.45 on volume -21.7% vs normal; last close ₹800.65, -13.8% from the pivot — since fallen below the base's last low.** Does not qualify — fails second length, market new lows, breakout volume, consolidation.

**§11:** -13.8% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/SGMART.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 608). Its size segment is the Nifty Microcap 250. Over the last year: the stock +127.9%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2025-09-12 (1.2 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 9.72x the average day of the 10 weeks before them — heavier — week by week 19.35x → 5.12x → 1.96x (falling), while the price went -27.0%: **selling — heavier volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (638,696 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 12,359,682 | 19.35x | -16.8% |
| 2026-12-04 | 5 | 3,272,982 | 5.12x | -12.0% |
| 2026-12-08 (in progress) | 2 | 1,249,157 | 1.96x | -0.3% |
| **The 3 weeks** | 11 | 6,209,269 | **9.72x** | **-27.0%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹800.65 | ₹1,254.40 | ₹313.10 | 36.2% | ₹866.42 | ₹745.87 | 1,927,246 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-10-29 | ₹864.55 |
| top +9% | 2026-10-29 | ₹913.75 |
| 2nd base low | 2026-11-02 | ₹836.30 |
| Pivot | 2026-11-05 | ₹928.45 |
| Breakout | 2026-11-13 | ₹941.45 |
| Last close | 2026-12-08 | ₹800.65 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-08-26): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-08-26): up 174.9% from ₹313.10 (2026-01-21) to ₹860.60 (2026-08-26) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 5.3%; the stock's usual weekly range 8.8%); ranges 16.2%, 10.5%, 9.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-08) traded 34.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-30); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-10-29 over ₹842.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +8.5% over that pivot, to ₹913.75 on 2026-10-29 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹836.30 is 0.7% under the first base's pivot ₹842.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 11 sessions (2.2 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-11-13 the stock closed at a 52-week high; the Nifty 500 stood 1.5% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | -21.7% against the 50-day average on 2026-11-13 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹941.45, +1.4% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 8.5% down from the top, 0.1 months from the start (2026-10-29) to the low (2026-11-02) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 2.2 weeks, 2026-10-29 to 2026-11-12 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-30), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 96 then 98 (first third = 100); -2.4% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 2.4% under its 52-week high (2026-10-30) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-11-12: the stock +52.7%, the Nifty 500 +6.7% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +12.4% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-08-26 | Breakout on 2026-10-29 over the pivot ₹842.00 on volume +1839.3% vs normal; last close ₹800.65, -4.9% from the pivot | no | vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge, handle drop |
| Base on top of base | 2026-07-08 | Breakout on 2026-07-24 over the pivot ₹697.00 on volume +143.5% vs normal; last close ₹800.65, +14.9% from the pivot | no | second length, market new lows, consolidation |
| Cup with handle | 2026-05-21 | Breakout on 2026-07-08 over the pivot ₹633.00 on volume +2829.9% vs normal; last close ₹800.65, +26.5% from the pivot | no | vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge, rs in base |
| Double bottom | 2026-05-21 | Breakout on 2026-07-08 over the pivot ₹633.00 on volume +2829.9% vs normal; last close ₹800.65, +26.5% from the pivot | no | vs market, base length, second bottom, rs in base |
| Base on top of base | 2026-05-08 | Breakout on 2026-07-08 over the pivot ₹638.10 on volume +2829.9% vs normal; last close ₹800.65, +25.5% from the pivot (the same base also meets the flat base rules) | no | market new lows, rs in base |
| Base on top of base | 2026-04-10 | Breakout on 2026-05-08 over the pivot ₹589.90 on volume +453.5% vs normal; last close ₹800.65, +35.7% from the pivot (the same base also meets the flat base rules) | no | short advance, second length, market new lows, consolidation |
| Double bottom | 2026-02-27 | Breakout on 2026-03-25 over the pivot ₹463.15 on volume -7.2% vs normal; last close ₹800.65, +72.9% from the pivot | no | base length, breakout volume, consolidation |
| Flat base | 2026-02-27 | Breakout on 2026-03-25 over the pivot ₹479.10 on volume -7.2% vs normal; last close ₹800.65, +67.1% from the pivot | no | flat length, breakout volume, consolidation |
| Base on top of base | 2026-02-11 | Breakout on 2026-02-27 over the pivot ₹448.00 on volume +155.0% vs normal; last close ₹800.65, +78.7% from the pivot | no | second length, market new lows, consolidation |
| Flat base | 2025-09-19 | Breakout on 2026-02-09 over the pivot ₹397.20 on volume +768.1% vs normal; last close ₹800.65, +101.6% from the pivot | no | flat depth, three bottoms |
| Double bottom | 2025-09-19 | Breakout on 2025-12-24 over the pivot ₹376.00 on volume +152.4% vs normal; last close ₹800.65, +112.9% from the pivot (another base of the same kind, from 2025-10-30, broke out the same day) | no | vs market, rs in base |
| Base on top of base | 2025-11-14 | Breakout on 2025-12-24 over the pivot ₹367.00 on volume +152.4% vs normal; last close ₹800.65, +118.2% from the pivot | no | market new lows |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
