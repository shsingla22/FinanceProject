# MARUTI — Maruti Suzuki India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 12 sessions; pivot ₹14,333.00 is 5.2% above the last close ₹13,625.00.** Does not qualify — fails clear uptrend, prior uptrend, second length, market new lows, consolidation, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/MARUTI.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock -16.1%, Nifty 500 +2.0%, Nifty 100 +0.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2003-07-09 (23.4 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.97x the average day of the 10 weeks before them — about the same — week by week 1.32x → 0.85x → 0.56x (falling), while the price went -2.8%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (566,447 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 746,210 | 1.32x | -1.8% |
| 2026-12-04 | 5 | 482,857 | 0.85x | -1.8% |
| 2026-12-08 (in progress) | 2 | 314,996 | 0.56x | +0.8% |
| **The 3 weeks** | 11 | 548,102 | **0.97x** | **-2.8%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹13,625.00 | ₹17,370.00 | ₹10,985.00 | 21.6% | ₹12,612.70 | ₹13,031.87 | 593,031 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-19 | ₹13,589.00 |
| top +6% | 2026-11-20 | ₹14,047.00 |
| 2nd base low | 2026-12-02 | ₹13,340.00 |
| Pivot | 2026-11-23 | ₹14,333.00 |
| Last close | 2026-12-08 | ₹13,625.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-07-07): the left peak is 16.0% under the year's high ₹17,370.00 (2026-01-05) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-07-07): up 19.6% from ₹12,201.00 (2026-03-30) to ₹14,598.00 (2026-07-07) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 2.6%; the stock's usual weekly range 4.4%); ranges 10.8%, 4.6%, 5.1%, 2.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-08) traded 22.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-20); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-11-19 over ₹13,215.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +6.3% over that pivot, to ₹14,047.00 on 2026-11-20 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹13,340.00 is 0.9% above the first base's pivot ₹13,215.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 12 sessions (2.4 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 5.0% down from the top, 0.4 months from the start (2026-11-20) to the low (2026-12-02) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 2.4 weeks, 2026-11-20 to 2026-12-08 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-11-20, 2026-12-08), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 97 then 97 (first third = 100); -3.6% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 26.7% over 41 weeks (2026-01-02 → 2026-10-16) and has improved for 8 weeks since; still 20.3% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +5.5%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +7.8% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-07-07 | Breakout on 2026-11-19 over the pivot ₹13,215.00 on volume +195.0% vs normal; last close ₹13,625.00, +3.1% from the pivot | no | clear uptrend, prior uptrend, vs market, rounded, shakeout, upper half, rs in base, rs recovery, rs outperform |
| Flat base | 2026-04-10 | Breakout on 2026-06-30 over the pivot ₹13,976.00 on volume +227.1% vs normal; last close ₹13,625.00, -2.5% from the pivot | no | clear uptrend, prior uptrend, three bottoms, rs recovery, rs outperform |
| Flat base | 2025-09-26 | Breakout on 2026-01-02 over the pivot ₹16,818.00 on volume +16.0% vs normal; last close ₹13,625.00, -19.0% from the pivot — since fallen below the base's last low | no | breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
