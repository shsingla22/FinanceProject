# BUILDPRO — SHANKARA BUILDPRO LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Ascending base: Breakout on 2026-11-04 over the pivot ₹180.20 on volume +43.4% vs normal; last close ₹149.18, -17.2% from the pivot — since fallen below the base's last low.** Does not qualify — fails three pullbacks, market pullbacks, rs recovery, rs outperform.

**§11:** -17.2% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/BUILDPRO.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,009). It ranks 1,009 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -8.2%, Nifty 500 +3.5%, Nifty Microcap 250 +15.4%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2026-01-09 (0.9 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.75x the average day of the 10 weeks before them — lighter — week by week 1.52x → 0.23x → 0.50x (mixed), while the price went -19.5%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (619,271 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 939,069 | 1.52x | -8.7% |
| 2026-12-04 | 5 | 144,553 | 0.23x | -4.3% |
| 2026-12-08 (in progress) | 2 | 311,270 | 0.50x | -7.9% |
| **The 3 weeks** | 11 | 463,780 | **0.75x** | **-19.5%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹149.18 | ₹276.00 | ₹127.20 | 46.0% | ₹191.32 | ₹222.64 | 600,153 |

## The pattern: Ascending base

| Point | Date | Price |
|---|---|---:|
| high 1 | 2026-01-29 | ₹150.21 |
| −8% | 2026-01-30 | ₹137.48 |
| high 2 | 2026-02-01 | ₹156.59 |
| −11% | 2026-02-02 | ₹140.00 |
| high 3 | 2026-02-11 | ₹180.20 |
| −15% | 2026-11-02 | ₹152.36 |
| Pivot | 2026-02-11 | ₹180.20 |
| Breakout | 2026-11-04 | ₹182.03 |
| Last close | 2026-12-08 | ₹149.18 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | only 12 sessions of history before the left peak | — n/a |
| General · core | Look for at least a 30% increase in the prior uptrend. | only 12 sessions of history before the left peak | — n/a |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | too little history for the stock's usual weekly range | — n/a |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-02-01) traded 70.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 4 up week(s) on volume ≥ 1.5x the 10-week average (2026-05-08, 2026-07-10, 2026-08-07, 2026-11-08); 3 such down week(s) (2026-04-24, 2026-05-22, 2026-07-17) | ✅ pass |
| Ascending base · core | Three 10%–20% pullbacks. | 8.5% (2026-01-29 → 2026-01-30); 10.6% (2026-02-01 → 2026-02-02); 15.4% (2026-02-11 → 2026-11-02) | ❌ **fail** |
| Ascending base · core | Each low in price during the sell-off higher than the preceding one. | ₹137.48 → ₹140.00 → ₹152.36 | ✅ pass |
| Market · core | Each pullback occurs due to the general market declining at the time. | Nifty 500 over each pullback: -0.2%; +1.0%; -6.5% | ❌ **fail** |
| Ascending base | It occurs midway along a move up, after the stock has run up off an earlier base. | no breakout from another base in the six months before | ❌ **fail** |
| Ascending base | Examples run 11 and 13 weeks (SKILL: 9–18 weeks). | 37.8 weeks | ❌ **fail** |
| Pivot and breakout · core | The buy point is as soon as the stock makes a new high after the third pullback; volume at least 40–50% above normal (the cup's measure). | +43.4% against the 50-day average on 2026-11-04 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹182.03, +1.0% over the pivot, in the lower half of the day's range | ❌ **fail** |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 8.5% down from the top, 0.0 months from the start (2026-01-29) to the low (2026-01-30) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 37.8 weeks, 2026-01-29 to 2026-11-03 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-07-17); 3 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-02-01), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 114 then 120 (first third = 100); +22.3% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 31.5% over 5 weeks (2026-10-01 → 2026-11-03) and has improved for 0 weeks since; still 31.5% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-11-03: the stock -19.1%, the Nifty 500 -1.4% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -30.6% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-04-20 | Breakout on 2026-07-10 over the pivot ₹248.80 on volume +417.1% vs normal; last close ₹149.18, -40.0% from the pivot — since fallen below the base's last low | no | market new lows |
| Double bottom | 2026-05-19 | Breakout on 2026-07-09 over the pivot ₹239.80 on volume +817.7% vs normal; last close ₹149.18, -37.8% from the pivot (another base of the same kind, from 2026-04-20, broke out the same day) | no | vs market, base length, rs in base, rs recovery |
| Cup with handle | 2026-02-26 | Breakout on 2026-04-06 over the pivot ₹209.00 on volume +52.3% vs normal; last close ₹149.18, -28.6% from the pivot — since fallen below the base's last low | no | vs market, rounded, base length, shakeout, upper half, no wedge, handle drop, consolidation |
| Flat base | 2026-02-26 | Breakout on 2026-04-06 over the pivot ₹210.04 on volume +52.3% vs normal; last close ₹149.18, -29.0% from the pivot — since fallen below the base's last low | no | flat length, flat depth, consolidation |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
