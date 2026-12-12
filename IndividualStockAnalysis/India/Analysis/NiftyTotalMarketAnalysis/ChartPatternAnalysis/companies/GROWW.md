# GROWW — Billionbrains Garage Ventures Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-12-04 over the pivot ₹233.40 on volume +70.9% vs normal; last close ₹236.69, +1.4% from the pivot.** Does not qualify — fails market new lows.

**§11:** +1.4% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/GROWW.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +50.0%, Nifty 500 +2.0%, Nifty 100 +0.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2025-11-12 (1.1 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.09x the average day of the 10 weeks before them — about the same — week by week 1.22x → 1.22x → 0.54x (falling), while the price went +5.4%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (40,326,131 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 49,162,762 | 1.22x | -1.0% |
| 2026-12-04 | 5 | 49,005,327 | 1.22x | +8.4% |
| 2026-12-08 (in progress) | 2 | 21,646,970 | 0.54x | -1.8% |
| **The 3 weeks** | 11 | 44,088,329 | **1.09x** | **+5.4%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹236.69 | ₹242.88 | ₹142.11 | 2.5% | ₹213.39 | ₹201.51 | 40,508,584 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-03 | ₹205.98 |
| top +11% | 2026-11-05 | ₹225.75 |
| 2nd base low | 2026-11-06 | ₹208.55 |
| Pivot | 2026-11-17 | ₹233.40 |
| Breakout | 2026-12-04 | ₹241.09 |
| Last close | 2026-12-08 | ₹236.69 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-07-16): the left peak is 2.7% under the year's high ₹227.20 (2026-04-29) | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-07-16): up 97.3% from ₹112.00 (2025-11-12) to ₹220.98 (2026-07-16) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 5.4%; the stock's usual weekly range 8.9%); ranges 16.9%, 5.4%, 6.8%, 4.7%, 10.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-08) traded 175.3% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-11-03 over ₹204.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +10.7% over that pivot, to ₹225.75 on 2026-11-05 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹208.55 is 2.2% above the first base's pivot ₹204.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 20 sessions (4.0 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-12-04 the stock closed at a 52-week high; the Nifty 500 stood 1.3% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +70.9% against the 50-day average on 2026-12-04 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹241.09, +3.3% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 7.6% down from the top, 0.0 months from the start (2026-11-05) to the low (2026-11-06) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.0 weeks, 2026-11-05 to 2026-12-03 — a square box (4–7 weeks, 7.6% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-08), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 99 then 102 (first third = 100); +2.9% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 1.2% under its 52-week high (2026-04-24), back from a 16.8% fall — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-03: the stock +21.5%, the Nifty 500 +7.1% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +12.7% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-04-29 | Breakout on 2026-11-05 over the pivot ₹220.98 on volume +119.1% vs normal; last close ₹236.69, +7.1% from the pivot | no | vs market, second bottom, rs recovery, rs outperform |
| Flat base | 2026-07-16 | Breakout on 2026-11-05 over the pivot ₹220.98 on volume +119.1% vs normal; last close ₹236.69, +7.1% from the pivot | no | flat depth, three bottoms, rs recovery, rs outperform |
| Double bottom | 2026-08-25 | Breakout on 2026-11-03 over the pivot ₹204.00 on volume +43.2% vs normal; last close ₹236.69, +16.0% from the pivot (another base of the same kind, from 2026-07-16, broke out the same day) | no | base length, upper half, above 10wk, handle drop, rs recovery, rs outperform |
| Flat base | 2026-06-16 | Breakout on 2026-07-15 over the pivot ₹210.28 on volume +242.0% vs normal; last close ₹236.69, +12.6% from the pivot | no | flat length |
| Cup with handle | 2025-11-18 | Breakout on 2026-04-09 over the pivot ₹184.50 on volume +106.3% vs normal; last close ₹236.69, +28.3% from the pivot | no | vs market, handle length, upper half, above 10wk, handle drop |
| Double bottom | 2025-11-18 | Breakout on 2026-04-09 over the pivot ₹184.50 on volume +106.3% vs normal; last close ₹236.69, +28.3% from the pivot | no | vs market, second bottom |
| Flat base | 2025-12-24 | Breakout on 2026-04-09 over the pivot ₹184.50 on volume +106.3% vs normal; last close ₹236.69, +28.3% from the pivot | no | flat depth, three bottoms |
| Double bottom | 2026-01-30 | Breakout on 2026-04-06 over the pivot ₹166.56 on volume -36.2% vs normal; last close ₹236.69, +42.1% from the pivot | no | vs market, base length, second bottom, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
