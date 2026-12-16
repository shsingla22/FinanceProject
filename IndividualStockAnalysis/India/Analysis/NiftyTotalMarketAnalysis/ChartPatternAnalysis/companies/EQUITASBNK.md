# EQUITASBNK — Equitas Small Finance Bank Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 15 sessions; pivot ₹58.76 is 20.4% above the last close ₹48.79.** Does not qualify — fails clear uptrend, prior uptrend, flat length, flat depth, sideways, consolidation, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/EQUITASBNK.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -16.6%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2020-11-02 (6.1 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.98x the average day of the 10 weeks before them — about the same — week by week 1.24x → 0.91x → 0.52x (falling), while the price went -9.7%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (12,323,296 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 15,255,423 | 1.24x | -7.5% |
| 2026-12-11 | 5 | 11,222,763 | 0.91x | -1.1% |
| 2026-12-15 (in progress) | 2 | 6,399,583 | 0.52x | -1.3% |
| **The 3 weeks** | 12 | 12,099,175 | **0.98x** | **-9.7%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹48.79 | ₹83.90 | ₹47.30 | 41.9% | ₹56.29 | ₹68.22 | 14,049,402 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹58.76 | 2026-11-25 | ₹58.76 |
| low −20% | 2026-12-11 | ₹47.30 |
| Pivot | 2026-11-25 | ₹58.76 |
| Last close | 2026-12-15 | ₹48.79 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 30.0% under the year's high ₹83.90 (2026-07-15) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 24.2% from ₹47.32 (2026-10-30) to ₹58.76 (2026-11-25) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 4 (range ≤ 4.3%; the stock's usual weekly range 7.2%); ranges 9.3%, 11.8%, 6.5%, 3.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-15) traded 29.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 15 sessions (3.0 weeks) from 2026-11-25 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 19.5% from the base's high ₹58.76 to its low ₹47.30 (2026-12-11) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 19.5% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -15.0% across the base | ❌ **fail** |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -23.6% from the double bottom pivot ₹76.90 (breakout 2026-08-20) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 19.5% down from the top, 0.5 months from the start (2026-11-25) to the low (2026-12-11) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.0 weeks, 2026-11-25 to 2026-12-15 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-12-04), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 94 then 93 (first third = 100); -10.6% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 42.8% over 23 weeks (2026-07-10 → 2026-12-15) and has improved for 0 weeks since; still 42.8% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -37.8%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -15.2% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-07-15 | Breakout on 2026-08-20 over the pivot ₹76.90 on volume -6.3% vs normal; last close ₹48.79, -36.6% from the pivot — since fallen below the base's last low | no | vs market, base length, second bottom, shakeout, upper half, above 10wk, no wedge, breakout volume, rs in base |
| Base on top of base | 2026-06-15 | Breakout on 2026-07-10 over the pivot ₹80.14 on volume +83.9% vs normal; last close ₹48.79, -39.1% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | second length, market new lows, consolidation |
| Flat base | 2026-05-04 | Breakout on 2026-06-08 over the pivot ₹74.60 on volume +138.8% vs normal; last close ₹48.79, -34.6% from the pivot — since fallen below the base's last low | no | flat length |
| Cup with handle | 2025-07-01 | Breakout on 2026-01-05 over the pivot ₹66.62 on volume +155.1% vs normal; last close ₹48.79, -26.8% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, upper half, above 10wk, rs recovery, rs outperform |
| Flat base | 2025-11-24 | Breakout on 2026-01-05 over the pivot ₹66.62 on volume +155.1% vs normal; last close ₹48.79, -26.8% from the pivot — since fallen below the base's last low | no | clear uptrend, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
