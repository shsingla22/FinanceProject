# ZYDUSLIFE — Zydus Lifesciences Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-10-30 over the pivot ₹1,232.10 on volume +169.3% vs normal; last close ₹1,205.00, -2.2% from the pivot (the same base also meets the flat base rules).** Qualifies — every core rule passes.

**§11:** -2.2% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/ZYDUSLIFE.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +27.8%, Nifty 500 +2.0%, Nifty 100 +0.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2000-04-18 (26.6 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.85x the average day of the 10 weeks before them — about the same — week by week 1.09x → 0.63x → 0.89x (mixed), while the price went +0.4%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,634,889 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 1,789,382 | 1.09x | -3.6% |
| 2026-12-04 | 5 | 1,028,350 | 0.63x | +2.7% |
| 2026-12-08 (in progress) | 2 | 1,461,550 | 0.89x | +1.4% |
| **The 3 weeks** | 11 | 1,383,852 | **0.85x** | **+0.4%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,205.00 | ₹1,266.60 | ₹835.50 | 4.9% | ₹1,175.47 | ₹1,140.57 | 1,627,273 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-09-28 | ₹1,215.00 |
| top +2% | 2026-09-28 | ₹1,228.60 |
| 2nd base low | 2026-10-26 | ₹1,093.50 |
| Pivot | 2026-09-29 | ₹1,232.10 |
| Breakout | 2026-10-30 | ₹1,245.50 |
| Last close | 2026-12-08 | ₹1,205.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-08-11): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-08-11): up 44.2% from ₹835.50 (2026-04-02) to ₹1,205.00 (2026-08-11) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 5 (range ≤ 2.8%; the stock's usual weekly range 4.7%); ranges 9.5%, 5.5%, 3.9%, 3.8%, 12.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 51.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-10-01) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-09-28 over ₹1,208.60 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +1.7% over that pivot, to ₹1,228.60 on 2026-09-28 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹1,093.50 is 9.5% under the first base's pivot ₹1,208.60 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 22 sessions (4.4 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 6 new three-month low(s) during the second base (the last on 2026-10-23) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-10-30 the stock closed at a 52-week high; the Nifty 500 stood 9.1% under its own | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +169.3% against the 50-day average on 2026-10-30 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,245.50, +1.1% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 11.0% down from the top, 0.9 months from the start (2026-09-28) to the low (2026-10-26) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.4 weeks, 2026-09-28 to 2026-10-29 — a square box (4–7 weeks, 11.0% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-01), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 100 then 104 (first third = 100); +3.0% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 0.0% under its 52-week high (2026-10-29) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-10-29: the stock +30.0%, the Nifty 500 -3.6% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +6.3% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-09-29 | Handle forming for 24 sessions; pivot ₹1,266.60 is 5.1% above the last close ₹1,205.00 | no | depth, vs market, base length, upper half, above 10wk, rs recovery |
| Base on top of base | 2026-10-30 | Second base forming for 27 sessions; pivot ₹1,266.60 is 5.1% above the last close ₹1,205.00 (the same base also meets the flat base rules) | no | market new lows, rs recovery |
| Base on top of base | 2026-08-11 | Breakout on 2026-09-28 over the pivot ₹1,208.60 on volume +183.5% vs normal; last close ₹1,205.00, -0.3% from the pivot (the same base also meets the flat base rules) | yes | — |
| Ascending base | 2026-02-26 | Breakout on 2026-09-28 over the pivot ₹1,205.00 on volume +183.5% vs normal; last close ₹1,205.00, +0.0% from the pivot | no | clear uptrend, prior uptrend, three pullbacks, higher lows, market pullbacks |
| Flat base | 2026-07-08 | Breakout on 2026-08-11 over the pivot ₹1,181.50 on volume +579.2% vs normal; last close ₹1,205.00, +2.0% from the pivot | no | flat length, rs in base |
| Base on top of base | 2026-02-26 | Breakout on 2026-05-14 over the pivot ₹963.95 on volume +550.8% vs normal; last close ₹1,205.00, +25.0% from the pivot (the same base also meets the base on top of base rules) | no | prior uptrend, on top, rs recovery |
| Double bottom | 2026-02-26 | Breakout on 2026-04-10 over the pivot ₹914.00 on volume -13.5% vs normal; last close ₹1,205.00, +31.8% from the pivot | no | clear uptrend, prior uptrend, depth, base length, second bottom, breakout volume, rs recovery, rs outperform |
| Double bottom | 2025-10-28 | Breakout on 2026-02-26 over the pivot ₹933.35 on volume +134.3% vs normal; last close ₹1,205.00, +29.1% from the pivot | no | prior uptrend, vs market, second bottom, shakeout, upper half, above 10wk, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
