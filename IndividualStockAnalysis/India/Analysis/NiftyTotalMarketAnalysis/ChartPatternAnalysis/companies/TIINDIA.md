# TIINDIA — Tube Investments of India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 18 sessions; pivot ₹2,349.00 is 3.3% above the last close ₹2,274.30.** Does not qualify — fails clear uptrend, prior uptrend, flat length, consolidation, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/TIINDIA.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock -18.6%, Nifty 500 +2.0%, Nifty Midcap 150 +2.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2017-11-02 (9.1 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.68x the average day of the 10 weeks before them — lighter — week by week 1.07x → 0.48x → 0.39x (falling), while the price went +2.1%: **rising on lighter volume**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (580,803 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 622,774 | 1.07x | +0.7% |
| 2026-12-04 | 5 | 279,701 | 0.48x | +0.5% |
| 2026-12-08 (in progress) | 2 | 227,390 | 0.39x | +0.9% |
| **The 3 weeks** | 11 | 394,944 | **0.68x** | **+2.1%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,274.30 | ₹3,335.20 | ₹2,005.20 | 31.8% | ₹2,204.19 | ₹2,637.81 | 606,645 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹2,349.00 | 2026-11-12 | ₹2,349.00 |
| low −7% | 2026-11-19 | ₹2,181.10 |
| Pivot | 2026-11-12 | ₹2,349.00 |
| Last close | 2026-12-08 | ₹2,274.30 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 29.6% under the year's high ₹3,335.20 (2026-06-24) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 17.1% from ₹2,005.20 (2026-10-23) to ₹2,349.00 (2026-11-12) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 5 (range ≤ 4.2%; the stock's usual weekly range 7.0%); ranges 10.1%, 4.3%, 3.6%, 5.6%, 2.6% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-08) traded 24.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 18 sessions (3.6 weeks) from 2026-11-12 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 7.1% from the base's high ₹2,349.00 to its low ₹2,181.10 (2026-11-19) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 7.1% deep | ✅ pass |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +1.2% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -23.5% from the double bottom pivot ₹3,070.70 (breakout 2026-05-27) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 7.1% down from the top, 0.2 months from the start (2026-11-12) to the low (2026-11-19) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.6 weeks, 2026-11-12 to 2026-12-08 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-13), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 100 then 100 (first third = 100); -1.5% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 34.8% over 22 weeks (2026-06-19 → 2026-11-20) and has improved for 3 weeks since; still 34.0% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock -25.6%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -3.3% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-05-27 | Breakout on 2026-06-16 over the pivot ₹3,258.90 on volume -24.5% vs normal; last close ₹2,274.30, -30.2% from the pivot — since fallen below the base's last low | no | clear uptrend, second length, market new lows, breakout volume, consolidation |
| Double bottom | 2026-04-23 | Breakout on 2026-05-27 over the pivot ₹3,070.70 on volume +62.5% vs normal; last close ₹2,274.30, -25.9% from the pivot | no | clear uptrend, vs market, base length, second bottom |
| Base on top of base | 2026-04-23 | Breakout on 2026-05-27 over the pivot ₹3,153.00 on volume +62.5% vs normal; last close ₹2,274.30, -27.9% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, market new lows |
| Base on top of base | 2026-03-02 | Breakout on 2026-04-20 over the pivot ₹2,850.00 on volume +15.8% vs normal; last close ₹2,274.30, -20.2% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, on top, breakout volume, consolidation, rs recovery, rs outperform |
| Cup with handle | 2026-03-02 | Breakout on 2026-04-08 over the pivot ₹2,698.60 on volume -43.4% vs normal; last close ₹2,274.30, -15.7% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, breakout volume, consolidation, rs recovery, rs outperform |
| Flat base | 2026-02-04 | Breakout on 2026-02-26 over the pivot ₹2,657.90 on volume +104.2% vs normal; last close ₹2,274.30, -14.4% from the pivot | no | clear uptrend, prior uptrend, flat length, consolidation, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
