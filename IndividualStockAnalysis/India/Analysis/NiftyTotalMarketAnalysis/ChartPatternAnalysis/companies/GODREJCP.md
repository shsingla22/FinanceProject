# GODREJCP — Godrej Consumer Products Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 10 sessions; pivot ₹963.00 is 7.2% above the last close ₹898.70.** Does not qualify — fails clear uptrend, prior uptrend, second length, market new lows, consolidation, rs recovery, rs outperform.

![weekly chart with the general market](../charts/GODREJCP.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock -20.6%, Nifty 500 +2.0%, Nifty Midcap 150 +2.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2001-06-20 (25.5 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.19x the average day of the 10 weeks before them — about the same — week by week 1.56x → 1.03x → 0.83x (falling), while the price went -2.3%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,548,075 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 2,408,236 | 1.56x | -0.1% |
| 2026-12-04 | 5 | 1,596,482 | 1.03x | +1.8% |
| 2026-12-08 (in progress) | 2 | 1,288,248 | 0.83x | -4.0% |
| **The 3 weeks** | 11 | 1,835,623 | **1.19x** | **-2.3%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹898.70 | ₹1,273.90 | ₹777.20 | 29.4% | ₹878.63 | ₹948.40 | 1,484,726 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-17 | ₹894.50 |
| top +8% | 2026-11-25 | ₹963.00 |
| 2nd base low | 2026-12-08 | ₹897.80 |
| Pivot | 2026-11-25 | ₹963.00 |
| Last close | 2026-12-08 | ₹898.70 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-09-21): the left peak is 30.1% under the year's high ₹1,273.90 (2026-01-07) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-09-21): up 4.2% from ₹855.15 (2026-09-08) to ₹891.00 (2026-09-21) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 2.8%; the stock's usual weekly range 4.6%); ranges 5.6%, 4.5%, 4.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-08) traded 38.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-11-17 over ₹893.20 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +7.8% over that pivot, to ₹963.00 on 2026-11-25 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹897.80 is 0.5% above the first base's pivot ₹893.20 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 10 sessions (2.0 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 6.8% down from the top, 0.4 months from the start (2026-11-25) to the low (2026-12-08) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 2.0 weeks, 2026-11-25 to 2026-12-08 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-27), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 101 then 96 (first third = 100); -3.6% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 33.5% over 41 weeks (2026-01-23 → 2026-11-08) and has improved for 5 weeks since; still 32.3% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock -9.9%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -1.0% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-09-21 | Breakout on 2026-11-17 over the pivot ₹893.20 on volume -42.6% vs normal; last close ₹898.70, +0.6% from the pivot | no | clear uptrend, prior uptrend, breakout volume, rs in base, rs recovery, rs outperform |
| Double bottom | 2025-09-04 | Breakout on 2026-02-24 over the pivot ₹1,229.10 on volume +9.5% vs normal; last close ₹898.70, -26.9% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, second bottom, shakeout, upper half, above 10wk, no wedge, breakout volume, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
