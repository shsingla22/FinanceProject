# BANKINDIA — Bank of India

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-12-07 over the pivot ₹170.00 on volume +129.7% vs normal; last close ₹174.39, +2.6% from the pivot.** Does not qualify — fails clear uptrend, second length, market new lows, consolidation, rs recovery.

**§11:** +2.6% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/BANKINDIA.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +23.1%, Nifty 500 +2.9%, Nifty Midcap 150 +4.2%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1997-04-30 (29.6 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.54x the average day of the 10 weeks before them — heavier — week by week 1.33x → 1.89x → 1.20x (mixed), while the price went +7.3%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (10,150,402 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 13,530,706 | 1.33x | +3.7% |
| 2026-12-11 | 5 | 19,141,427 | 1.89x | +6.2% |
| 2026-12-15 (in progress) | 2 | 12,207,736 | 1.20x | -2.6% |
| **The 3 weeks** | 12 | 15,648,012 | **1.54x** | **+7.3%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹174.39 | ₹184.00 | ₹123.64 | 5.2% | ₹153.83 | ₹145.74 | 12,380,220 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-09 | ₹145.00 |
| top +18% | 2026-11-20 | ₹165.68 |
| 2nd base low | 2026-11-23 | ₹158.25 |
| Pivot | 2026-12-04 | ₹170.00 |
| Breakout | 2026-12-07 | ₹175.29 |
| Last close | 2026-12-15 | ₹174.39 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-07-21): the left peak is 16.3% under the year's high ₹178.36 (2026-02-27) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-07-21): up 37.2% from ₹108.81 (2025-08-01) to ₹149.33 (2026-07-21) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 3.4%; the stock's usual weekly range 5.7%); ranges 8.7%, 6.6%, 6.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 91.2% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-13, 2026-11-20); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-11-09 over ₹140.49 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +17.9% over that pivot, to ₹165.68 on 2026-11-20 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹158.25 is 12.6% above the first base's pivot ₹140.49 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 10 sessions (2.0 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-12-07 the stock did not close at a 52-week high; the Nifty 500 stood 0.6% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +129.7% against the 50-day average on 2026-12-07 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹175.29, +3.1% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 4.5% down from the top, 0.1 months from the start (2026-11-20) to the low (2026-11-23) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 2.0 weeks, 2026-11-20 to 2026-12-04 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-20), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 99 then 102 (first third = 100); +2.5% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 22.6% over 22 weeks (2026-02-27 → 2026-07-31) and has improved for 18 weeks since; still 7.8% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-04: the stock +20.7%, the Nifty 500 +7.0% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +14.6% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-06-15 | Breakout on 2026-11-11 over the pivot ₹147.90 on volume +206.5% vs normal; last close ₹174.39, +17.9% from the pivot | no | clear uptrend, depth, vs market, second bottom, handle length, upper half, above 10wk, handle drop, rs in base, rs recovery, rs outperform |
| Double bottom | 2026-07-21 | Breakout on 2026-11-09 over the pivot ₹140.49 on volume +120.3% vs normal; last close ₹174.39, +24.1% from the pivot | no | clear uptrend, rs recovery, rs outperform |
| Double bottom | 2026-04-22 | Breakout on 2026-05-27 over the pivot ₹146.40 on volume +12.3% vs normal; last close ₹174.39, +19.1% from the pivot | no | clear uptrend, depth, vs market, base length, breakout volume, rs recovery |
| Base on top of base | 2026-01-22 | Breakout on 2026-02-18 over the pivot ₹171.00 on volume +5.3% vs normal; last close ₹174.39, +2.0% from the pivot | no | second length, breakout volume, consolidation |
| Ascending base | 2025-07-02 | Breakout on 2026-02-17 over the pivot ₹169.90 on volume +37.0% vs normal; last close ₹174.39, +2.6% from the pivot | no | three pullbacks, market pullbacks, breakout volume |
| Base on top of base | 2025-11-10 | Breakout on 2026-01-16 over the pivot ₹153.73 on volume +119.3% vs normal; last close ₹174.39, +13.4% from the pivot (the same base also meets the flat base rules) | no | market new lows |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
