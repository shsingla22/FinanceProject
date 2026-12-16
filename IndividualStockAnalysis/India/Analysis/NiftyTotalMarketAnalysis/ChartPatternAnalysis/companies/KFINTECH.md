# KFINTECH — Kfin Technologies Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-12-14 over the pivot ₹1,007.95 on volume +146.3% vs normal; last close ₹984.10, -2.4% from the pivot.** Does not qualify — fails clear uptrend, prior uptrend, second length, market new lows, consolidation, rs in base.

**§11:** -2.4% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/KFINTECH.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -5.3%, Nifty 500 +2.9%, Nifty Smallcap 250 +10.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2022-12-29 (4.0 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"). It made its 52-week low ₹784.00 on 2026-10-26, with the Nifty 500 in a correction, and is +25.5% off it, above a rising 10-week average: a newcomer bouncing back (§12).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.01x the average day of the 10 weeks before them — about the same — week by week 1.00x → 0.66x → 1.92x (mixed), while the price went -0.5%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,036,105 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 1,033,771 | 1.00x | -0.7% |
| 2026-12-11 | 5 | 679,510 | 0.66x | +0.5% |
| 2026-12-15 (in progress) | 2 | 1,984,939 | 1.92x | -0.3% |
| **The 3 weeks** | 12 | 1,044,690 | **1.01x** | **-0.5%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹984.10 | ₹1,115.80 | ₹784.00 | 11.8% | ₹927.87 | ₹907.14 | 1,097,060 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-05 | ₹926.40 |
| top +11% | 2026-11-26 | ₹1,001.90 |
| 2nd base low | 2026-12-03 | ₹942.80 |
| Pivot | 2026-11-30 | ₹1,007.95 |
| Breakout | 2026-12-14 | ₹1,016.00 |
| Last close | 2026-12-15 | ₹984.10 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-08-21): the left peak is 18.3% under the year's high ₹1,215.00 (2025-10-28) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-08-21): up 26.4% from ₹784.95 (2026-05-18) to ₹992.40 (2026-08-21) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 4.0%; the stock's usual weekly range 6.7%); ranges 7.9%, 6.6%, 4.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-11) traded 64.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08, 2026-11-27); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-11-05 over ₹903.10 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +10.9% over that pivot, to ₹1,001.90 on 2026-11-26 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹942.80 is 4.4% above the first base's pivot ₹903.10 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 12 sessions (2.4 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-12-14 the stock did not close at a 52-week high; the Nifty 500 stood 0.7% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +146.3% against the 50-day average on 2026-12-14 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,016.00, +0.8% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 5.9% down from the top, 0.2 months from the start (2026-11-26) to the low (2026-12-03) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 2.4 weeks, 2026-11-26 to 2026-12-11 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-27), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 99 then 99 (first third = 100); -1.4% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 22.5% over 20 weeks (2025-12-26 → 2026-05-15) and has improved for 30 weeks since; still 12.0% under its high | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-11: the stock +22.5%, the Nifty 500 +9.6% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +4.8% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-08-21 | Breakout on 2026-11-26 over the pivot ₹985.00 on volume +418.9% vs normal; last close ₹984.10, -0.1% from the pivot | no | clear uptrend, prior uptrend, rounded |
| Double bottom | 2026-04-22 | Breakout on 2026-11-26 over the pivot ₹985.00 on volume +418.9% vs normal; last close ₹984.10, -0.1% from the pivot | no | clear uptrend, prior uptrend, base length, three bottoms |
| Double bottom | 2026-08-21 | Breakout on 2026-11-05 over the pivot ₹903.10 on volume +24.4% vs normal; last close ₹984.10, +9.0% from the pivot | no | clear uptrend, prior uptrend, base length, breakout volume, rs in base |
| Flat base | 2026-06-22 | Breakout on 2026-07-27 over the pivot ₹930.00 on volume +836.5% vs normal; last close ₹984.10, +5.8% from the pivot | no | clear uptrend, prior uptrend, flat length, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
