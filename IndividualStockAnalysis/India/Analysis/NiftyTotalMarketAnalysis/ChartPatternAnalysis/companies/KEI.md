# KEI — KEI Industries Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 21 sessions; pivot ₹4,214.00 is 11.9% above the last close ₹3,765.00.** Does not qualify — fails clear uptrend, prior uptrend, flat length, rs recovery, rs outperform.

![weekly chart with the general market](../charts/KEI.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock -9.6%, Nifty 500 +1.6%, Nifty Midcap 150 +2.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2006-03-23 (20.7 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.24x the average day of the 10 weeks before them — about the same — week by week 1.40x → 1.22x → 1.13x (falling), while the price went -1.6%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (472,440 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 659,393 | 1.40x | -1.9% |
| 2026-12-04 | 5 | 578,246 | 1.22x | -1.8% |
| 2026-12-11 | 5 | 533,233 | 1.13x | +2.2% |
| **The 3 weeks** | 14 | 585,355 | **1.24x** | **-1.6%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹3,765.00 | ₹5,899.00 | ₹3,626.00 | 36.2% | ₹3,964.43 | ₹4,754.03 | 526,802 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹4,214.00 | 2026-11-12 | ₹4,214.00 |
| low −14% | 2026-12-07 | ₹3,626.00 |
| Pivot | 2026-11-12 | ₹4,214.00 |
| Last close | 2026-12-11 | ₹3,765.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 28.6% under the year's high ₹5,899.00 (2026-08-18) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 14.9% from ₹3,666.10 (2026-10-23) to ₹4,214.00 (2026-11-12) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 5 (range ≤ 4.0%; the stock's usual weekly range 6.7%); ranges 5.7%, 11.4%, 5.9%, 5.7%, 9.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-20) traded 101.9% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 21 sessions (4.2 weeks) from 2026-11-12 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 14.0% from the base's high ₹4,214.00 to its low ₹3,626.00 (2026-12-07) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 14.0% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -5.8% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -19.5% from the double bottom pivot ₹5,233.00 (breakout 2026-08-04) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 14.0% down from the top, 0.8 months from the start (2026-11-12) to the low (2026-12-07) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.2 weeks, 2026-11-12 to 2026-12-11 — a square box (4–7 weeks, 14.0% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-20), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 94 then 94 (first third = 100); -8.7% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 37.1% over 24 weeks (2026-06-19 → 2026-12-04) and has improved for 1 weeks since; still 36.1% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-11: the stock -27.3%, the Nifty 500 +9.6% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -9.7% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-06-23 | Breakout on 2026-08-12 over the pivot ₹5,708.00 on volume +8.5% vs normal; last close ₹3,765.00, -34.0% from the pivot — since fallen below the base's last low | no | flat depth, breakout volume |
| Double bottom | 2026-06-23 | Breakout on 2026-08-04 over the pivot ₹5,233.00 on volume +1069.1% vs normal; last close ₹3,765.00, -28.1% from the pivot | no | vs market, base length, consolidation |
| Base on top of base | 2026-03-02 | Breakout on 2026-05-27 over the pivot ₹5,345.00 on volume -28.8% vs normal; last close ₹3,765.00, -29.6% from the pivot — since fallen below the base's last low | no | on top, breakout volume |
| Base on top of base | 2026-01-02 | Breakout on 2026-02-09 over the pivot ₹4,587.30 on volume -22.0% vs normal; last close ₹3,765.00, -17.9% from the pivot (the same base also meets the flat base rules) | no | on top, breakout volume, consolidation |
| Flat base | 2025-10-15 | Breakout on 2026-01-01 over the pivot ₹4,480.70 on volume -12.3% vs normal; last close ₹3,765.00, -16.0% from the pivot — since fallen below the base's last low | no | breakout volume |
| Cup with handle | 2025-10-15 | Breakout on 2025-12-19 over the pivot ₹4,206.00 on volume +63.4% vs normal; last close ₹3,765.00, -10.5% from the pivot — since fallen below the base's last low | no | vs market, rounded, base length, upper half, above 10wk |
| Double bottom | 2025-10-15 | Breakout on 2025-12-19 over the pivot ₹4,206.00 on volume +63.4% vs normal; last close ₹3,765.00, -10.5% from the pivot | no | vs market, base length, second bottom |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
