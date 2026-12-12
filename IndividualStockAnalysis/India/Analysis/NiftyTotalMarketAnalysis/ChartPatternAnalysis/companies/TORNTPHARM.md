# TORNTPHARM — Torrent Pharmaceuticals Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-05-11 over the pivot ₹4,482.90 on volume +52.4% vs normal; last close ₹4,988.00, +11.3% from the pivot (the same base also meets the flat base rules).** Qualifies — every core rule passes.

**§11:** +11.3% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/TORNTPHARM.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +31.8%, Nifty 500 +1.6%, Nifty 100 +0.4%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2002-11-25 (24.0 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.42x the average day of the 10 weeks before them — heavier — week by week 2.39x → 1.30x → 0.76x (falling), while the price went +6.4%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (352,816 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 844,366 | 2.39x | +7.3% |
| 2026-12-04 | 5 | 460,147 | 1.30x | -0.7% |
| 2026-12-11 | 5 | 266,641 | 0.76x | -0.2% |
| **The 3 weeks** | 14 | 500,815 | **1.42x** | **+6.4%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹4,988.00 | ₹5,250.00 | ₹3,695.00 | 5.0% | ₹4,750.86 | ₹4,766.09 | 376,272 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-02-16 | ₹4,261.50 |
| top +7% | 2026-02-24 | ₹4,423.00 |
| 2nd base low | 2026-04-02 | ₹3,871.10 |
| Pivot | 2026-03-13 | ₹4,482.90 |
| Breakout | 2026-05-11 | ₹4,517.10 |
| Last close | 2026-12-11 | ₹4,988.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-01-19): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-01-19): up 42.3% from ₹2,886.45 (2025-03-03) to ₹4,107.20 (2026-01-19) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 2.5%; the stock's usual weekly range 4.2%); ranges 11.6%, 5.2%, 3.2%, 3.6%, 3.9%, 5.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-04-02) traded 106.0% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-02-20, 2026-02-27); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-02-16 over ₹4,130.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +7.1% over that pivot, to ₹4,423.00 on 2026-02-24 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹3,871.10 is 6.3% under the first base's pivot ₹4,130.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 48 sessions (9.6 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 8 new three-month low(s) during the second base (the last on 2026-03-30) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-05-11 the stock closed at a 52-week high; the Nifty 500 stood 5.4% under its own | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +52.4% against the 50-day average on 2026-05-11 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹4,517.10, +0.8% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 12.5% down from the top, 1.2 months from the start (2026-02-24) to the low (2026-04-02) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 9.6 weeks, 2026-02-24 to 2026-05-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-04-02), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 97 then 95 (first third = 100); +1.3% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 7.7% under its 52-week high (2026-03-13) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-05-08: the stock +23.1%, the Nifty 500 -2.5% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -6.6% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-08-03 | Handle forming for 10 sessions; pivot ₹5,176.60 is 3.8% above the last close ₹4,988.00 | no | rounded, rs outperform |
| Flat base | 2026-08-03 | Flat base forming for 91 sessions; pivot ₹5,250.00 is 5.3% above the last close ₹4,988.00 | no | rs outperform |
| Base on top of base | 2026-11-30 | Second base forming for 10 sessions; pivot ₹5,176.60 is 3.8% above the last close ₹4,988.00 | no | second length, market new lows, consolidation, rs outperform |
| Double bottom | 2026-08-31 | Breakout on 2026-11-25 over the pivot ₹4,835.00 on volume +21.8% vs normal; last close ₹4,988.00, +3.2% from the pivot | no | depth, second bottom, breakout volume, rs in base |
| Base on top of base | 2026-07-15 | Breakout on 2026-07-31 over the pivot ₹5,085.80 on volume +169.4% vs normal; last close ₹4,988.00, -1.9% from the pivot | no | second length, market new lows, consolidation |
| Base on top of base | 2026-05-25 | Breakout on 2026-07-03 over the pivot ₹4,742.90 on volume -24.8% vs normal; last close ₹4,988.00, +5.2% from the pivot (the same base also meets the flat base rules) | no | market new lows, breakout volume |
| Ascending base | 2026-01-19 | Breakout on 2026-07-03 over the pivot ₹4,712.90 on volume -24.8% vs normal; last close ₹4,988.00, +5.8% from the pivot | no | market pullbacks, breakout volume |
| Cup with handle | 2026-03-13 | Breakout on 2026-05-25 over the pivot ₹4,555.10 on volume +183.8% vs normal; last close ₹4,988.00, +9.5% from the pivot | no | rounded, base length, shakeout, no wedge |
| Base on top of base | 2026-05-11 | Breakout on 2026-05-25 over the pivot ₹4,555.10 on volume +183.8% vs normal; last close ₹4,988.00, +9.5% from the pivot | no | second length, market new lows, consolidation |
| Base on top of base | 2026-01-07 | Breakout on 2026-02-16 over the pivot ₹4,130.00 on volume +580.2% vs normal; last close ₹4,988.00, +20.8% from the pivot (the same base also meets the flat base rules) | yes | — |
| Base on top of base | 2025-11-10 | Breakout on 2026-01-02 over the pivot ₹3,882.20 on volume -73.7% vs normal; last close ₹4,988.00, +28.5% from the pivot (the same base also meets the flat base rules) | no | market new lows, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
