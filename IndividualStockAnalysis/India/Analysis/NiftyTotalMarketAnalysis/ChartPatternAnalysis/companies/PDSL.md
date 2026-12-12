# PDSL — PDS LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-11-30 over the pivot ₹429.00 on volume +2200.6% vs normal; last close ₹472.05, +10.0% from the pivot.** Does not qualify — fails clear uptrend, second length, market new lows, consolidation.

**§11:** +10.0% from the pivot, its RS line at a 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/PDSL.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 828). It ranks 828 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +34.6%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2014-10-21 (12.1 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"). It made its 52-week low ₹246.05 on 2026-03-23, with the Nifty 500 in a correction, and is +91.8% off it, above a rising 10-week average: a newcomer bouncing back (§12).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 3.54x the average day of the 10 weeks before them — heavier — week by week 0.94x → 5.77x → 3.17x (mixed), while the price went +15.6%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (477,898 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 449,937 | 0.94x | +2.9% |
| 2026-12-04 | 5 | 2,758,892 | 5.77x | +10.8% |
| 2026-12-08 (in progress) | 2 | 1,513,414 | 3.17x | +1.4% |
| **The 3 weeks** | 11 | 1,692,822 | **3.54x** | **+15.6%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹472.05 | ₹511.00 | ₹246.05 | 7.6% | ₹394.06 | ₹363.04 | 806,533 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-05 | ₹402.10 |
| top +9% | 2026-11-05 | ₹422.40 |
| 2nd base low | 2026-11-06 | ₹387.80 |
| Pivot | 2026-11-25 | ₹429.00 |
| Breakout | 2026-11-30 | ₹478.00 |
| Last close | 2026-12-08 | ₹472.05 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-07-14): the left peak is 3.5% under the year's high ₹433.90 (2025-07-08); the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-07-14): up 70.1% from ₹246.05 (2026-03-23) to ₹418.50 (2026-07-14) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 4 (range ≤ 5.0%; the stock's usual weekly range 8.4%); ranges 23.5%, 4.8%, 5.3%, 5.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-08) traded 318.4% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-11-05 over ₹389.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +8.6% over that pivot, to ₹422.40 on 2026-11-05 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹387.80 is 0.3% under the first base's pivot ₹389.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 16 sessions (3.2 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-11-30 the stock closed at a 52-week high; the Nifty 500 stood 0.0% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +2200.6% against the 50-day average on 2026-11-30 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹478.00, +11.4% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 8.2% down from the top, 0.0 months from the start (2026-11-05) to the low (2026-11-06) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.2 weeks, 2026-11-05 to 2026-11-27 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-08), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 97 then 100 (first third = 100); +0.0% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 0.0% under its 52-week high (2026-11-27) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-11-27: the stock +40.2%, the Nifty 500 +4.3% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +14.0% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-08-10 | Breakout on 2026-11-05 over the pivot ₹367.90 on volume +11568.8% vs normal; last close ₹472.05, +28.3% from the pivot (another base of the same kind, from 2026-07-14, broke out the same day) | no | clear uptrend |
| Flat base | 2026-09-22 | Breakout on 2026-11-05 over the pivot ₹367.90 on volume +11568.8% vs normal; last close ₹472.05, +28.3% from the pivot | no | clear uptrend, rs in base |
| Cup with handle | 2026-02-03 | Breakout on 2026-07-14 over the pivot ₹381.15 on volume +4627.0% vs normal; last close ₹472.05, +23.8% from the pivot | no | clear uptrend, vs market |
| Base on top of base | 2026-06-23 | Breakout on 2026-07-14 over the pivot ₹381.15 on volume +4627.0% vs normal; last close ₹472.05, +23.8% from the pivot | no | clear uptrend, second length, market new lows, consolidation |
| Flat base | 2026-04-07 | Breakout on 2026-06-16 over the pivot ₹329.00 on volume +292.3% vs normal; last close ₹472.05, +43.5% from the pivot | no | clear uptrend, flat depth, three bottoms, rs recovery, rs outperform |
| Double bottom | 2026-04-07 | Breakout on 2026-06-04 over the pivot ₹307.85 on volume -10.7% vs normal; last close ₹472.05, +53.3% from the pivot | no | clear uptrend, vs market, base length, second bottom, breakout volume, three bottoms, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
