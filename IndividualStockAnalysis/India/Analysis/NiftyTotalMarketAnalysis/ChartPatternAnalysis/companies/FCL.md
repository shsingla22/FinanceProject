# FCL — FINEOTEX CHEMICAL LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-09-07 over the pivot ₹52.21 on volume +219.0% vs normal; last close ₹45.28, -13.3% from the pivot — since fallen below the base's last low.** Does not qualify — fails second length, market new lows, consolidation.

**§11:** -13.3% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/FCL.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 701). Its size segment is the Nifty Microcap 250. Over the last year: the stock +80.3%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2015-01-15 (11.9 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.25x the average day of the 10 weeks before them — heavier — week by week 2.18x → 0.66x → 0.41x (falling), while the price went +6.0%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (18,840,261 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 41,004,826 | 2.18x | +10.3% |
| 2026-12-11 | 5 | 12,492,672 | 0.66x | -3.3% |
| 2026-12-15 (in progress) | 2 | 7,670,896 | 0.41x | -0.6% |
| **The 3 weeks** | 12 | 23,569,107 | **1.25x** | **+6.0%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹45.28 | ₹62.40 | ₹19.10 | 27.4% | ₹48.59 | ₹46.89 | 18,877,871 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-08-19 | ₹44.98 |
| top +14% | 2026-08-24 | ₹51.38 |
| 2nd base low | 2026-08-25 | ₹47.20 |
| Pivot | 2026-08-31 | ₹52.21 |
| Breakout | 2026-09-07 | ₹56.66 |
| Last close | 2026-12-15 | ₹45.28 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-06-23): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-06-23): up 147.0% from ₹19.10 (2026-03-30) to ₹47.18 (2026-06-23) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 2 (range ≤ 5.5%; the stock's usual weekly range 9.1%); ranges 8.4%, 8.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-04) traded 86.9% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-08-19 over ₹44.95 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +14.3% over that pivot, to ₹51.38 on 2026-08-24 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹47.20 is 5.0% above the first base's pivot ₹44.95 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 10 sessions (2.0 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-09-07 the stock closed at a 52-week high; the Nifty 500 stood 3.9% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +219.0% against the 50-day average on 2026-09-07 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹56.66, +8.5% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 8.1% down from the top, 0.0 months from the start (2026-08-24) to the low (2026-08-25) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 2.0 weeks, 2026-08-24 to 2026-09-04 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-08-28), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the base is too short to read a trend in the RS line | — n/a |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 0.0% under its 52-week high (2026-09-04) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-09-04: the stock +124.6%, the Nifty 500 +1.8% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +28.2% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| High tight flag | 2026-06-23 | Breakout on 2026-08-21 over the pivot ₹47.18 on volume +177.5% vs normal; last close ₹45.28, -4.0% from the pivot | no | flag depth |
| Cup with handle | 2026-06-23 | Breakout on 2026-08-19 over the pivot ₹44.95 on volume +92.2% vs normal; last close ₹45.28, +0.7% from the pivot | no | vs market, base length, shakeout, no wedge |
| Flat base | 2026-07-24 | Breakout on 2026-08-19 over the pivot ₹44.95 on volume +92.2% vs normal; last close ₹45.28, +0.7% from the pivot | no | flat length, flat depth, sideways, consolidation |
| Double bottom | 2025-12-26 | Breakout on 2026-05-07 over the pivot ₹25.92 on volume +412.8% vs normal; last close ₹45.28, +74.7% from the pivot | no | clear uptrend, prior uptrend, vs market |
| Cup with handle | 2026-02-18 | Breakout on 2026-05-06 over the pivot ₹24.30 on volume +1115.9% vs normal; last close ₹45.28, +86.3% from the pivot | no | clear uptrend, prior uptrend, rounded, base length, shakeout, rs outperform |
| Flat base | 2026-04-13 | Breakout on 2026-05-06 over the pivot ₹24.30 on volume +1115.9% vs normal; last close ₹45.28, +86.3% from the pivot | no | clear uptrend, prior uptrend, flat length, consolidation, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
