# DALBHARAT — Dalmia Bharat Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-08-20 over the pivot ₹1,887.70 on volume +117.7% vs normal; last close ₹1,426.80, -24.4% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules).** Does not qualify — fails clear uptrend, prior uptrend, market new lows, rs recovery, rs outperform.

**§11:** -24.4% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/DALBHARAT.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -28.2%, Nifty 500 +2.0%, Nifty Smallcap 250 +8.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2019-01-22 (7.9 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.04x the average day of the 10 weeks before them — about the same — week by week 0.63x → 1.19x → 1.50x (rising), while the price went -9.6%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (245,427 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 153,779 | 0.63x | -5.8% |
| 2026-12-04 | 5 | 292,776 | 1.19x | -2.3% |
| 2026-12-08 (in progress) | 2 | 368,800 | 1.50x | -1.8% |
| **The 3 weeks** | 11 | 256,054 | **1.04x** | **-9.6%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,426.80 | ₹2,260.00 | ₹1,319.00 | 36.9% | ₹1,513.05 | ₹1,682.64 | 271,795 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-07-15 | ₹1,824.70 |
| top +4% | 2026-07-21 | ₹1,873.80 |
| 2nd base low | 2026-07-27 | ₹1,683.00 |
| Pivot | 2026-07-23 | ₹1,887.70 |
| Breakout | 2026-08-20 | ₹1,897.00 |
| Last close | 2026-12-08 | ₹1,426.80 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-05-04): the left peak is 19.6% under the year's high ₹2,496.30 (2025-09-17) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-05-04): up 16.9% from ₹1,717.30 (2026-03-23) to ₹2,007.60 (2026-05-04) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 5 (range ≤ 3.2%; the stock's usual weekly range 5.3%); ranges 5.9%, 8.7%, 3.1%, 2.6%, 5.3% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-31) traded 92.9% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-07-15 over ₹1,804.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +3.9% over that pivot, to ₹1,873.80 on 2026-07-21 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹1,683.00 is 6.7% under the first base's pivot ₹1,804.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 22 sessions (4.4 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-08-20 the stock did not close at a 52-week high; the Nifty 500 stood 2.4% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +117.7% against the 50-day average on 2026-08-20 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,897.00, +0.5% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 10.2% down from the top, 0.2 months from the start (2026-07-21) to the low (2026-07-27) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.4 weeks, 2026-07-21 to 2026-08-19 — a square box (4–7 weeks, 10.2% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-07-31), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 100 then 103 (first third = 100); +1.5% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 31.3% over 41 weeks (2025-08-29 → 2026-06-12) and has improved for 10 weeks since; still 25.0% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-08-19: the stock -13.6%, the Nifty 500 -1.1% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +4.8% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-07-23 | Breakout on 2026-08-19 over the pivot ₹1,859.80 on volume +2.5% vs normal; last close ₹1,426.80, -23.3% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length, shakeout, no wedge, breakout volume, consolidation, rs recovery, rs outperform |
| Double bottom | 2026-05-04 | Breakout on 2026-07-15 over the pivot ₹1,804.00 on volume +64.0% vs normal; last close ₹1,426.80, -20.9% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, vs market, base length, second bottom, upper half, above 10wk, rs recovery, rs outperform |
| Flat base | 2025-12-29 | Breakout on 2026-01-21 over the pivot ₹2,215.60 on volume +236.0% vs normal; last close ₹1,426.80, -35.6% from the pivot — since fallen below the base's last low | no | clear uptrend, flat length, consolidation, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
