# AEGISVOPAK — Aegis Vopak Terminals Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-09-21 over the pivot ₹317.00 on volume +75.4% vs normal; last close ₹313.40, -1.1% from the pivot.** Does not qualify — fails clear uptrend, flat depth.

**§11:** -1.1% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/AEGISVOPAK.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +30.8%, Nifty 500 +2.9%, Nifty Smallcap 250 +10.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2025-06-02 (1.5 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"). It made its 52-week low ₹158.00 on 2026-03-30, with the Nifty 500 in a correction, and is +98.4% off it, above a rising 10-week average: a newcomer bouncing back (§12).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.89x the average day of the 10 weeks before them — about the same — week by week 0.94x → 0.93x → 0.67x (falling), while the price went +10.2%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,030,968 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 968,127 | 0.94x | +5.9% |
| 2026-12-11 | 5 | 955,786 | 0.93x | +3.6% |
| 2026-12-15 (in progress) | 2 | 692,206 | 0.67x | +0.4% |
| **The 3 weeks** | 12 | 916,998 | **0.89x** | **+10.2%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹313.40 | ₹320.95 | ₹158.00 | 2.4% | ₹279.20 | ₹270.69 | 850,867 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −19% | 2026-08-27 | ₹258.30 |
| base high ₹317.00 | 2026-09-18 | ₹317.00 |
| Pivot | 2026-09-18 | ₹317.00 |
| Breakout | 2026-09-21 | ₹318.30 |
| Last close | 2026-12-15 | ₹313.40 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 97.1% from ₹158.00 (2026-03-30) to ₹311.49 (2026-07-13) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 5.8%; the stock's usual weekly range 9.7%); ranges 8.2%, 6.2%, 9.1%, 13.4%, 7.2%, 8.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-08-28) traded 34.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-09-18); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 49 sessions (9.8 weeks) from 2026-07-13 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 18.5% from the base's high ₹317.00 to its low ₹258.30 (2026-08-27) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 18.5% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +0.8% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +45.8% from the double bottom pivot ₹213.70 (breakout 2026-06-12) to the base's start | ✅ pass |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +75.4% against the 50-day average on 2026-09-21 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹318.30, +0.4% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 17.1% down from the top, 1.5 months from the start (2026-07-13) to the low (2026-08-27) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 9.8 weeks, 2026-07-13 to 2026-09-18 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-07-17, 2026-08-14), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 95 then 106 (first third = 100); +18.6% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 0.0% under its 52-week high (2026-09-18) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-09-18: the stock +66.7%, the Nifty 500 +6.2% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +14.6% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-07-13 | Breakout on 2026-09-17 over the pivot ₹306.55 on volume +268.4% vs normal; last close ₹313.40, +2.2% from the pivot | no | clear uptrend, vs market, base length |
| Double bottom | 2026-08-04 | Breakout on 2026-09-02 over the pivot ₹282.80 on volume +61.1% vs normal; last close ₹313.40, +10.8% from the pivot | no | clear uptrend, vs market, base length, consolidation, rs in base |
| Base on top of base | 2026-06-18 | Breakout on 2026-07-03 over the pivot ₹249.43 on volume +633.4% vs normal; last close ₹313.40, +25.6% from the pivot | no | clear uptrend, second length, market new lows, consolidation, rs recovery, rs outperform |
| Cup with handle | 2026-02-25 | Breakout on 2026-06-15 over the pivot ₹221.00 on volume +155.3% vs normal; last close ₹313.40, +41.8% from the pivot | no | clear uptrend, prior uptrend, vs market, rounded, upper half, above 10wk, handle drop, rs recovery, rs outperform |
| Flat base | 2026-05-07 | Breakout on 2026-06-15 over the pivot ₹221.00 on volume +155.3% vs normal; last close ₹313.40, +41.8% from the pivot | no | clear uptrend, flat depth, rs recovery, rs outperform |
| Double bottom | 2026-05-07 | Breakout on 2026-06-12 over the pivot ₹213.70 on volume +357.6% vs normal; last close ₹313.40, +46.7% from the pivot | no | clear uptrend, vs market, base length, second bottom, consolidation, rs in base, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
