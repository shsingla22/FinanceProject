# SAMMAANCAP — Sammaan Capital Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 16 sessions; pivot ₹142.00 is 19.2% above the last close ₹119.11.** Does not qualify — fails clear uptrend, prior uptrend, flat length, flat depth, sideways, consolidation, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/SAMMAANCAP.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -20.6%, Nifty 500 +2.0%, Nifty Smallcap 250 +8.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2013-07-23 (13.4 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.84x the average day of the 10 weeks before them — about the same — week by week 0.61x → 1.14x → 0.55x (mixed), while the price went -4.7%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (6,105,625 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 3,711,014 | 0.61x | -2.3% |
| 2026-12-04 | 5 | 6,962,906 | 1.14x | +0.4% |
| 2026-12-08 (in progress) | 2 | 3,339,080 | 0.55x | -2.8% |
| **The 3 weeks** | 11 | 5,121,522 | **0.84x** | **-4.7%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹119.11 | ₹192.34 | ₹111.42 | 38.1% | ₹125.20 | ₹148.57 | 6,186,911 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹142.00 | 2026-11-16 | ₹142.00 |
| low −18% | 2026-12-02 | ₹115.78 |
| Pivot | 2026-11-16 | ₹142.00 |
| Last close | 2026-12-08 | ₹119.11 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 26.2% under the year's high ₹192.34 (2026-06-05) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 27.4% from ₹111.42 (2026-10-26) to ₹142.00 (2026-11-16) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 4 (range ≤ 5.0%; the stock's usual weekly range 8.3%); ranges 14.2%, 4.8%, 7.4%, 4.3% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-08) traded 28.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 16 sessions (3.2 weeks) from 2026-11-16 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 18.5% from the base's high ₹142.00 to its low ₹115.78 (2026-12-02) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 18.5% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -12.0% across the base | ❌ **fail** |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -7.2% from the double bottom pivot ₹153.00 (breakout 2026-05-21) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 18.5% down from the top, 0.5 months from the start (2026-11-16) to the low (2026-12-02) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.2 weeks, 2026-11-16 to 2026-12-08 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-27), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 99 then 95 (first third = 100); -5.4% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 40.2% over 27 weeks (2026-06-05 → 2026-12-08) and has improved for 0 weeks since; still 40.2% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock -32.6%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -8.0% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2025-11-03 | Breakout on 2026-05-25 over the pivot ₹162.00 on volume +129.1% vs normal; last close ₹119.11, -26.5% from the pivot | no | base length, second bottom, middle, rs outperform |
| Base on top of base | 2026-03-30 | Breakout on 2026-05-22 over the pivot ₹158.60 on volume +132.7% vs normal; last close ₹119.11, -24.9% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, market new lows, rs outperform |
| Double bottom | 2026-04-16 | Breakout on 2026-05-21 over the pivot ₹153.00 on volume +636.4% vs normal; last close ₹119.11, -22.2% from the pivot | no | clear uptrend, vs market, base length, rs in base, rs outperform |
| Double bottom | 2026-02-25 | Breakout on 2026-03-30 over the pivot ₹149.20 on volume +101.1% vs normal; last close ₹119.11, -20.2% from the pivot | no | clear uptrend, base length, second bottom, consolidation |
| Flat base | 2026-01-05 | Breakout on 2026-02-20 over the pivot ₹152.38 on volume +24.5% vs normal; last close ₹119.11, -21.8% from the pivot — since fallen below the base's last low | no | clear uptrend, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
