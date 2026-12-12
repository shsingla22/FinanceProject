# AARTIIND — Aarti Industries Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 19 sessions; pivot ₹492.80 is 8.5% above the last close ₹454.40 (the same base also meets the flat base rules).** Does not qualify — fails second length, market new lows, consolidation, rs recovery, rs outperform.

![weekly chart with the general market](../charts/AARTIIND.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +20.5%, Nifty 500 +2.0%, Nifty Smallcap 250 +8.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1995-02-08 (31.8 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.85x the average day of the 10 weeks before them — about the same — week by week 0.75x → 0.93x → 0.83x (mixed), while the price went +1.1%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (748,638 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 562,819 | 0.75x | -2.5% |
| 2026-12-04 | 5 | 693,512 | 0.93x | +2.5% |
| 2026-12-08 (in progress) | 2 | 620,670 | 0.83x | +1.2% |
| **The 3 weeks** | 11 | 632,743 | **0.85x** | **+1.1%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹454.40 | ₹551.75 | ₹338.05 | 17.6% | ₹454.62 | ₹477.11 | 754,972 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-11 | ₹483.25 |
| top +6% | 2026-11-11 | ₹490.20 |
| 2nd base low | 2026-11-25 | ₹433.30 |
| Pivot | 2026-11-13 | ₹492.80 |
| Last close | 2026-12-08 | ₹454.40 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-10-16): the left peak is 7.9% under the year's high ₹551.75 (2026-08-25); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-10-16): up 50.4% from ₹338.05 (2026-01-21) to ₹508.35 (2026-10-16) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 4.2%; the stock's usual weekly range 7.1%); ranges 10.5%, 7.9%, 4.7%, 7.0%, 3.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-08) traded 47.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-11-11 over ₹464.50 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +5.5% over that pivot, to ₹490.20 on 2026-11-11 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹433.30 is 6.7% under the first base's pivot ₹464.50 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 19 sessions (3.8 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 11.6% down from the top, 0.5 months from the start (2026-11-11) to the low (2026-11-25) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.8 weeks, 2026-11-11 to 2026-12-08 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-13), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 95 then 96 (first third = 100); -7.9% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 20.3% over 13 weeks (2026-08-28 → 2026-11-27) and has improved for 2 weeks since; still 18.5% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +5.1%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -6.0% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-10-16 | Breakout on 2026-11-11 over the pivot ₹464.50 on volume +185.5% vs normal; last close ₹454.40, -2.2% from the pivot | no | vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge, consolidation, rs recovery, rs outperform |
| Base on top of base | 2026-05-04 | Breakout on 2026-08-12 over the pivot ₹523.10 on volume +291.0% vs normal; last close ₹454.40, -13.1% from the pivot (the same base also meets the flat base rules) (another base of the same kind, from 2026-07-16, broke out the same day) | no | clear uptrend, market new lows |
| Ascending base | 2026-05-27 | Breakout on 2026-08-12 over the pivot ₹510.90 on volume +291.0% vs normal; last close ₹454.40, -11.1% from the pivot — since fallen below the base's last low | no | three pullbacks, market pullbacks |
| Double bottom | 2026-05-04 | Breakout on 2026-07-16 over the pivot ₹501.40 on volume -17.7% vs normal; last close ₹454.40, -9.4% from the pivot | no | vs market, base length, breakout volume |
| Base on top of base | 2026-02-09 | Breakout on 2026-04-27 over the pivot ₹480.20 on volume +156.5% vs normal; last close ₹454.40, -5.4% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, short advance |
| Double bottom | 2026-02-10 | Breakout on 2026-04-22 over the pivot ₹456.75 on volume +46.7% vs normal; last close ₹454.40, -0.5% from the pivot | no | clear uptrend, base length, rs recovery |
| Double bottom | 2025-11-07 | Breakout on 2026-02-03 over the pivot ₹392.70 on volume +1909.7% vs normal; last close ₹454.40, +15.7% from the pivot | no | clear uptrend, prior uptrend, vs market, rs recovery, rs outperform |
| Flat base | 2025-09-12 | Breakout on 2026-02-03 over the pivot ₹419.50 on volume +1909.7% vs normal; last close ₹454.40, +8.3% from the pivot | no | clear uptrend, prior uptrend, flat depth, rs in base, rs recovery, rs outperform |
| Base on top of base | 2025-12-23 | Breakout on 2026-02-03 over the pivot ₹392.70 on volume +1909.7% vs normal; last close ₹454.40, +15.7% from the pivot | no | clear uptrend, prior uptrend, on top, rs recovery, rs outperform |
| Cup with handle | 2025-11-07 | Breakout on 2025-12-23 over the pivot ₹382.80 on volume +78.7% vs normal; last close ₹454.40, +18.7% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, shakeout, upper half, above 10wk, consolidation, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
