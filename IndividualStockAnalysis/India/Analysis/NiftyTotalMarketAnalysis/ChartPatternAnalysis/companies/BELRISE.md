# BELRISE — Belrise Industries Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-02-11 over the pivot ₹190.10 on volume +75.0% vs normal; last close ₹241.90, +27.2% from the pivot (the same base also meets the base on top of base and ascending base and flat base rules).** Qualifies — every core rule passes.

**§11:** +27.3% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/BELRISE.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +52.6%, Nifty 500 +2.9%, Nifty Smallcap 250 +10.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2025-05-28 (1.5 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.51x the average day of the 10 weeks before them — lighter — week by week 0.47x → 0.50x → 0.64x (rising), while the price went +0.4%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (5,179,476 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 2,416,031 | 0.47x | +0.7% |
| 2026-12-11 | 5 | 2,583,436 | 0.50x | -3.3% |
| 2026-12-15 (in progress) | 2 | 3,332,878 | 0.64x | +3.1% |
| **The 3 weeks** | 12 | 2,638,591 | **0.51x** | **+0.4%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹241.90 | ₹268.20 | ₹154.98 | 9.8% | ₹227.73 | ₹232.29 | 4,895,118 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2025-09-19 | ₹157.00 |
| top +2% | 2025-09-19 | ₹159.90 |
| 2nd base low | 2025-11-04 | ₹142.59 |
| Pivot | 2026-01-02 | ₹190.10 |
| Breakout | 2026-02-11 | ₹191.81 |
| Last close | 2026-12-15 | ₹241.90 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2025-08-19): only 58 sessions of history before the left peak | — n/a |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2025-08-19): only 58 sessions of history before the left peak | — n/a |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 5.7%; the stock's usual weekly range 9.5%); ranges 9.6%, 6.6%, 7.4%, 10.5%, 13.6%, 7.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2025-11-07) traded 50.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2025-11-14, 2025-12-26); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2025-09-19 over ₹156.91 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +1.9% over that pivot, to ₹159.90 on 2025-09-19 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹142.59 is 9.1% under the first base's pivot ₹156.91 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 98 sessions (19.6 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 5 new three-month low(s) during the second base (the last on 2026-02-01) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-02-11 the stock closed at a 52-week high; the Nifty 500 stood 1.3% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +75.0% against the 50-day average on 2026-02-11 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹191.81, +0.9% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 10.8% down from the top, 1.5 months from the start (2025-09-19) to the low (2025-11-04) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 19.6 weeks, 2025-09-19 to 2026-02-10 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2025-09-19, 2025-11-07), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 105 then 113 (first third = 100); +14.6% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 0.2% under its 52-week high (2026-02-06) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-02-10: the stock +32.8%, the Nifty 500 +4.7% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -0.2% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-06-22 | Breakout on 2026-08-10 over the pivot ₹252.00 on volume +37.5% vs normal; last close ₹241.90, -4.0% from the pivot (the same base also meets the flat base rules) | no | market new lows, breakout volume |
| Double bottom | 2026-06-25 | Breakout on 2026-08-03 over the pivot ₹239.70 on volume +12.4% vs normal; last close ₹241.90, +0.9% from the pivot | no | vs market, base length, second bottom, breakout volume |
| Cup with handle | 2026-05-08 | Breakout on 2026-06-09 over the pivot ₹223.50 on volume +699.3% vs normal; last close ₹241.90, +8.2% from the pivot | no | depth, vs market, rounded, base length, upper half, above 10wk |
| Flat base | 2026-05-08 | Breakout on 2026-06-09 over the pivot ₹228.80 on volume +699.3% vs normal; last close ₹241.90, +5.7% from the pivot | no | flat length |
| Base on top of base | 2026-04-20 | Breakout on 2026-05-07 over the pivot ₹226.30 on volume +12.9% vs normal; last close ₹241.90, +6.9% from the pivot (the same base also meets the ascending base rules) | no | second length, market new lows, breakout volume, consolidation |
| Cup with handle | 2026-03-10 | Breakout on 2026-04-09 over the pivot ₹200.40 on volume +83.8% vs normal; last close ₹241.90, +20.7% from the pivot | no | vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge, consolidation |
| Base on top of base | 2026-03-06 | Breakout on 2026-04-09 over the pivot ₹200.90 on volume +83.8% vs normal; last close ₹241.90, +20.4% from the pivot (the same base also meets the flat base rules) | no | on top |
| Cup with handle | 2026-01-02 | Breakout on 2026-03-06 over the pivot ₹193.74 on volume +103.4% vs normal; last close ₹241.90, +24.9% from the pivot | no | vs market, rounded, base length |
| Base on top of base | 2026-02-11 | Breakout on 2026-03-06 over the pivot ₹193.74 on volume +103.4% vs normal; last close ₹241.90, +24.9% from the pivot (the same base also meets the flat base rules) | no | second length, market new lows, consolidation |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
