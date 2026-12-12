# KALYANKJIL — Kalyan Jewellers India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 16 sessions; pivot ₹729.35 is 3.3% above the last close ₹705.90.** Does not qualify — fails flat length, flat depth, consolidation.

![weekly chart with the general market](../charts/KALYANKJIL.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +40.8%, Nifty 500 +2.0%, Nifty Midcap 150 +2.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2021-03-26 (5.7 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings). It made its 52-week low ₹327.05 on 2026-06-11, with the Nifty 500 in a correction, and is +115.8% off it, above a rising 10-week average: a newcomer bouncing back (§12).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.14x the average day of the 10 weeks before them — about the same — week by week 1.13x → 1.14x → 1.13x (mixed), while the price went +10.5%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (10,793,775 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 12,228,648 | 1.13x | +3.3% |
| 2026-12-04 | 5 | 12,331,447 | 1.14x | +2.7% |
| 2026-12-08 (in progress) | 2 | 12,195,752 | 1.13x | +4.2% |
| **The 3 weeks** | 11 | 12,269,394 | **1.14x** | **+10.5%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹705.90 | ₹729.35 | ₹327.05 | 3.2% | ₹609.26 | ₹540.46 | 11,985,167 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹729.35 | 2026-11-16 | ₹729.35 |
| low −15% | 2026-11-20 | ₹617.00 |
| Pivot | 2026-11-16 | ₹729.35 |
| Last close | 2026-12-08 | ₹705.90 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 123.0% from ₹327.05 (2026-06-11) to ₹729.35 (2026-11-16) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 4.4%; the stock's usual weekly range 7.4%); ranges 17.6%, 7.1%, 9.7%, 5.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 87.6% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-11-20) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 16 sessions (3.2 weeks) from 2026-11-16 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 15.4% from the base's high ₹729.35 to its low ₹617.00 (2026-11-20) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 15.4% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +4.8% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +61.1% from the double bottom pivot ₹452.60 (breakout 2026-07-10) to the base's start | ✅ pass |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 15.4% down from the top, 0.1 months from the start (2026-11-16) to the low (2026-11-20) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.2 weeks, 2026-11-16 to 2026-12-08 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-20), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 104 then 108 (first third = 100); +9.6% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 1.0% under its 52-week high (2026-11-13) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +99.3%, the Nifty 500 +9.5% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +27.8% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-01-07 | Breakout on 2026-07-10 over the pivot ₹452.60 on volume +840.6% vs normal; last close ₹705.90, +56.0% from the pivot | no | clear uptrend, vs market, middle, rs recovery, rs outperform |
| Flat base | 2026-02-10 | Breakout on 2026-04-08 over the pivot ₹445.00 on volume +46.1% vs normal; last close ₹705.90, +58.6% from the pivot | no | clear uptrend, prior uptrend, flat depth, sideways, rs recovery, rs outperform |
| Double bottom | 2025-11-04 | Breakout on 2026-01-07 over the pivot ₹516.00 on volume +652.4% vs normal; last close ₹705.90, +36.8% from the pivot | no | clear uptrend, vs market, base length, second bottom, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
