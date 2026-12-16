# SHADOWFAX — SHADOWFAX TECHNOLOGIES L

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-12-11 over the pivot ₹321.75 on volume +39.3% vs normal; last close ₹326.30, +1.4% from the pivot.** Does not qualify — fails second length, market new lows, breakout volume, consolidation.

**§11:** +1.4% from the pivot, its RS line at a 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/SHADOWFAX.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 419). Its size segment is the Nifty Smallcap 250. Over the last year: the stock +196.7%, Nifty 500 +4.8%, Nifty Smallcap 250 +15.3%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2026-01-28 (0.9 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.74x the average day of the 10 weeks before them — lighter — week by week 1.06x → 0.53x → 0.46x (falling), while the price went +4.3%: **rising on lighter volume**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (5,456,902 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 5,771,391 | 1.06x | +0.8% |
| 2026-12-11 | 5 | 2,877,724 | 0.53x | +2.4% |
| 2026-12-15 (in progress) | 2 | 2,523,526 | 0.46x | +1.0% |
| **The 3 weeks** | 12 | 4,024,386 | **0.74x** | **+4.3%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹326.30 | ₹331.95 | ₹98.55 | 1.7% | ₹300.03 | ₹259.93 | 4,827,631 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-19 | ₹313.60 |
| top +4% | 2026-11-19 | ₹315.00 |
| 2nd base low | 2026-11-20 | ₹296.75 |
| Pivot | 2026-12-04 | ₹321.75 |
| Breakout | 2026-12-11 | ₹323.10 |
| Last close | 2026-12-15 | ₹326.30 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-10-12): the left peak is the year's high | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-10-12): up 206.8% from ₹98.55 (2026-01-30) to ₹302.35 (2026-10-12) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 4 (range ≤ 6.4%; the stock's usual weekly range 10.7%); ranges 11.0%, 5.7%, 6.8%, 5.8% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 57.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-11-19 over ₹304.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +3.6% over that pivot, to ₹315.00 on 2026-11-19 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹296.75 is 2.4% under the first base's pivot ₹304.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 15 sessions (3.0 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-12-11 the stock closed at a 52-week high; the Nifty 500 stood 0.7% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +39.3% against the 50-day average on 2026-12-11 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹323.10, +0.4% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 5.8% down from the top, 0.0 months from the start (2026-11-19) to the low (2026-11-20) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.0 weeks, 2026-11-19 to 2026-12-10 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-20), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 102 then 99 (first third = 100); +0.7% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 4.8% under its 52-week high (2026-10-09) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-10: the stock +45.9%, the Nifty 500 +8.4% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +3.4% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-10-12 | Breakout on 2026-11-19 over the pivot ₹304.00 on volume +72.6% vs normal; last close ₹326.30, +7.3% from the pivot | no | rs in base |
| Base on top of base | 2026-09-22 | Breakout on 2026-10-07 over the pivot ₹292.20 on volume -28.6% vs normal; last close ₹326.30, +11.7% from the pivot | no | second length, breakout volume, consolidation |
| Cup with handle | 2026-08-20 | Breakout on 2026-09-21 over the pivot ₹262.30 on volume +30.3% vs normal; last close ₹326.30, +24.4% from the pivot | no | vs market, rounded, base length, upper half, above 10wk, breakout volume |
| Double bottom | 2026-08-20 | Breakout on 2026-09-21 over the pivot ₹262.30 on volume +30.3% vs normal; last close ₹326.30, +24.4% from the pivot | no | vs market, base length, breakout volume |
| Flat base | 2026-08-20 | Breakout on 2026-09-21 over the pivot ₹268.65 on volume +30.3% vs normal; last close ₹326.30, +21.5% from the pivot | no | flat length, breakout volume |
| Base on top of base | 2026-07-31 | Breakout on 2026-08-19 over the pivot ₹263.70 on volume -7.7% vs normal; last close ₹326.30, +23.7% from the pivot | no | second length, market new lows, breakout volume, consolidation |
| Double bottom | 2026-07-07 | Breakout on 2026-07-31 over the pivot ₹233.92 on volume +1038.6% vs normal; last close ₹326.30, +39.5% from the pivot | no | vs market, base length, consolidation |
| Flat base | 2026-07-07 | Breakout on 2026-07-31 over the pivot ₹241.63 on volume +1038.6% vs normal; last close ₹326.30, +35.0% from the pivot | no | flat length, flat depth, consolidation |
| High tight flag | 2026-05-21 | Breakout on 2026-06-09 over the pivot ₹211.77 on volume +47.5% vs normal; last close ₹326.30, +54.1% from the pivot | no | pole weeks, flag volume |
| Flat base | 2026-02-13 | Breakout on 2026-04-10 over the pivot ₹128.00; last close ₹326.30, +154.9% from the pivot | no | flat depth |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
