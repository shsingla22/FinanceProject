# MANAPPURAM — Manappuram Finance Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-07-21 over the pivot ₹347.90 on volume +237.8% vs normal; last close ₹255.25, -26.6% from the pivot — since fallen below the base's last low.** Does not qualify — fails second length, market new lows, consolidation.

**§11:** -26.6% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/MANAPPURAM.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -7.2%, Nifty 500 +2.9%, Nifty Smallcap 250 +10.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2014-12-01 (12.0 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.27x the average day of the 10 weeks before them — heavier — week by week 1.47x → 1.29x → 0.72x (falling), while the price went -8.3%: **selling — heavier volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (6,049,828 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 8,873,856 | 1.47x | -4.1% |
| 2026-12-11 | 5 | 7,779,742 | 1.29x | -0.6% |
| 2026-12-15 (in progress) | 2 | 4,355,962 | 0.72x | -3.8% |
| **The 3 weeks** | 12 | 7,664,993 | **1.27x** | **-8.3%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹255.25 | ₹381.55 | ₹245.15 | 33.1% | ₹287.62 | ₹317.99 | 6,536,123 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-07-06 | ₹346.10 |
| top +4% | 2026-07-06 | ₹347.90 |
| 2nd base low | 2026-07-17 | ₹318.75 |
| Pivot | 2026-07-06 | ₹347.90 |
| Breakout | 2026-07-21 | ₹351.75 |
| Last close | 2026-12-15 | ₹255.25 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-05-25): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-05-25): up 46.8% from ₹227.55 (2025-05-22) to ₹334.00 (2026-05-25) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 4.0%; the stock's usual weekly range 6.7%); ranges 7.2%, 6.1%, 9.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-17) traded 54.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-07-24); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-07-06 over ₹335.50 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +3.7% over that pivot, to ₹347.90 on 2026-07-06 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹318.75 is 5.0% under the first base's pivot ₹335.50 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 11 sessions (2.2 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-07-21 the stock closed at a 52-week high; the Nifty 500 stood 3.1% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +237.8% against the 50-day average on 2026-07-21 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹351.75, +1.1% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 8.4% down from the top, 0.4 months from the start (2026-07-06) to the low (2026-07-17) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 2.2 weeks, 2026-07-06 to 2026-07-20 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-07-10), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 95 then 99 (first third = 100); -1.2% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 1.2% under its 52-week high (2026-07-10) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-07-20: the stock +14.6%, the Nifty 500 -0.7% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +7.0% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-05-20 | Breakout on 2026-07-06 over the pivot ₹335.50 on volume +173.2% vs normal; last close ₹255.25, -23.9% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, market new lows |
| Flat base | 2026-03-19 | Breakout on 2026-04-21 over the pivot ₹274.75 on volume +5.1% vs normal; last close ₹255.25, -7.1% from the pivot | no | clear uptrend, flat length, breakout volume, consolidation, rs in base, rs outperform |
| Base on top of base | 2025-09-16 | Breakout on 2025-12-24 over the pivot ₹298.00 on volume +615.4% vs normal; last close ₹255.25, -14.3% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | market new lows |
| Base on top of base | 2025-11-26 | Breakout on 2025-12-19 over the pivot ₹292.00 on volume +1.0% vs normal; last close ₹255.25, -12.6% from the pivot — since fallen below the base's last low | no | second length, market new lows, breakout volume, consolidation |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
