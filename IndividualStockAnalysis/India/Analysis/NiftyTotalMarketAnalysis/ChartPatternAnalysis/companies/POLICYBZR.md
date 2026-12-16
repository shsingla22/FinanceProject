# POLICYBZR — PB Fintech Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-11-13 over the pivot ₹1,092.00 on volume +80.9% vs normal; last close ₹1,206.40, +10.5% from the pivot.** Does not qualify — fails clear uptrend, prior uptrend, flat length, flat depth, consolidation, rs recovery, rs outperform.

**§11:** +10.5% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/POLICYBZR.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock -38.4%, Nifty 500 +2.9%, Nifty Midcap 150 +4.2%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2021-11-15 (5.1 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings). It made its 52-week low ₹916.00 on 2026-11-03, with the Nifty 500 in a correction, and is +31.7% off it, above a rising 10-week average: a newcomer bouncing back (§12).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.38x the average day of the 10 weeks before them — lighter — week by week 0.46x → 0.37x → 0.22x (falling), while the price went +1.7%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (6,319,885 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 2,879,211 | 0.46x | +1.7% |
| 2026-12-11 | 5 | 2,335,458 | 0.37x | +2.1% |
| 2026-12-15 (in progress) | 2 | 1,410,314 | 0.22x | -2.1% |
| **The 3 weeks** | 12 | 2,407,831 | **0.38x** | **+1.7%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,206.40 | ₹1,964.20 | ₹916.00 | 38.6% | ₹1,101.14 | ₹1,413.95 | 3,845,081 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹1,092.00 | 2026-10-16 | ₹1,092.00 |
| low −16% | 2026-11-03 | ₹916.00 |
| Pivot | 2026-10-16 | ₹1,092.00 |
| Breakout | 2026-11-13 | ₹1,105.00 |
| Last close | 2026-12-15 | ₹1,206.40 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 44.4% under the year's high ₹1,964.20 (2025-12-09) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 15.5% from ₹945.10 (2026-10-05) to ₹1,092.00 (2026-10-16) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 5 (range ≤ 4.2%; the stock's usual weekly range 7.0%); ranges 7.7%, 7.1%, 6.2%, 10.5%, 15.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-13) traded 137.8% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 19 sessions (3.8 weeks) from 2026-10-16 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 16.1% from the base's high ₹1,092.00 to its low ₹916.00 (2026-11-03) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 16.1% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -7.1% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -32.7% from the double bottom pivot ₹1,622.00 (breakout 2026-08-03) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +80.9% against the 50-day average on 2026-11-13 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,105.00, +1.2% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 16.1% down from the top, 0.6 months from the start (2026-10-16) to the low (2026-11-03) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.8 weeks, 2026-10-16 to 2026-11-12 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-08), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 91 then 92 (first third = 100); -8.4% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 49.3% over 47 weeks (2025-12-12 → 2026-11-08) and has improved for 1 weeks since; still 45.8% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-11-12: the stock -35.8%, the Nifty 500 +6.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -1.9% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-08-26 | Breakout on 2026-09-23 over the pivot ₹1,875.00 on volume +75.4% vs normal; last close ₹1,206.40, -35.7% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, second length, consolidation |
| Cup with handle | 2026-05-20 | Breakout on 2026-08-11 over the pivot ₹1,711.30 on volume +45.6% vs normal; last close ₹1,206.40, -29.5% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, rounded, base length, handle length, upper half, above 10wk, handle drop, heavy selling, rs in base, rs recovery |
| Double bottom | 2026-05-20 | Breakout on 2026-08-11 over the pivot ₹1,711.30 on volume +45.6% vs normal; last close ₹1,206.40, -29.5% from the pivot | no | clear uptrend, vs market, base length, second bottom, heavy selling, rs in base, rs recovery |
| Double bottom | 2026-06-22 | Breakout on 2026-08-03 over the pivot ₹1,622.00 on volume -71.6% vs normal; last close ₹1,206.40, -25.6% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, breakout volume, rs recovery, rs outperform |
| Base on top of base | 2026-04-24 | Breakout on 2026-05-18 over the pivot ₹1,735.00 on volume +32.0% vs normal; last close ₹1,206.40, -30.5% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, second length, market new lows, breakout volume, consolidation, rs recovery, rs outperform |
| Flat base | 2026-03-18 | Breakout on 2026-04-16 over the pivot ₹1,546.70 on volume +144.4% vs normal; last close ₹1,206.40, -22.0% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, flat length, consolidation, rs in base, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
