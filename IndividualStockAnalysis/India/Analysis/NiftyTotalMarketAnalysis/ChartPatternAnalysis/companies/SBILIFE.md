# SBILIFE — SBI Life Insurance Company Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 12 sessions; pivot ₹1,915.50 is 5.7% above the last close ₹1,813.00 (the same base also meets the flat base rules).** Does not qualify — fails clear uptrend, prior uptrend, second length, market new lows, consolidation, rs recovery, rs outperform.

![weekly chart with the general market](../charts/SBILIFE.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock -9.6%, Nifty 500 +2.9%, Nifty 100 +1.6%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2017-10-03 (9.2 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.80x the average day of the 10 weeks before them — about the same — week by week 0.87x → 0.79x → 0.68x (falling), while the price went -2.3%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,369,355 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 1,188,195 | 0.87x | -1.7% |
| 2026-12-11 | 5 | 1,078,679 | 0.79x | -2.1% |
| 2026-12-15 (in progress) | 2 | 932,743 | 0.68x | +1.5% |
| **The 3 weeks** | 12 | 1,099,988 | **0.80x** | **-2.3%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,813.00 | ₹2,132.00 | ₹1,607.70 | 15.0% | ₹1,761.73 | ₹1,774.88 | 1,257,454 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-12 | ₹1,819.50 |
| top +5% | 2026-11-30 | ₹1,887.00 |
| 2nd base low | 2026-12-09 | ₹1,762.00 |
| Pivot | 2026-12-01 | ₹1,915.50 |
| Last close | 2026-12-15 | ₹1,813.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-08-03): the left peak is 10.2% under the year's high ₹2,132.00 (2026-02-23) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-08-03): up 12.6% from ₹1,700.40 (2026-06-12) to ₹1,915.00 (2026-08-03) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 2.8%; the stock's usual weekly range 4.6%); ranges 5.1%, 4.5%, 2.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-15) traded 42.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-11-12 over ₹1,791.40 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +5.3% over that pivot, to ₹1,887.00 on 2026-11-30 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹1,762.00 is 1.6% under the first base's pivot ₹1,791.40 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 12 sessions (2.4 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 6.6% down from the top, 0.3 months from the start (2026-11-30) to the low (2026-12-09) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 2.4 weeks, 2026-11-30 to 2026-12-15 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-12-11), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 97 then 99 (first third = 100); -1.2% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 17.2% over 26 weeks (2026-03-13 → 2026-09-11) and has improved for 14 weeks since; still 15.9% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +3.0%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -0.3% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-08-03 | Breakout on 2026-11-12 over the pivot ₹1,791.40 on volume +64.6% vs normal; last close ₹1,813.00, +1.2% from the pivot | no | clear uptrend, prior uptrend, rs recovery, rs outperform |
| Base on top of base | 2026-05-25 | Breakout on 2026-08-03 over the pivot ₹1,910.00 on volume -16.3% vs normal; last close ₹1,813.00, -5.1% from the pivot | no | on top, market new lows, breakout volume, rs recovery, rs outperform |
| Base on top of base | 2026-07-15 | Breakout on 2026-07-29 over the pivot ₹1,893.50 on volume +33.6% vs normal; last close ₹1,813.00, -4.3% from the pivot | no | clear uptrend, prior uptrend, second length, market new lows, breakout volume, consolidation, rs recovery, rs outperform |
| Cup with handle | 2026-05-26 | Breakout on 2026-07-07 over the pivot ₹1,820.00 on volume +51.7% vs normal; last close ₹1,813.00, -0.4% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length, upper half, above 10wk, no wedge, rs in base, rs recovery, rs outperform |
| Double bottom | 2026-04-16 | Breakout on 2026-07-07 over the pivot ₹1,820.00 on volume +51.7% vs normal; last close ₹1,813.00, -0.4% from the pivot (another base of the same kind, from 2026-05-26, broke out the same day) | no | vs market, base length, upper half, above 10wk, no wedge, rs in base, rs recovery, rs outperform |
| Cup with handle | 2026-04-16 | Breakout on 2026-05-25 over the pivot ₹1,895.00 on volume -68.1% vs normal; last close ₹1,813.00, -4.3% from the pivot — since fallen below the base's last low | no | depth, vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge, breakout volume, rs outperform |
| Double bottom | 2026-02-23 | Breakout on 2026-05-25 over the pivot ₹1,895.00 on volume -68.1% vs normal; last close ₹1,813.00, -4.3% from the pivot — since fallen below the base's last low | no | second bottom, shakeout, upper half, above 10wk, no wedge, breakout volume, rs in base, rs outperform |
| Base on top of base | 2025-11-20 | Breakout on 2026-01-06 over the pivot ₹2,094.90 on volume -19.2% vs normal; last close ₹1,813.00, -13.5% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | market new lows, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
