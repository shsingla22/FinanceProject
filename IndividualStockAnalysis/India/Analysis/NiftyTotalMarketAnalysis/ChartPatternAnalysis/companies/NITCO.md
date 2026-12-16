# NITCO — NITCO LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 24 sessions; pivot ₹84.60 is 16.8% above the last close ₹72.44.** Does not qualify — fails clear uptrend, vs market, base length, second bottom, consolidation, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/NITCO.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,160). It ranks 1,160 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -11.8%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2006-03-21 (20.7 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 6.55x the average day of the 10 weeks before them — heavier — week by week 0.38x → 14.72x → 1.57x (mixed), while the price went -11.4%: **selling — heavier volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (558,340 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 214,336 | 0.38x | -6.9% |
| 2026-12-11 | 5 | 8,216,270 | 14.72x | -1.5% |
| 2026-12-15 (in progress) | 2 | 874,538 | 1.57x | -3.5% |
| **The 3 weeks** | 12 | 3,658,508 | **6.55x** | **-11.4%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹72.44 | ₹119.40 | ₹64.00 | 39.3% | ₹77.93 | ₹91.46 | 1,265,419 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹92.04 | 2026-11-11 | ₹92.04 |
| 1st bottom | 2026-11-30 | ₹76.40 |
| middle of the W | 2026-12-10 | ₹84.60 |
| 2nd bottom -5.6% | 2026-12-15 | ₹72.12 |
| Pivot | 2026-12-10 | ₹84.60 |
| Last close | 2026-12-15 | ₹72.44 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 22.9% under the year's high ₹119.40 (2026-07-03) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 43.8% from ₹64.00 (2026-03-13) to ₹92.04 (2026-11-11) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 1 (range ≤ 6.8%; the stock's usual weekly range 11.4%); ranges 4.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-04) traded 13.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 21.6% from the peak ₹92.04 (2026-11-11) to the low ₹72.12 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 21.6% against the Nifty 500's 1.4% over the same weeks: 15.3x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 1.1 months, 2026-11-11 to 2026-12-15 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹72.12 (2026-12-15) is -5.6% against the first ₹76.40 (2026-11-30) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹84.60 (2026-12-10) is 8.1% below the peak ₹92.04 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹84.60 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 21.6% down from the top, 1.1 months from the start (2026-11-11) to the second bottom (2026-12-15) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.8 weeks, 2026-11-11 to 2026-12-15 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-12-11); 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-12-04), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 94 then 87 (first third = 100); -17.9% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 40.1% over 24 weeks (2026-07-03 → 2026-12-15) and has improved for 0 weeks since; still 40.1% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -24.4%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -16.9% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Ascending base | 2026-03-11 | Ascending base forming for 189 sessions; pivot ₹80.50 is 11.1% above the last close ₹72.44 | no | clear uptrend, prior uptrend, three pullbacks, market pullbacks, rs recovery, rs outperform |
| Flat base | 2026-05-11 | Breakout on 2026-06-19 over the pivot ₹110.93 on volume +343.2% vs normal; last close ₹72.44, -34.7% from the pivot — since fallen below the base's last low | no | clear uptrend, flat depth, rs recovery |
| Double bottom | 2026-05-11 | Breakout on 2026-06-18 over the pivot ₹102.50 on volume +1873.5% vs normal; last close ₹72.44, -29.3% from the pivot | no | clear uptrend, vs market, base length, consolidation, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
