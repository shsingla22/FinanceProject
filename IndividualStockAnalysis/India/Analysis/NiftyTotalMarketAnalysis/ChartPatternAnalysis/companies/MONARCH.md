# MONARCH — MONARCH NETWORTH CAP LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 32 sessions; pivot ₹366.00 is 16.4% above the last close ₹314.55.** Does not qualify — fails clear uptrend, flat depth, sideways, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/MONARCH.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,066). It ranks 1,066 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +4.8%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2022-01-06 (4.9 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.10x the average day of the 10 weeks before them — about the same — week by week 1.08x → 1.17x → 0.99x (mixed), while the price went -6.1%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (70,347 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 76,303 | 1.08x | -0.6% |
| 2026-12-11 | 5 | 82,377 | 1.17x | -6.3% |
| 2026-12-15 (in progress) | 2 | 69,472 | 0.99x | +0.8% |
| **The 3 weeks** | 12 | 77,695 | **1.10x** | **-6.1%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹314.55 | ₹406.95 | ₹235.45 | 22.7% | ₹335.00 | ₹352.39 | 71,852 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹366.00 | 2026-10-30 | ₹366.00 |
| low −16% | 2026-12-11 | ₹307.65 |
| Pivot | 2026-10-30 | ₹366.00 |
| Last close | 2026-12-15 | ₹314.55 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 10.1% under the year's high ₹406.95 (2026-08-14) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 55.4% from ₹235.45 (2026-03-30) to ₹366.00 (2026-10-30) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 4.1%; the stock's usual weekly range 6.8%); ranges 5.3%, 4.3%, 3.5%, 5.6%, 10.3%, 3.9% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-15) traded 40.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 32 sessions (6.4 weeks) from 2026-10-30 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 15.9% from the base's high ₹366.00 to its low ₹307.65 (2026-12-11) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 15.9% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -11.2% across the base | ❌ **fail** |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 15.9% down from the top, 1.4 months from the start (2026-10-30) to the low (2026-12-11) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 6.4 weeks, 2026-10-30 to 2026-12-15 — a flat base of 5+ weeks | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-10-30, 2026-12-11), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 92 then 85 (first third = 100); -19.1% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 22.6% over 19 weeks (2026-07-31 → 2026-12-11) and has improved for 1 weeks since; still 21.8% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -7.0%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -12.2% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-05-27 | Breakout on 2026-07-27 over the pivot ₹370.95 on volume +3298.9% vs normal; last close ₹314.55, -15.2% from the pivot — since fallen below the base's last low | no | clear uptrend |
| Ascending base | 2026-03-25 | Breakout on 2026-06-19 over the pivot ₹348.80 on volume +131.0% vs normal; last close ₹314.55, -9.8% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, three pullbacks, market pullbacks, rs recovery |
| Base on top of base | 2026-04-08 | Breakout on 2026-05-07 over the pivot ₹313.75 on volume +1.6% vs normal; last close ₹314.55, +0.3% from the pivot | no | clear uptrend, prior uptrend, second length, market new lows, breakout volume, consolidation, rs recovery |
| Double bottom | 2026-01-02 | Breakout on 2026-04-07 over the pivot ₹281.30 on volume -7.7% vs normal; last close ₹314.55, +11.8% from the pivot | no | clear uptrend, prior uptrend, breakout volume, heavy selling, rs recovery, rs outperform |
| Cup with handle | 2025-11-18 | Breakout on 2026-01-01 over the pivot ₹313.80 on volume -36.9% vs normal; last close ₹314.55, +0.2% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, base length, upper half, above 10wk, breakout volume, rs recovery, rs outperform |
| Double bottom | 2025-11-18 | Breakout on 2026-01-01 over the pivot ₹313.80 on volume -36.9% vs normal; last close ₹314.55, +0.2% from the pivot (another base of the same kind, from 2025-09-16, broke out the same day) | no | clear uptrend, prior uptrend, depth, vs market, base length, second bottom, breakout volume, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
