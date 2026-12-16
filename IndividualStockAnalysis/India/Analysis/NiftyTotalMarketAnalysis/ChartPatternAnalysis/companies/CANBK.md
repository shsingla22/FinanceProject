# CANBK — Canara Bank

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 17 sessions; pivot ₹140.30 is 8.1% above the last close ₹129.74 (the same base also meets the flat base rules).** Does not qualify — fails clear uptrend, prior uptrend, second length, market new lows, consolidation, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/CANBK.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock -11.3%, Nifty 500 +2.9%, Nifty 100 +1.6%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2002-12-23 (24.0 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.24x the average day of the 10 weeks before them — about the same — week by week 1.22x → 1.34x → 1.01x (mixed), while the price went -1.0%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (24,483,856 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 29,982,627 | 1.22x | +0.3% |
| 2026-12-11 | 5 | 32,854,401 | 1.34x | +3.4% |
| 2026-12-15 (in progress) | 2 | 24,623,924 | 1.01x | -4.6% |
| **The 3 weeks** | 12 | 30,286,082 | **1.24x** | **-1.0%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹129.74 | ₹162.89 | ₹114.63 | 20.3% | ₹127.33 | ₹127.45 | 27,979,822 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-09 | ₹128.10 |
| top +11% | 2026-11-20 | ₹140.00 |
| 2nd base low | 2026-12-04 | ₹126.30 |
| Pivot | 2026-11-23 | ₹140.30 |
| Last close | 2026-12-15 | ₹129.74 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-10-14): the left peak is 22.4% under the year's high ₹162.89 (2026-02-26) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-10-14): up 8.5% from ₹116.51 (2026-10-01) to ₹126.47 (2026-10-14) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 5 (range ≤ 3.4%; the stock's usual weekly range 5.7%); ranges 6.4%, 7.2%, 6.4%, 6.2%, 3.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-15) traded 38.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-13, 2026-11-20); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-11-09 over ₹126.47 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +10.7% over that pivot, to ₹140.00 on 2026-11-20 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹126.30 is 0.1% under the first base's pivot ₹126.47 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 17 sessions (3.4 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 9.8% down from the top, 0.5 months from the start (2026-11-20) to the low (2026-12-04) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.4 weeks, 2026-11-20 to 2026-12-15 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-12-04), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 99 then 95 (first third = 100); -7.0% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 22.8% over 36 weeks (2026-02-27 → 2026-11-08) and has improved for 6 weeks since; still 21.1% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -1.9%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +2.3% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-08-07 | Breakout on 2026-11-17 over the pivot ₹133.89 on volume +176.4% vs normal; last close ₹129.74, -3.1% from the pivot | no | clear uptrend, on top, rs recovery, rs outperform |
| Base on top of base | 2026-10-14 | Breakout on 2026-11-09 over the pivot ₹126.47 on volume +114.5% vs normal; last close ₹129.74, +2.6% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, second length, market new lows, consolidation, rs recovery, rs outperform |
| Double bottom | 2026-08-12 | Breakout on 2026-10-14 over the pivot ₹120.96 on volume +283.3% vs normal; last close ₹129.74, +7.3% from the pivot | no | clear uptrend, prior uptrend, base length, second bottom, shakeout, upper half, above 10wk, no wedge, rs in base, rs recovery, rs outperform |
| Cup with handle | 2026-06-10 | Breakout on 2026-08-06 over the pivot ₹131.48 on volume -23.0% vs normal; last close ₹129.74, -1.3% from the pivot | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, breakout volume, rs in base, rs recovery, rs outperform |
| Double bottom | 2026-06-10 | Breakout on 2026-08-06 over the pivot ₹131.48 on volume -23.0% vs normal; last close ₹129.74, -1.3% from the pivot | no | clear uptrend, vs market, base length, second bottom, breakout volume, rs in base, rs recovery, rs outperform |
| Cup with handle | 2026-04-22 | Breakout on 2026-06-05 over the pivot ₹135.50 on volume +94.2% vs normal; last close ₹129.74, -4.3% from the pivot | no | vs market, base length, upper half, above 10wk, consolidation, rs recovery, rs outperform |
| Double bottom | 2026-04-22 | Breakout on 2026-06-05 over the pivot ₹135.50 on volume +94.2% vs normal; last close ₹129.74, -4.3% from the pivot | no | vs market, base length, second bottom, consolidation, rs recovery, rs outperform |
| Double bottom | 2026-01-29 | Breakout on 2026-02-25 over the pivot ₹157.50 on volume +69.6% vs normal; last close ₹129.74, -17.6% from the pivot | no | vs market, base length, second bottom |
| Flat base | 2025-12-02 | Breakout on 2025-12-31 over the pivot ₹154.50 on volume +16.6% vs normal; last close ₹129.74, -16.0% from the pivot — since fallen below the base's last low | no | flat length, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
