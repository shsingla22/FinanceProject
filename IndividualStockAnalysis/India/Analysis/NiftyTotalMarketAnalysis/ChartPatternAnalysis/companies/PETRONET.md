# PETRONET — Petronet LNG Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-12-04 over the pivot ₹336.30 on volume +63.9% vs normal; last close ₹339.60, +1.0% from the pivot (the same base also meets the flat base rules).** Does not qualify — fails prior uptrend, second length, market new lows, consolidation.

**§11:** +1.0% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/PETRONET.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +25.3%, Nifty 500 +2.0%, Nifty Midcap 150 +2.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2004-03-26 (22.7 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.10x the average day of the 10 weeks before them — about the same — week by week 0.67x → 1.37x → 1.30x (mixed), while the price went +3.2%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (3,047,647 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 2,038,024 | 0.67x | -2.1% |
| 2026-12-04 | 5 | 4,173,813 | 1.37x | +7.0% |
| 2026-12-08 (in progress) | 2 | 3,972,704 | 1.30x | -1.6% |
| **The 3 weeks** | 11 | 3,360,597 | **1.10x** | **+3.2%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹339.60 | ₹345.00 | ₹235.35 | 1.6% | ₹313.50 | ₹292.19 | 3,358,312 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-02 | ₹300.95 |
| top +12% | 2026-11-12 | ₹336.30 |
| 2nd base low | 2026-11-27 | ₹321.30 |
| Pivot | 2026-11-12 | ₹336.30 |
| Breakout | 2026-12-04 | ₹345.00 |
| Last close | 2026-12-08 | ₹339.60 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-08-31): the left peak is 7.9% under the year's high ₹326.40 (2026-02-27); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-08-31): up 27.7% from ₹235.35 (2026-03-23) to ₹300.60 (2026-08-31) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 4 (range ≤ 2.9%; the stock's usual weekly range 4.8%); ranges 7.1%, 2.6%, 2.9%, 5.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 49.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08, 2026-11-13); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-11-02 over ₹300.60 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +11.9% over that pivot, to ₹336.30 on 2026-11-12 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹321.30 is 6.9% above the first base's pivot ₹300.60 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 15 sessions (3.0 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-12-04 the stock closed at a 52-week high; the Nifty 500 stood 1.3% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +63.9% against the 50-day average on 2026-12-04 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹345.00, +2.6% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 4.5% down from the top, 0.5 months from the start (2026-11-12) to the low (2026-11-27) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.0 weeks, 2026-11-12 to 2026-12-03 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-13), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 99 then 102 (first third = 100); +1.6% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 0.6% under its 52-week high (2026-02-27), back from a 16.2% fall — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-03: the stock +23.6%, the Nifty 500 +7.1% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +3.9% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-08-31 | Breakout on 2026-11-02 over the pivot ₹300.60 on volume +85.0% vs normal; last close ₹339.60, +13.0% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, three bottoms |
| Base on top of base | 2026-06-17 | Breakout on 2026-08-24 over the pivot ₹294.10 on volume -28.5% vs normal; last close ₹339.60, +15.5% from the pivot (the same base also meets the ascending base and flat base rules) | no | clear uptrend, prior uptrend, market new lows, breakout volume, rs outperform |
| Flat base | 2026-05-05 | Breakout on 2026-06-17 over the pivot ₹291.80 on volume -0.5% vs normal; last close ₹339.60, +16.4% from the pivot | no | clear uptrend, prior uptrend, breakout volume, rs recovery |
| Base on top of base | 2026-02-10 | Breakout on 2026-02-25 over the pivot ₹310.70 on volume +60.3% vs normal; last close ₹339.60, +9.3% from the pivot | no | clear uptrend, prior uptrend, second length, market new lows, consolidation, rs recovery |
| Base on top of base | 2026-01-06 | Breakout on 2026-02-10 over the pivot ₹302.35 on volume -5.4% vs normal; last close ₹339.60, +12.3% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, breakout volume, rs recovery |
| Base on top of base | 2025-12-04 | Breakout on 2025-12-31 over the pivot ₹284.05 on volume -20.6% vs normal; last close ₹339.60, +19.6% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, second length, market new lows, breakout volume, consolidation, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
