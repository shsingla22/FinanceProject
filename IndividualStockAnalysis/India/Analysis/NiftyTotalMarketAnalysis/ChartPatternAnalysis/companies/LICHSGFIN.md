# LICHSGFIN — LIC Housing Finance Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 18 sessions; pivot ₹625.80 is 9.0% above the last close ₹574.00 (the same base also meets the ascending base and flat base rules).** Does not qualify — fails prior uptrend, second length, market new lows, consolidation, rs in base, rs outperform.

![weekly chart with the general market](../charts/LICHSGFIN.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +5.9%, Nifty 500 +1.6%, Nifty Smallcap 250 +9.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1998-07-29 (28.4 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.96x the average day of the 10 weeks before them — about the same — week by week 0.71x → 1.40x → 0.72x (mixed), while the price went -6.7%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (3,526,899 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 2,495,415 | 0.71x | -3.3% |
| 2026-12-04 | 5 | 4,949,445 | 1.40x | +1.6% |
| 2026-12-11 | 5 | 2,553,685 | 0.72x | -5.0% |
| **The 3 weeks** | 14 | 3,392,665 | **0.96x** | **-6.7%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹574.00 | ₹625.80 | ₹458.90 | 8.3% | ₹556.70 | ₹544.92 | 3,607,612 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-12 | ₹579.00 |
| top +10% | 2026-11-17 | ₹623.30 |
| 2nd base low | 2026-12-11 | ₹567.25 |
| Pivot | 2026-11-20 | ₹625.80 |
| Last close | 2026-12-11 | ₹574.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-09-04): the left peak is 3.1% under the year's high ₹598.20 (2026-05-11); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-09-04): up 26.3% from ₹458.90 (2026-03-23) to ₹579.40 (2026-09-04) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 3.2%; the stock's usual weekly range 5.4%); ranges 7.0%, 5.6%, 6.4%, 8.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-11) traded 69.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-20, 2026-12-04); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-11-12 over ₹568.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +9.7% over that pivot, to ₹623.30 on 2026-11-17 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹567.25 is 0.1% under the first base's pivot ₹568.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 18 sessions (3.6 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 9.0% down from the top, 0.8 months from the start (2026-11-17) to the low (2026-12-11) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.6 weeks, 2026-11-17 to 2026-12-11 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-12-11), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 100 then 94 (first third = 100); -7.2% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 7.2% under its 52-week high (2026-11-20) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-11: the stock +7.1%, the Nifty 500 +9.6% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +5.1% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-05-11 | Breakout on 2026-11-16 over the pivot ₹598.20 on volume +91.5% vs normal; last close ₹574.00, -4.0% from the pivot | no | clear uptrend, flat depth, three bottoms, rs outperform |
| Base on top of base | 2026-09-04 | Breakout on 2026-11-13 over the pivot ₹581.50 on volume -1.5% vs normal; last close ₹574.00, -1.3% from the pivot | no | clear uptrend, prior uptrend, on top, breakout volume, rs outperform |
| Double bottom | 2026-09-04 | Breakout on 2026-11-12 over the pivot ₹568.00 on volume -33.8% vs normal; last close ₹574.00, +1.1% from the pivot | no | prior uptrend, base length, breakout volume, rs in base, rs outperform |
| Cup with handle | 2026-06-15 | Breakout on 2026-09-03 over the pivot ₹543.40 on volume +185.6% vs normal; last close ₹574.00, +5.6% from the pivot | no | clear uptrend, prior uptrend, vs market, rounded, base length, shakeout, upper half, above 10wk, rs in base, rs recovery |
| Base on top of base | 2026-04-21 | Breakout on 2026-05-06 over the pivot ₹568.55 on volume +136.5% vs normal; last close ₹574.00, +1.0% from the pivot | no | clear uptrend, prior uptrend, second length, market new lows, consolidation, rs recovery, rs outperform |
| Base on top of base | 2026-01-02 | Breakout on 2026-04-21 over the pivot ₹551.40 on volume +218.7% vs normal; last close ₹574.00, +4.1% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, on top, rs recovery, rs outperform |
| Double bottom | 2026-01-05 | Breakout on 2026-02-25 over the pivot ₹541.00 on volume +39.4% vs normal; last close ₹574.00, +6.1% from the pivot | no | clear uptrend, prior uptrend, depth, base length, second bottom, breakout volume, rs recovery, rs outperform |
| Double bottom | 2025-09-19 | Breakout on 2025-12-24 over the pivot ₹538.90 on volume -53.3% vs normal; last close ₹574.00, +6.5% from the pivot | no | clear uptrend, prior uptrend, vs market, second bottom, upper half, above 10wk, breakout volume, rs in base, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
