# RRKABEL — R R Kabel Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-08-19 over the pivot ₹2,870.00 on volume -3.7% vs normal; last close ₹1,793.50, -37.5% from the pivot — since fallen below the base's last low.** Does not qualify — fails second length, market new lows, breakout volume, consolidation.

**§11:** -37.5% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/RRKABEL.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +28.0%, Nifty 500 +2.0%, Nifty Smallcap 250 +8.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2023-09-20 (3.2 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.03x the average day of the 10 weeks before them — about the same — week by week 0.77x → 0.93x → 1.81x (rising), while the price went -0.9%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (546,191 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 418,231 | 0.77x | +1.0% |
| 2026-12-04 | 5 | 507,502 | 0.93x | -9.2% |
| 2026-12-08 (in progress) | 2 | 988,954 | 1.81x | +8.1% |
| **The 3 weeks** | 11 | 562,577 | **1.03x** | **-0.9%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,793.50 | ₹2,983.80 | ₹1,281.30 | 39.9% | ₹2,047.88 | ₹2,312.93 | 586,617 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-08-05 | ₹2,793.00 |
| top +1% | 2026-08-05 | ₹2,815.00 |
| 2nd base low | 2026-08-17 | ₹2,708.30 |
| Pivot | 2026-08-18 | ₹2,870.00 |
| Breakout | 2026-08-19 | ₹2,898.80 |
| Last close | 2026-12-08 | ₹1,793.50 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-06-29): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-06-29): up 118.8% from ₹1,165.00 (2025-08-29) to ₹2,549.00 (2026-06-29) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 3 (range ≤ 4.7%; the stock's usual weekly range 7.9%); ranges 7.8%, 4.3%, 7.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-08-14) traded 57.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-08-05 over ₹2,775.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +1.4% over that pivot, to ₹2,815.00 on 2026-08-05 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹2,708.30 is 2.4% under the first base's pivot ₹2,775.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 10 sessions (2.0 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-08-19 the stock closed at a 52-week high; the Nifty 500 stood 3.0% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | -3.7% against the 50-day average on 2026-08-19 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹2,898.80, +1.0% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 3.8% down from the top, 0.4 months from the start (2026-08-05) to the low (2026-08-17) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 2.0 weeks, 2026-08-05 to 2026-08-18 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-08-07), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 101 then 102 (first third = 100); +2.0% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 0.0% under its 52-week high (2026-08-18) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-08-18: the stock +93.9%, the Nifty 500 -1.3% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +24.5% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-06-29 | Breakout on 2026-08-05 over the pivot ₹2,775.00 on volume +59.2% vs normal; last close ₹1,793.50, -35.4% from the pivot — since fallen below the base's last low | no | flat depth, sideways |
| Base on top of base | 2026-05-14 | Breakout on 2026-05-29 over the pivot ₹2,049.00 on volume +199.4% vs normal; last close ₹1,793.50, -12.5% from the pivot — since fallen below the base's last low | no | short advance, second length, market new lows, consolidation, rs in base |
| Base on top of base | 2025-12-22 | Breakout on 2026-04-28 over the pivot ₹1,578.20 on volume +646.4% vs normal; last close ₹1,793.50, +13.6% from the pivot (the same base also meets the base on top of base and flat base rules) | no | on top |
| Double bottom | 2026-02-27 | Breakout on 2026-04-16 over the pivot ₹1,446.90 on volume +90.1% vs normal; last close ₹1,793.50, +24.0% from the pivot | no | base length, consolidation, rs in base |
| Cup with handle | 2025-12-22 | Breakout on 2026-02-24 over the pivot ₹1,499.00 on volume +313.5% vs normal; last close ₹1,793.50, +19.6% from the pivot | no | vs market, rounded, base length, upper half, above 10wk |
| Base on top of base | 2025-10-29 | Breakout on 2025-12-22 over the pivot ₹1,523.80 on volume +100.5% vs normal; last close ₹1,793.50, +17.7% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, market new lows, three bottoms |
| Double bottom | 2025-11-03 | Breakout on 2025-12-15 over the pivot ₹1,441.60 on volume -28.7% vs normal; last close ₹1,793.50, +24.4% from the pivot | no | vs market, base length, second bottom, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
