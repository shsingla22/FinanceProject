# INDHOTEL — Indian Hotels Co. Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-11-20 over the pivot ₹909.65 on volume -6.3% vs normal; last close ₹904.50, -0.6% from the pivot.** Does not qualify — fails clear uptrend, second length, market new lows, breakout volume, consolidation, rs in base.

**§11:** -0.6% from the pivot, its RS line at a 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/INDHOTEL.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +21.8%, Nifty 500 +2.0%, Nifty Midcap 150 +2.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1996-07-03 (30.4 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.66x the average day of the 10 weeks before them — lighter — week by week 0.67x → 0.76x → 0.42x (mixed), while the price went -0.8%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (5,251,883 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 3,510,888 | 0.67x | -3.0% |
| 2026-12-04 | 5 | 3,996,604 | 0.76x | +2.4% |
| 2026-12-08 (in progress) | 2 | 2,194,956 | 0.42x | -0.1% |
| **The 3 weeks** | 11 | 3,492,407 | **0.66x** | **-0.8%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹904.50 | ₹925.75 | ₹565.00 | 2.3% | ₹846.76 | ₹757.76 | 5,388,143 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-10-16 | ₹772.10 |
| top +18% | 2026-11-06 | ₹892.70 |
| 2nd base low | 2026-11-11 | ₹865.40 |
| Pivot | 2026-11-17 | ₹909.65 |
| Breakout | 2026-11-20 | ₹912.00 |
| Last close | 2026-12-08 | ₹904.50 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-07-10): the left peak is 7.1% under the year's high ₹811.95 (2025-08-21); the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-07-10): up 33.5% from ₹565.00 (2026-04-02) to ₹754.00 (2026-07-10) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 2.9%; the stock's usual weekly range 4.8%); ranges 9.3%, 4.2%, 4.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-13) traded 100.8% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 4 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-16, 2026-10-23, 2026-10-30, 2026-11-08); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-10-16 over ₹757.40 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +17.9% over that pivot, to ₹892.70 on 2026-11-06 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹865.40 is 14.3% above the first base's pivot ₹757.40 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 10 sessions (2.0 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-11-20 the stock closed at a 52-week high; the Nifty 500 stood 0.0% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | -6.3% against the 50-day average on 2026-11-20 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹912.00, +0.3% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 3.1% down from the top, 0.2 months from the start (2026-11-06) to the low (2026-11-11) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 2.0 weeks, 2026-11-06 to 2026-11-19 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-08), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 99 then 98 (first third = 100); -1.6% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 1.6% under its 52-week high (2026-11-08) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-11-19: the stock +34.9%, the Nifty 500 +5.8% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +13.8% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-07-10 | Breakout on 2026-10-16 over the pivot ₹757.40 on volume +277.1% vs normal; last close ₹904.50, +19.4% from the pivot | no | clear uptrend, three bottoms |
| Base on top of base | 2026-06-22 | Breakout on 2026-07-07 over the pivot ₹745.50 on volume +57.4% vs normal; last close ₹904.50, +21.3% from the pivot | no | clear uptrend, prior uptrend, second length, market new lows, consolidation, rs recovery |
| Flat base | 2026-05-08 | Breakout on 2026-06-15 over the pivot ₹681.95 on volume +1.8% vs normal; last close ₹904.50, +32.6% from the pivot | no | clear uptrend, prior uptrend, breakout volume, rs recovery, rs outperform |
| Base on top of base | 2026-04-15 | Breakout on 2026-05-07 over the pivot ₹669.00 on volume -25.3% vs normal; last close ₹904.50, +35.2% from the pivot | no | clear uptrend, prior uptrend, second length, market new lows, breakout volume, consolidation, rs recovery, rs outperform |
| Double bottom | 2026-02-12 | Breakout on 2026-04-15 over the pivot ₹641.90 on volume +12.7% vs normal; last close ₹904.50, +40.9% from the pivot | no | clear uptrend, prior uptrend, base length, second bottom, breakout volume, rs in base, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
