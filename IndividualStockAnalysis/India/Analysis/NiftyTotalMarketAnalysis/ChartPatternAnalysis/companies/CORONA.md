# CORONA — CORONA Remedies Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-11-04 over the pivot ₹2,294.00 on volume +119.2% vs normal; last close ₹2,471.80, +7.8% from the pivot (the same base also meets the base on top of base and flat base rules).** Qualifies — every core rule passes.

**§11:** +7.8% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/CORONA.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +71.8%, Nifty 500 +2.4%, Nifty Microcap 250 +12.4%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2025-12-15 (1.0 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 7.43x the average day of the 10 weeks before them — heavier — week by week 1.12x → 5.43x → 25.04x (rising), while the price went +9.2%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (49,159 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 55,296 | 1.12x | +0.9% |
| 2026-12-04 | 5 | 267,159 | 5.43x | +3.5% |
| 2026-12-08 (in progress) | 2 | 1,230,824 | 25.04x | +4.5% |
| **The 3 weeks** | 11 | 365,330 | **7.43x** | **+9.2%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,471.80 | ₹2,719.30 | ₹1,336.60 | 9.1% | ₹2,247.58 | ₹2,083.67 | 121,210 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-06-19 | ₹1,868.60 |
| top +11% | 2026-07-03 | ₹2,075.90 |
| 2nd base low | 2026-10-13 | ₹1,941.50 |
| Pivot | 2026-11-03 | ₹2,294.00 |
| Breakout | 2026-11-04 | ₹2,405.80 |
| Last close | 2026-12-08 | ₹2,471.80 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-05-12): the left peak is the year's high | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-05-12): up 45.8% from ₹1,336.60 (2025-12-23) to ₹1,949.40 (2026-05-12) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 4.9%; the stock's usual weekly range 8.2%); ranges 6.6%, 5.4%, 6.3%, 4.0%, 10.5%, 18.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-10) traded 21.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-06-19, 2026-09-11); 1 such down week(s) (2026-08-07) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-06-19 over ₹1,864.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +11.4% over that pivot, to ₹2,075.90 on 2026-07-03 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹1,941.50 is 4.2% above the first base's pivot ₹1,864.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 85 sessions (17.0 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 8 new three-month low(s) during the second base (the last on 2026-10-23) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-11-04 the stock closed at a 52-week high; the Nifty 500 stood 5.5% under its own | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +119.2% against the 50-day average on 2026-11-04 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹2,405.80, +4.9% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 6.5% down from the top, 3.4 months from the start (2026-07-03) to the low (2026-10-13) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 17.0 weeks, 2026-07-03 to 2026-11-03 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-07-03, 2026-10-09), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 105 then 107 (first third = 100); +15.3% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 0.0% under its 52-week high (2026-11-03) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-11-03: the stock +31.3%, the Nifty 500 -1.4% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +7.7% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-11-04 | Second base forming for 24 sessions; pivot ₹2,719.30 is 10.0% above the last close ₹2,471.80 | no | market new lows |
| Double bottom | 2026-11-09 | Breakout on 2026-12-07 over the pivot ₹2,439.00 on volume +3065.5% vs normal; last close ₹2,471.80, +1.3% from the pivot | no | vs market, base length, second bottom, consolidation |
| Double bottom | 2026-08-04 | Breakout on 2026-09-09 over the pivot ₹2,192.80 on volume +707.9% vs normal; last close ₹2,471.80, +12.7% from the pivot | no | depth, vs market, base length |
| Double bottom | 2026-05-12 | Breakout on 2026-06-19 over the pivot ₹1,864.00 on volume -17.1% vs normal; last close ₹2,471.80, +32.6% from the pivot | no | vs market, base length, breakout volume, consolidation |
| Double bottom | 2026-03-10 | Breakout on 2026-04-20 over the pivot ₹1,666.90 on volume +113.5% vs normal; last close ₹2,471.80, +48.3% from the pivot | no | base length, rs in base |
| Flat base | 2026-01-19 | Breakout on 2026-02-09 over the pivot ₹1,560.00; last close ₹2,471.80, +58.4% from the pivot | no | flat length, consolidation |
| Ascending base | 2025-12-15 | Breakout on 2026-02-09 over the pivot ₹1,541.00; last close ₹2,471.80, +60.4% from the pivot | no | three pullbacks, higher lows, market pullbacks |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
