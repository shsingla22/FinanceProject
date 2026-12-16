# GAIL — GAIL (India) Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-12-07 over the pivot ₹192.30 on volume +104.4% vs normal; last close ₹186.65, -2.9% from the pivot.** Does not qualify — fails clear uptrend, second length, market new lows, consolidation.

**§11:** -2.9% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/GAIL.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +11.2%, Nifty 500 +2.9%, Nifty 100 +1.6%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1997-04-02 (29.7 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.86x the average day of the 10 weeks before them — heavier — week by week 1.81x → 1.74x → 2.28x (mixed), while the price went +0.9%: **heavier volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (9,063,992 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 16,409,702 | 1.81x | +3.9% |
| 2026-12-11 | 5 | 15,785,593 | 1.74x | +4.9% |
| 2026-12-15 (in progress) | 2 | 20,703,391 | 2.28x | -7.5% |
| **The 3 weeks** | 12 | 16,865,271 | **1.86x** | **+0.9%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹186.65 | ₹203.00 | ₹134.36 | 8.1% | ₹182.98 | ₹175.75 | 11,129,495 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-04 | ₹186.22 |
| top +5% | 2026-11-19 | ₹192.30 |
| 2nd base low | 2026-11-30 | ₹184.31 |
| Pivot | 2026-11-19 | ₹192.30 |
| Breakout | 2026-12-07 | ₹196.41 |
| Last close | 2026-12-15 | ₹186.65 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-08-03): the left peak is 3.4% under the year's high ₹188.89 (2025-07-24); the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-08-03): up 35.7% from ₹134.36 (2026-03-23) to ₹182.38 (2026-08-03) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 2.7%; the stock's usual weekly range 4.5%); ranges 3.5%, 3.8%, 4.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 59.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08, 2026-12-04); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-11-04 over ₹182.38 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +5.4% over that pivot, to ₹192.30 on 2026-11-19 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹184.31 is 1.1% above the first base's pivot ₹182.38 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 11 sessions (2.2 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-12-07 the stock closed at a 52-week high; the Nifty 500 stood 0.6% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +104.4% against the 50-day average on 2026-12-07 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹196.41, +2.1% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 4.2% down from the top, 0.4 months from the start (2026-11-19) to the low (2026-11-30) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 2.2 weeks, 2026-11-19 to 2026-12-04 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-20), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 97 then 101 (first third = 100); +0.5% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 0.0% under its 52-week high (2026-12-04) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-04: the stock +14.8%, the Nifty 500 +7.0% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +4.4% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-07-31 | Breakout on 2026-11-04 over the pivot ₹182.38 on volume +129.6% vs normal; last close ₹186.65, +2.3% from the pivot (the same base also meets the ascending base and flat base rules) | no | clear uptrend |
| Flat base | 2026-06-22 | Breakout on 2026-07-31 over the pivot ₹178.47 on volume +302.4% vs normal; last close ₹186.65, +4.6% from the pivot | no | clear uptrend |
| Base on top of base | 2026-05-25 | Breakout on 2026-06-15 over the pivot ₹171.20 on volume +56.1% vs normal; last close ₹186.65, +9.0% from the pivot | no | clear uptrend, prior uptrend, second length, market new lows, consolidation, rs recovery |
| Cup with handle | 2026-02-27 | Breakout on 2026-05-25 over the pivot ₹168.09 on volume +169.3% vs normal; last close ₹186.65, +11.0% from the pivot | no | clear uptrend, prior uptrend, upper half, above 10wk, rs recovery, rs outperform |
| Double bottom | 2026-01-02 | Breakout on 2026-02-18 over the pivot ₹167.12 on volume +8.5% vs normal; last close ₹186.65, +11.7% from the pivot | no | clear uptrend, prior uptrend, depth, base length, shakeout, upper half, above 10wk, no wedge, breakout volume, rs in base, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
