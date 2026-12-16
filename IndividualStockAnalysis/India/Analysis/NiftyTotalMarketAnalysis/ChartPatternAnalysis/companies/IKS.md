# IKS — Inventurus Knowledge Solutions Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-09-23 over the pivot ₹1,933.00 on volume +499.8% vs normal; last close ₹1,560.70, -19.3% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules).** Qualifies — every core rule passes.

**§11:** -19.3% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/IKS.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -0.9%, Nifty 500 +2.9%, Nifty Smallcap 250 +10.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2024-12-19 (2.0 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.00x the average day of the 10 weeks before them — about the same — week by week 1.13x → 1.00x → 0.69x (falling), while the price went -1.6%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (180,653 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 204,539 | 1.13x | +0.3% |
| 2026-12-11 | 5 | 180,266 | 1.00x | -1.3% |
| 2026-12-15 (in progress) | 2 | 125,244 | 0.69x | -0.6% |
| **The 3 weeks** | 12 | 181,209 | **1.00x** | **-1.6%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,560.70 | ₹1,970.00 | ₹1,262.00 | 20.8% | ₹1,632.39 | ₹1,724.22 | 151,568 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-07-01 | ₹1,800.20 |
| top +10% | 2026-07-10 | ₹1,933.00 |
| 2nd base low | 2026-08-07 | ₹1,686.40 |
| Pivot | 2026-07-10 | ₹1,933.00 |
| Breakout | 2026-09-23 | ₹1,937.80 |
| Last close | 2026-12-15 | ₹1,560.70 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-02-11): the left peak is 8.1% under the year's high ₹1,929.00 (2025-02-25); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-02-11): up 43.3% from ₹1,236.80 (2025-04-07) to ₹1,772.50 (2026-02-11) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.6%; the stock's usual weekly range 6.1%); ranges 6.0%, 5.5%, 5.0%, 6.7%, 4.9%, 11.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-11) traded 58.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-07-03, 2026-09-25); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-07-01 over ₹1,764.90 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +9.5% over that pivot, to ₹1,933.00 on 2026-07-10 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹1,686.40 is 4.4% under the first base's pivot ₹1,764.90 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 52 sessions (10.4 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 2 new three-month low(s) during the second base (the last on 2026-09-15) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-09-23 the stock closed at a 52-week high; the Nifty 500 stood 4.8% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +499.8% against the 50-day average on 2026-09-23 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,937.80, +0.2% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 12.8% down from the top, 0.9 months from the start (2026-07-10) to the low (2026-08-07) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 10.4 weeks, 2026-07-10 to 2026-09-22 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-07-24, 2026-08-14), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 95 then 98 (first third = 100); -0.7% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 0.7% under its 52-week high (2026-07-10) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-09-22: the stock +38.5%, the Nifty 500 +4.0% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +5.2% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-09-23 | Right side of the W forming for 57 sessions; pivot ₹1,799.10 is 15.3% above the last close ₹1,560.70 | no | vs market, base length, rs in base, rs recovery, rs outperform |
| Double bottom | 2026-07-10 | Breakout on 2026-09-23 over the pivot ₹1,907.40 on volume +499.8% vs normal; last close ₹1,560.70, -18.2% from the pivot | no | vs market, base length |
| Cup with handle | 2026-02-11 | Breakout on 2026-07-01 over the pivot ₹1,764.90 on volume +389.2% vs normal; last close ₹1,560.70, -11.6% from the pivot (another base of the same kind, from 2026-05-11, broke out the same day) | no | handle length, no wedge, handle drop |
| Flat base | 2026-05-11 | Breakout on 2026-07-01 over the pivot ₹1,764.90 on volume +389.2% vs normal; last close ₹1,560.70, -11.6% from the pivot | no | clear uptrend |
| Cup with handle | 2025-06-17 | Breakout on 2025-12-22 over the pivot ₹1,727.10 on volume +61.2% vs normal; last close ₹1,560.70, -9.6% from the pivot | no | clear uptrend, vs market, upper half, above 10wk, rs recovery |
| Base on top of base | 2025-10-31 | Breakout on 2025-12-22 over the pivot ₹1,727.10 on volume +61.2% vs normal; last close ₹1,560.70, -9.6% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, market new lows, three bottoms, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
