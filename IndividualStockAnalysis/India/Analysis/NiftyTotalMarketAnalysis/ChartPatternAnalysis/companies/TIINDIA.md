# TIINDIA — Tube Investments of India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 23 sessions; pivot ₹2,349.00 is 9.3% above the last close ₹2,149.40.** Does not qualify — fails clear uptrend, prior uptrend, flat length, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/TIINDIA.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock -19.1%, Nifty 500 +2.9%, Nifty Midcap 150 +4.2%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2017-11-02 (9.1 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.42x the average day of the 10 weeks before them — lighter — week by week 0.46x → 0.43x → 0.34x (falling), while the price went -4.2%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (614,351 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 279,701 | 0.46x | +0.5% |
| 2026-12-11 | 5 | 261,949 | 0.43x | -4.9% |
| 2026-12-15 (in progress) | 2 | 206,492 | 0.34x | +0.3% |
| **The 3 weeks** | 12 | 260,103 | **0.42x** | **-4.2%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,149.40 | ₹3,335.20 | ₹2,005.20 | 35.5% | ₹2,184.61 | ₹2,604.67 | 592,952 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹2,349.00 | 2026-11-12 | ₹2,349.00 |
| low −10% | 2026-12-15 | ₹2,117.00 |
| Pivot | 2026-11-12 | ₹2,349.00 |
| Last close | 2026-12-15 | ₹2,149.40 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 29.6% under the year's high ₹3,335.20 (2026-06-24) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 17.1% from ₹2,005.20 (2026-10-23) to ₹2,349.00 (2026-11-12) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 4.2%; the stock's usual weekly range 7.0%); ranges 10.1%, 4.3%, 3.6%, 5.6%, 6.5%, 2.6% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-15) traded 23.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 23 sessions (4.6 weeks) from 2026-11-12 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 9.9% from the base's high ₹2,349.00 to its low ₹2,117.00 (2026-12-15) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 9.9% deep | ✅ pass |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -3.0% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -23.5% from the double bottom pivot ₹3,070.70 (breakout 2026-05-27) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 9.9% down from the top, 1.1 months from the start (2026-11-12) to the low (2026-12-15) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.6 weeks, 2026-11-12 to 2026-12-15 — a square box (4–7 weeks, 9.9% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-11-13, 2026-12-11), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 100 then 94 (first third = 100); -6.6% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 37.7% over 25 weeks (2026-06-19 → 2026-12-11) and has improved for 1 weeks since; still 37.4% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -33.4%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -4.1% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-05-27 | Breakout on 2026-06-16 over the pivot ₹3,258.90 on volume -24.5% vs normal; last close ₹2,149.40, -34.0% from the pivot — since fallen below the base's last low | no | clear uptrend, second length, market new lows, breakout volume, consolidation |
| Double bottom | 2026-04-23 | Breakout on 2026-05-27 over the pivot ₹3,070.70 on volume +62.5% vs normal; last close ₹2,149.40, -30.0% from the pivot | no | clear uptrend, vs market, base length, second bottom |
| Base on top of base | 2026-04-23 | Breakout on 2026-05-27 over the pivot ₹3,153.00 on volume +62.5% vs normal; last close ₹2,149.40, -31.8% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, market new lows |
| Base on top of base | 2026-03-02 | Breakout on 2026-04-20 over the pivot ₹2,850.00 on volume +15.8% vs normal; last close ₹2,149.40, -24.6% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, on top, breakout volume, consolidation, rs recovery, rs outperform |
| Cup with handle | 2026-03-02 | Breakout on 2026-04-08 over the pivot ₹2,698.60 on volume -43.4% vs normal; last close ₹2,149.40, -20.4% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, breakout volume, consolidation, rs recovery, rs outperform |
| Flat base | 2026-02-04 | Breakout on 2026-02-26 over the pivot ₹2,657.90 on volume +104.2% vs normal; last close ₹2,149.40, -19.1% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, flat length, consolidation, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
