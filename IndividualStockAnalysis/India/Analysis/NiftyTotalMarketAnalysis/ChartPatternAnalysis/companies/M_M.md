# M&M — Mahindra & Mahindra Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 17 sessions; pivot ₹3,570.00 is 1.3% above the last close ₹3,523.20 (the same base also meets the flat base rules).** Does not qualify — fails clear uptrend, prior uptrend, second length, market new lows, consolidation, rs recovery.

![weekly chart with the general market](../charts/M_M.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock -3.1%, Nifty 500 +2.9%, Nifty 100 +1.6%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1996-01-03 (30.9 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.70x the average day of the 10 weeks before them — lighter — week by week 0.76x → 0.59x → 0.81x (mixed), while the price went +2.1%: **rising on lighter volume**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (2,950,899 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 2,236,717 | 0.76x | -1.9% |
| 2026-12-11 | 5 | 1,750,613 | 0.59x | +2.8% |
| 2026-12-15 (in progress) | 2 | 2,388,906 | 0.81x | +1.2% |
| **The 3 weeks** | 12 | 2,059,539 | **0.70x** | **+2.1%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹3,523.20 | ₹3,839.90 | ₹2,744.30 | 8.2% | ₹3,260.64 | ₹3,189.82 | 2,790,168 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-19 | ₹3,509.00 |
| top +3% | 2026-11-20 | ₹3,570.00 |
| 2nd base low | 2026-12-07 | ₹3,337.30 |
| Pivot | 2026-11-20 | ₹3,570.00 |
| Last close | 2026-12-15 | ₹3,523.20 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-08-10): the left peak is 8.0% under the year's high ₹3,839.90 (2026-01-05); the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-08-10): up 22.1% from ₹2,896.00 (2026-03-16) to ₹3,534.60 (2026-08-10) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 2.8%; the stock's usual weekly range 4.7%); ranges 7.2%, 3.8%, 4.9%, 4.7%, 2.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-11) traded 87.7% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-11-19 over ₹3,465.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +3.0% over that pivot, to ₹3,570.00 on 2026-11-20 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹3,337.30 is 3.7% under the first base's pivot ₹3,465.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 17 sessions (3.4 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 6.5% down from the top, 0.6 months from the start (2026-11-20) to the low (2026-12-07) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.4 weeks, 2026-11-20 to 2026-12-15 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-20), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 98 then 100 (first third = 100); -1.1% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 19.0% over 40 weeks (2026-01-02 → 2026-10-09) and has improved for 10 weeks since; still 7.7% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +12.4%, the Nifty 500 +5.7% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +4.6% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-08-10 | Breakout on 2026-11-19 over the pivot ₹3,465.00 on volume +85.8% vs normal; last close ₹3,523.20, +1.7% from the pivot | no | clear uptrend, prior uptrend, rounded, rs recovery |
| Base on top of base | 2026-05-07 | Breakout on 2026-08-07 over the pivot ₹3,485.80 on volume +9.3% vs normal; last close ₹3,523.20, +1.1% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, on top, market new lows, breakout volume, rs recovery, rs outperform |
| Double bottom | 2026-01-05 | Breakout on 2026-08-03 over the pivot ₹3,399.00 on volume -29.0% vs normal; last close ₹3,523.20, +3.7% from the pivot | no | base length, breakout volume, heavy selling, rs in base, rs recovery, rs outperform |
| Base on top of base | 2026-06-25 | Breakout on 2026-07-23 over the pivot ₹3,219.90 on volume -7.7% vs normal; last close ₹3,523.20, +9.4% from the pivot | no | clear uptrend, prior uptrend, second length, market new lows, breakout volume, consolidation, rs recovery, rs outperform |
| Cup with handle | 2026-05-07 | Breakout on 2026-06-25 over the pivot ₹3,167.00 on volume +83.8% vs normal; last close ₹3,523.20, +11.2% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, upper half, above 10wk, rs in base, rs recovery, rs outperform |
| Double bottom | 2026-05-07 | Breakout on 2026-06-15 over the pivot ₹3,067.10 on volume +63.8% vs normal; last close ₹3,523.20, +14.9% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, second bottom, upper half, above 10wk, rs in base, rs outperform |
| Flat base | 2026-04-15 | Breakout on 2026-05-07 over the pivot ₹3,315.70 on volume +45.2% vs normal; last close ₹3,523.20, +6.3% from the pivot | no | clear uptrend, flat length, consolidation, rs outperform |
| Cup with handle | 2026-01-05 | Breakout on 2026-02-10 over the pivot ₹3,643.80 on volume -9.1% vs normal; last close ₹3,523.20, -3.3% from the pivot | no | vs market, rounded, base length, shakeout, upper half, above 10wk, breakout volume |
| Base on top of base | 2025-11-11 | Breakout on 2026-01-02 over the pivot ₹3,795.00 on volume -28.6% vs normal; last close ₹3,523.20, -7.2% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | market new lows, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
