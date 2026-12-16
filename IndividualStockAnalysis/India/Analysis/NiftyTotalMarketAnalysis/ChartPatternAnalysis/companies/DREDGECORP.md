# DREDGECORP — DREDGING CORP OF INDIA

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 24 sessions; pivot ₹898.70 is 21.2% above the last close ₹741.50.** Does not qualify — fails clear uptrend, prior uptrend, vs market, base length, consolidation, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/DREDGECORP.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,053). It ranks 1,053 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -27.9%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2004-01-15 (22.9 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 3.60x the average day of the 10 weeks before them — heavier — week by week 6.83x → 1.13x → 1.69x (mixed), while the price went -4.4%: **selling — heavier volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (108,378 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 740,127 | 6.83x | +6.1% |
| 2026-12-11 | 5 | 122,161 | 1.13x | -2.3% |
| 2026-12-15 (in progress) | 2 | 183,544 | 1.69x | -7.8% |
| **The 3 weeks** | 12 | 389,877 | **3.60x** | **-4.4%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹741.50 | ₹1,286.00 | ₹740.00 | 42.3% | ₹820.87 | ₹982.23 | 179,627 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹947.00 | 2026-11-11 | ₹947.00 |
| 1st bottom | 2026-11-30 | ₹768.15 |
| middle of the W | 2026-12-01 | ₹898.70 |
| 2nd bottom -3.7% | 2026-12-15 | ₹740.00 |
| Pivot | 2026-12-01 | ₹898.70 |
| Last close | 2026-12-15 | ₹741.50 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 26.4% under the year's high ₹1,286.00 (2026-06-04) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 28.0% from ₹740.00 (2026-10-23) to ₹947.00 (2026-11-11) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 1 (range ≤ 6.4%; the stock's usual weekly range 10.7%); ranges 9.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 26.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 21.9% from the peak ₹947.00 (2026-11-11) to the low ₹740.00 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 21.9% against the Nifty 500's 1.4% over the same weeks: 15.5x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 1.1 months, 2026-11-11 to 2026-12-15 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹740.00 (2026-12-15) is -3.7% against the first ₹768.15 (2026-11-30) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹898.70 (2026-12-01) is 5.1% below the peak ₹947.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹898.70 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 21.9% down from the top, 1.1 months from the start (2026-11-11) to the second bottom (2026-12-15) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.8 weeks, 2026-11-11 to 2026-12-15 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-27), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 95 then 91 (first third = 100); -15.2% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 41.6% over 28 weeks (2026-06-05 → 2026-12-15) and has improved for 0 weeks since; still 41.6% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -32.6%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -17.6% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2025-12-15 | Breakout on 2026-01-13 over the pivot ₹1,053.60 on volume +224.9% vs normal; last close ₹741.50, -29.6% from the pivot | no | vs market, base length, consolidation |
| Base on top of base | 2025-12-15 | Breakout on 2026-01-13 over the pivot ₹1,070.50 on volume +224.9% vs normal; last close ₹741.50, -30.7% from the pivot — since fallen below the base's last low (the same base also meets the high tight flag and flat base rules) | no | clear uptrend, short advance, market new lows, consolidation |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
