# ICICIBANK — ICICI Bank Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-11-05 over the pivot ₹1,480.00 on volume +245.4% vs normal; last close ₹1,666.50, +12.6% from the pivot (the same base also meets the flat base rules).** Does not qualify — fails prior uptrend.

**§11:** +12.6% from the pivot, its RS line at a 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/ICICIBANK.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +21.4%, Nifty 500 +2.0%, Nifty 100 +0.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1997-09-17 (29.2 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.11x the average day of the 10 weeks before them — about the same — week by week 1.20x → 1.15x → 0.85x (falling), while the price went +1.6%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (14,527,111 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 17,379,592 | 1.20x | -2.8% |
| 2026-12-04 | 5 | 16,765,287 | 1.15x | +4.4% |
| 2026-12-08 (in progress) | 2 | 12,309,712 | 0.85x | +0.2% |
| **The 3 weeks** | 11 | 16,178,566 | **1.11x** | **+1.6%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,666.50 | ₹1,685.10 | ₹1,187.60 | 1.1% | ₹1,525.57 | ₹1,423.27 | 15,920,679 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-07-02 | ₹1,400.00 |
| top +6% | 2026-07-20 | ₹1,480.00 |
| 2nd base low | 2026-09-29 | ₹1,291.00 |
| Pivot | 2026-07-20 | ₹1,480.00 |
| Breakout | 2026-11-05 | ₹1,500.00 |
| Last close | 2026-12-08 | ₹1,666.50 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2025-10-20): the left peak is 3.7% under the year's high ₹1,500.00 (2025-07-25); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2025-10-20): up 21.8% from ₹1,186.00 (2025-01-23) to ₹1,445.00 (2025-10-20) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 2.3%; the stock's usual weekly range 3.8%); ranges 3.5%, 4.2%, 5.0%, 2.6%, 3.1%, 12.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-01) traded 90.9% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-07-02 over ₹1,393.10 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +6.2% over that pivot, to ₹1,480.00 on 2026-07-20 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹1,291.00 is 7.3% under the first base's pivot ₹1,393.10 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 75 sessions (15.0 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 8 new three-month low(s) during the second base (the last on 2026-10-23) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-11-05 the stock closed at a 52-week high; the Nifty 500 stood 3.6% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +245.4% against the 50-day average on 2026-11-05 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,500.00, +1.4% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 12.8% down from the top, 2.3 months from the start (2026-07-20) to the low (2026-09-29) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 15.0 weeks, 2026-07-20 to 2026-11-04 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-09-25), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 98 then 104 (first third = 100); +0.0% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 3.9% under its 52-week high (2026-10-23) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-11-04: the stock +13.8%, the Nifty 500 -0.2% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +6.6% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-07-20 | Breakout on 2026-11-03 over the pivot ₹1,411.80 on volume +55.7% vs normal; last close ₹1,666.50, +18.0% from the pivot | no | clear uptrend, prior uptrend, rounded, upper half, above 10wk |
| Cup with handle | 2026-04-21 | Breakout on 2026-07-17 over the pivot ₹1,433.00 on volume -24.8% vs normal; last close ₹1,666.50, +16.3% from the pivot | no | clear uptrend, prior uptrend, vs market, shakeout, no wedge, breakout volume, rs recovery |
| Saucer with handle | 2025-10-20 | Breakout on 2026-07-17 over the pivot ₹1,433.00 on volume -24.8% vs normal; last close ₹1,666.50, +16.3% from the pivot | no | prior uptrend, rounded, shakeout, no wedge, breakout volume, rs recovery |
| Flat base | 2026-02-13 | Breakout on 2026-07-17 over the pivot ₹1,434.40 on volume -24.8% vs normal; last close ₹1,666.50, +16.2% from the pivot | no | clear uptrend, prior uptrend, flat depth, breakout volume, rs recovery |
| Double bottom | 2025-10-20 | Breakout on 2026-07-02 over the pivot ₹1,393.10 on volume -3.9% vs normal; last close ₹1,666.50, +19.6% from the pivot | no | prior uptrend, base length, second bottom, breakout volume, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
