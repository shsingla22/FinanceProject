# JKLAKSHMI — JK Lakshmi Cement Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-12-09 over the pivot ₹544.55 on volume -50.3% vs normal; last close ₹548.65, +0.8% from the pivot.** Does not qualify — fails clear uptrend, prior uptrend, second length, market new lows, breakout volume, consolidation, rs recovery, rs outperform.

**§11:** +0.8% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/JKLAKSHMI.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -30.1%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2006-06-19 (20.5 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.58x the average day of the 10 weeks before them — lighter — week by week 0.77x → 0.41x → 0.54x (mixed), while the price went +3.8%: **rising on lighter volume**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (167,362 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 129,236 | 0.77x | +0.4% |
| 2026-12-11 | 5 | 68,794 | 0.41x | +2.7% |
| 2026-12-15 (in progress) | 2 | 90,580 | 0.54x | +0.7% |
| **The 3 weeks** | 12 | 97,609 | **0.58x** | **+3.8%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹548.65 | ₹810.95 | ₹452.65 | 32.3% | ₹505.64 | ₹536.83 | 153,887 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-25 | ₹535.20 |
| top +0% | 2026-11-25 | ₹537.20 |
| 2nd base low | 2026-11-27 | ₹519.10 |
| Pivot | 2026-12-08 | ₹544.55 |
| Breakout | 2026-12-09 | ₹545.60 |
| Last close | 2026-12-15 | ₹548.65 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-09-18): the left peak is 42.3% under the year's high ₹927.75 (2025-09-17) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-09-18): up 8.0% from ₹495.20 (2026-09-09) to ₹535.00 (2026-09-18) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 3.6%; the stock's usual weekly range 6.0%); ranges 4.4%, 4.4%, 4.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-04) traded 115.0% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-11-25 over ₹535.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +0.4% over that pivot, to ₹537.20 on 2026-11-25 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹519.10 is 3.0% under the first base's pivot ₹535.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 10 sessions (2.0 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-12-09 the stock did not close at a 52-week high; the Nifty 500 stood 0.3% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | -50.3% against the 50-day average on 2026-12-09 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹545.60, +0.2% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 3.4% down from the top, 0.1 months from the start (2026-11-25) to the low (2026-11-27) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 2.0 weeks, 2026-11-25 to 2026-12-08 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-27), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 100 then 101 (first third = 100); +1.1% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 42.8% over 41 weeks (2026-01-23 → 2026-11-08) and has improved for 5 weeks since; still 36.2% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock -8.4%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +7.6% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-09-18 | Breakout on 2026-11-25 over the pivot ₹535.00 on volume +31.3% vs normal; last close ₹548.65, +2.6% from the pivot | no | clear uptrend, prior uptrend, flat depth, breakout volume, rs recovery, rs outperform |
| Flat base | 2026-04-17 | Breakout on 2026-05-11 over the pivot ₹679.95 on volume -10.6% vs normal; last close ₹548.65, -19.3% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, flat length, breakout volume, consolidation, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
