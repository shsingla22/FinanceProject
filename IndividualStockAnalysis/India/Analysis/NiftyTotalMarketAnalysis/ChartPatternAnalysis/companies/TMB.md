# TMB — Tamilnad Mercantile Bank Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-01-29 over the pivot ₹580.75 on volume +305.4% vs normal; last close ₹702.90, +21.0% from the pivot (the same base also meets the flat base rules).** Qualifies — every core rule passes.

**§11:** +21.0% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/TMB.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +38.0%, Nifty 500 +2.9%, Nifty Smallcap 250 +10.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2022-09-15 (4.2 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.53x the average day of the 10 weeks before them — heavier — week by week 1.12x → 1.69x → 2.13x (rising), while the price went -17.1%: **selling — heavier volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (184,344 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 206,425 | 1.12x | -7.9% |
| 2026-12-11 | 5 | 312,410 | 1.69x | -5.7% |
| 2026-12-15 (in progress) | 2 | 391,764 | 2.13x | -4.6% |
| **The 3 weeks** | 12 | 281,475 | **1.53x** | **-17.1%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹702.90 | ₹954.20 | ₹491.50 | 26.3% | ₹812.76 | ₹824.60 | 210,983 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2025-12-01 | ₹535.20 |
| top +6% | 2025-12-01 | ₹557.00 |
| 2nd base low | 2025-12-12 | ₹491.50 |
| Pivot | 2026-01-23 | ₹580.75 |
| Breakout | 2026-01-29 | ₹606.45 |
| Last close | 2026-12-15 | ₹702.90 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2025-11-10): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2025-11-10): up 31.4% from ₹401.00 (2025-04-07) to ₹527.00 (2025-11-10) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 2.6%; the stock's usual weekly range 4.3%); ranges 3.4%, 6.9%, 8.2%, 2.7%, 8.7%, 12.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2025-12-26) traded 33.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2025-12-05, 2026-01-09, 2026-02-01); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2025-12-01 over ₹527.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +5.7% over that pivot, to ₹557.00 on 2025-12-01 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹491.50 is 6.7% under the first base's pivot ₹527.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 40 sessions (8.0 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 4 new three-month low(s) during the second base (the last on 2026-01-23) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-01-29 the stock closed at a 52-week high; the Nifty 500 stood 4.0% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +305.4% against the 50-day average on 2026-01-29 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹606.45, +4.4% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 11.8% down from the top, 0.4 months from the start (2025-12-01) to the low (2025-12-12) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 8.0 weeks, 2025-12-01 to 2026-01-28 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2025-12-12), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 103 then 112 (first third = 100); +10.5% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 0.0% under its 52-week high (2026-01-28) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-01-28: the stock +24.2%, the Nifty 500 -0.9% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +15.2% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-07-27 | Breakout on 2026-08-31 over the pivot ₹917.00 on volume +87.2% vs normal; last close ₹702.90, -23.3% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | market new lows |
| Double bottom | 2026-07-27 | Breakout on 2026-08-26 over the pivot ₹895.65 on volume -49.0% vs normal; last close ₹702.90, -21.5% from the pivot | no | depth, vs market, base length, breakout volume |
| Base on top of base | 2026-04-28 | Breakout on 2026-07-10 over the pivot ₹799.40 on volume -15.5% vs normal; last close ₹702.90, -12.1% from the pivot (the same base also meets the flat base rules) | no | market new lows, breakout volume |
| Base on top of base | 2026-02-10 | Breakout on 2026-04-28 over the pivot ₹725.00 on volume +871.4% vs normal; last close ₹702.90, -3.0% from the pivot | no | short advance |
| Cup with handle | 2026-02-23 | Breakout on 2026-04-27 over the pivot ₹693.95 on volume +2272.3% vs normal; last close ₹702.90, +1.3% from the pivot | no | base length, upper half, above 10wk |
| Double bottom | 2026-02-23 | Breakout on 2026-04-08 over the pivot ₹650.50 on volume +7.5% vs normal; last close ₹702.90, +8.1% from the pivot | no | base length, breakout volume, consolidation |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
