# MANYAVAR — Vedant Fashions Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 23 sessions; pivot ₹518.70 is 4.1% above the last close ₹498.50.** Does not qualify — fails clear uptrend, flat length, rs recovery.

![weekly chart with the general market](../charts/MANYAVAR.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -17.6%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2022-02-16 (4.8 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.75x the average day of the 10 weeks before them — about the same — week by week 0.48x → 1.03x → 0.59x (mixed), while the price went +7.4%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (230,911 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 111,695 | 0.48x | -1.8% |
| 2026-12-04 | 5 | 238,119 | 1.03x | +7.7% |
| 2026-12-08 (in progress) | 2 | 135,129 | 0.59x | +1.6% |
| **The 3 weeks** | 11 | 173,421 | **0.75x** | **+7.4%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹498.50 | ₹619.25 | ₹329.20 | 19.5% | ₹484.61 | ₹474.24 | 178,191 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹518.70 | 2026-11-05 | ₹518.70 |
| low −14% | 2026-11-25 | ₹447.00 |
| Pivot | 2026-11-05 | ₹518.70 |
| Last close | 2026-12-08 | ₹498.50 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 25.2% under the year's high ₹693.15 (2025-10-30) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 57.6% from ₹329.20 (2026-03-16) to ₹518.70 (2026-11-05) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 4.2%; the stock's usual weekly range 7.0%); ranges 11.1%, 6.9%, 5.5%, 5.0%, 7.8%, 3.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 61.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 23 sessions (4.6 weeks) from 2026-11-05 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 13.8% from the base's high ₹518.70 to its low ₹447.00 (2026-11-25) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 13.8% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -0.1% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +18.0% from the cup with handle pivot ₹439.50 (breakout 2026-08-04) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 13.8% down from the top, 0.7 months from the start (2026-11-05) to the low (2026-11-25) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.6 weeks, 2026-11-05 to 2026-12-08 — a square box (4–7 weeks, 13.8% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-20), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 94 then 101 (first third = 100); -0.2% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 25.6% over 12 weeks (2026-09-04 → 2026-11-27) and has improved for 2 weeks since; still 19.7% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +25.5%, the Nifty 500 +9.5% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -6.1% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-08-20 | Breakout on 2026-09-03 over the pivot ₹554.00 on volume -26.2% vs normal; last close ₹498.50, -10.0% from the pivot — since fallen below the base's last low | no | clear uptrend, short advance, second length, market new lows, breakout volume, consolidation, rs recovery |
| Cup with handle | 2026-05-11 | Breakout on 2026-08-04 over the pivot ₹439.50 on volume +12160.7% vs normal; last close ₹498.50, +13.4% from the pivot | no | clear uptrend, vs market, upper half, above 10wk, no wedge, rs recovery, rs outperform |
| Flat base | 2026-04-23 | Breakout on 2026-08-04 over the pivot ₹475.40 on volume +12160.7% vs normal; last close ₹498.50, +4.9% from the pivot | no | clear uptrend, flat depth, sideways, rs in base, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
