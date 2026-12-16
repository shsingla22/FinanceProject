# JSWINFRA — JSW Infrastructure Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-09-22 over the pivot ₹356.95 on volume +378.5% vs normal; last close ₹318.30, -10.8% from the pivot (the same base also meets the flat base rules).** Qualifies — every core rule passes.

**§11:** -10.8% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/JSWINFRA.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +19.5%, Nifty 500 +2.9%, Nifty Midcap 150 +4.2%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2023-10-03 (3.2 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.04x the average day of the 10 weeks before them — about the same — week by week 0.61x → 1.33x → 1.41x (rising), while the price went -10.5%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (3,127,932 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 1,910,674 | 0.61x | -0.7% |
| 2026-12-11 | 5 | 4,153,884 | 1.33x | -6.0% |
| 2026-12-15 (in progress) | 2 | 4,414,023 | 1.41x | -4.1% |
| **The 3 weeks** | 12 | 3,262,570 | **1.04x** | **-10.5%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹318.30 | ₹375.50 | ₹233.42 | 15.2% | ₹335.24 | ₹330.15 | 2,711,134 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-07-13 | ₹351.20 |
| top +4% | 2026-07-13 | ₹355.80 |
| 2nd base low | 2026-07-30 | ₹310.10 |
| Pivot | 2026-09-18 | ₹356.95 |
| Breakout | 2026-09-22 | ₹367.60 |
| Last close | 2026-12-15 | ₹318.30 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2025-09-24): the left peak is 1.7% under the year's high ₹355.00 (2024-09-27); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2025-09-24): up 59.9% from ₹218.20 (2025-02-18) to ₹349.00 (2025-09-24) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.3%; the stock's usual weekly range 5.4%); ranges 3.8%, 4.0%, 4.9%, 4.7%, 11.2%, 8.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-08-07) traded 82.3% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-09-18, 2026-09-25); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a saucer with handle broke out on 2026-07-13 over ₹343.45 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +3.6% over that pivot, to ₹355.80 on 2026-07-13 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹310.10 is 9.7% under the first base's pivot ₹343.45 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 50 sessions (10.0 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 2 new three-month low(s) during the second base (the last on 2026-09-15) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-09-22 the stock closed at a 52-week high; the Nifty 500 stood 5.4% under its own | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +378.5% against the 50-day average on 2026-09-22 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹367.60, +3.0% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 12.8% down from the top, 0.6 months from the start (2026-07-13) to the low (2026-07-30) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 10.0 weeks, 2026-07-13 to 2026-09-21 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-07-24, 2026-09-18), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | a head-and-shoulders bottom: shoulders 2026-07-16 ₹331.60 and 2026-08-19 ₹326.40, head 2026-07-30 ₹310.10 | ❌ **fail** |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 102 then 108 (first third = 100); +4.3% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 0.0% under its 52-week high (2026-09-21) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-09-21: the stock +38.2%, the Nifty 500 +5.5% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +6.4% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-09-22 | Second base forming for 58 sessions; pivot ₹375.50 is 18.0% above the last close ₹318.30 (the same base also meets the flat base rules) | no | on top, rs in base, rs recovery |
| Base on top of base | 2026-11-26 | Second base forming for 14 sessions; pivot ₹368.00 is 15.6% above the last close ₹318.30 | no | on top, second length, market new lows, consolidation, rs in base, rs recovery |
| Cup with handle | 2026-09-22 | Breakout on 2026-11-23 over the pivot ₹352.15 on volume +41.2% vs normal; last close ₹318.30, -9.6% from the pivot — since fallen below the base's last low | no | vs market, rounded, base length, upper half, above 10wk, rs in base |
| Double bottom | 2026-07-13 | Breakout on 2026-09-22 over the pivot ₹355.00 on volume +378.5% vs normal; last close ₹318.30, -10.3% from the pivot | no | vs market, base length, second bottom |
| Ascending base | 2026-05-11 | Breakout on 2026-09-22 over the pivot ₹355.80 on volume +378.5% vs normal; last close ₹318.30, -10.5% from the pivot | no | clear uptrend, prior uptrend, three pullbacks, higher lows, market pullbacks |
| Double bottom | 2026-08-12 | Breakout on 2026-09-21 over the pivot ₹349.20 on volume +19.9% vs normal; last close ₹318.30, -8.8% from the pivot | no | depth, base length, breakout volume |
| Saucer with handle | 2025-09-24 | Breakout on 2026-07-13 over the pivot ₹343.45 on volume +292.8% vs normal; last close ₹318.30, -7.3% from the pivot | no | saucer shallow |
| Base on top of base | 2026-06-24 | Breakout on 2026-07-13 over the pivot ₹343.45 on volume +292.8% vs normal; last close ₹318.30, -7.3% from the pivot | no | clear uptrend, second length, market new lows, consolidation |
| Base on top of base | 2026-04-27 | Breakout on 2026-06-18 over the pivot ₹301.30 on volume +199.9% vs normal; last close ₹318.30, +5.6% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, market new lows, rs recovery |
| Double bottom | 2025-12-24 | Breakout on 2026-04-27 over the pivot ₹279.75 on volume -2.7% vs normal; last close ₹318.30, +13.8% from the pivot | no | clear uptrend, breakout volume, rs recovery, rs outperform |
| Double bottom | 2026-03-06 | Breakout on 2026-04-10 over the pivot ₹261.85 on volume +21.4% vs normal; last close ₹318.30, +21.6% from the pivot | no | clear uptrend, prior uptrend, base length, second bottom, breakout volume, consolidation, rs in base, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
