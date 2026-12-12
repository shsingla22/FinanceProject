# SURAKSHA — SURAKSHA DIAGNOSTIC LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-09-21 over the pivot ₹349.00 on volume +60.3% vs normal; last close ₹289.90, -16.9% from the pivot — since fallen below the base's last low.** Does not qualify — fails clear uptrend, prior uptrend, short advance, second length, consolidation.

**§11:** -16.9% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/SURAKSHA.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,224). It ranks 1,224 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +2.7%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2024-12-06 (2.0 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 16.94x the average day of the 10 weeks before them — heavier — week by week 0.52x → 34.66x → 5.48x (mixed), while the price went -6.9%: **selling — heavier volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (122,774 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 63,350 | 0.52x | -0.1% |
| 2026-12-04 | 5 | 4,254,810 | 34.66x | -5.9% |
| 2026-12-08 (in progress) | 2 | 673,038 | 5.48x | -1.0% |
| **The 3 weeks** | 11 | 2,079,412 | **16.94x** | **-6.9%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹289.90 | ₹384.00 | ₹224.10 | 24.5% | ₹312.96 | ₹300.63 | 551,717 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-08-13 | ₹304.45 |
| top +21% | 2026-08-26 | ₹340.50 |
| 2nd base low | 2026-09-16 | ₹300.00 |
| Pivot | 2026-09-09 | ₹349.00 |
| Breakout | 2026-09-21 | ₹349.10 |
| Last close | 2026-12-08 | ₹289.90 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-06-23): the left peak is 20.0% under the year's high ₹352.50 (2025-06-25) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-06-23): up 25.8% from ₹224.10 (2026-03-30) to ₹281.95 (2026-06-23) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 4.0%; the stock's usual weekly range 6.6%); ranges 8.8%, 5.4%, 9.5%, 11.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-18) traded 74.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-08-14); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-08-13 over ₹281.95 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +20.8% over that pivot, to ₹340.50 on 2026-08-26 | ❌ **fail** |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹300.00 is 6.4% above the first base's pivot ₹281.95 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 17 sessions (3.4 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 2 new three-month low(s) during the second base (the last on 2026-09-15) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-09-21 the stock closed at a 52-week high; the Nifty 500 stood 5.1% under its own | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +60.3% against the 50-day average on 2026-09-21 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹349.10, +0.0% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 11.9% down from the top, 0.7 months from the start (2026-08-26) to the low (2026-09-16) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.4 weeks, 2026-08-26 to 2026-09-18 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-09-18), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 98 then 102 (first third = 100); +1.5% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 0.0% under its 52-week high (2026-09-18) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-09-18: the stock +33.5%, the Nifty 500 +6.2% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +39.4% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-06-23 | Breakout on 2026-08-13 over the pivot ₹281.95 on volume +5403.4% vs normal; last close ₹289.90, +2.8% from the pivot | no | clear uptrend, prior uptrend, rs recovery, rs outperform |
| Double bottom | 2025-11-10 | Breakout on 2026-05-08 over the pivot ₹292.10 on volume +17.2% vs normal; last close ₹289.90, -0.8% from the pivot | no | clear uptrend, vs market, second bottom, shakeout, upper half, no wedge, breakout volume, rs recovery, rs outperform |
| Flat base | 2026-04-10 | Breakout on 2026-05-08 over the pivot ₹292.10 on volume +17.2% vs normal; last close ₹289.90, -0.8% from the pivot | no | clear uptrend, flat length, breakout volume, consolidation, rs recovery, rs outperform |
| Base on top of base | 2026-04-15 | Breakout on 2026-05-08 over the pivot ₹289.75 on volume +17.2% vs normal; last close ₹289.90, +0.1% from the pivot | no | clear uptrend, prior uptrend, second length, market new lows, breakout volume, consolidation, rs recovery, rs outperform |
| Double bottom | 2026-02-10 | Breakout on 2026-04-15 over the pivot ₹276.00 on volume +5.7% vs normal; last close ₹289.90, +5.0% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, second bottom, breakout volume, rs recovery, rs outperform |
| Flat base | 2026-01-07 | Breakout on 2026-02-03 over the pivot ₹281.65 on volume +64.1% vs normal; last close ₹289.90, +2.9% from the pivot | no | clear uptrend, prior uptrend, flat length, consolidation, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
