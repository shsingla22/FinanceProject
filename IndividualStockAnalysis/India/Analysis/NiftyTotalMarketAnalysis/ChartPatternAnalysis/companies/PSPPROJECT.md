# PSPPROJECT — PSP PROJECTS LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 28 sessions; pivot ₹803.80 is 11.8% above the last close ₹718.90.** Does not qualify — fails clear uptrend, vs market, base length, second bottom, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/PSPPROJECT.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 994). It ranks 994 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -16.9%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2017-05-29 (9.5 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.36x the average day of the 10 weeks before them — lighter — week by week 0.38x → 0.41x → 0.14x (mixed), while the price went -7.3%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (80,025 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 30,523 | 0.38x | -1.8% |
| 2026-12-11 | 5 | 33,144 | 0.41x | -5.6% |
| 2026-12-15 (in progress) | 2 | 11,416 | 0.14x | +0.0% |
| **The 3 weeks** | 12 | 28,431 | **0.36x** | **-7.3%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹718.90 | ₹1,143.00 | ₹569.20 | 37.1% | ₹754.50 | ₹860.59 | 68,373 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹819.00 | 2026-11-05 | ₹819.00 |
| 1st bottom | 2026-11-20 | ₹753.55 |
| middle of the W | 2026-11-27 | ₹803.80 |
| 2nd bottom -5.5% | 2026-12-11 | ₹712.10 |
| Pivot | 2026-11-27 | ₹803.80 |
| Last close | 2026-12-15 | ₹718.90 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 28.3% under the year's high ₹1,143.00 (2026-07-06) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 43.9% from ₹569.20 (2026-03-30) to ₹819.00 (2026-11-05) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 2 (range ≤ 5.0%; the stock's usual weekly range 8.4%); ranges 7.8%, 1.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-15) traded 7.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 13.1% from the peak ₹819.00 (2026-11-05) to the low ₹712.10 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 13.1% against the Nifty 500's 1.4% over the same weeks: 9.2x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 1.3 months, 2026-11-05 to 2026-12-15 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹712.10 (2026-12-11) is -5.5% against the first ₹753.55 (2026-11-20) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹803.80 (2026-11-27) is 1.9% below the peak ₹819.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹803.80 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 13.1% down from the top, 1.2 months from the start (2026-11-05) to the second bottom (2026-12-11) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 5.6 weeks, 2026-11-05 to 2026-12-15 — a square box (4–7 weeks, 13.1% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-11-08, 2026-12-11), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 96 then 89 (first third = 100); -12.5% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 35.2% over 22 weeks (2026-07-10 → 2026-12-11) and has improved for 1 weeks since; still 35.1% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -22.0%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -12.5% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-10-19 | Flat base forming for 40 sessions; pivot ₹819.00 is 13.9% above the last close ₹718.90 | no | clear uptrend, flat depth, rs in base, rs recovery, rs outperform |
| Ascending base | 2026-03-25 | Breakout on 2026-06-04 over the pivot ₹883.75 on volume +619.2% vs normal; last close ₹718.90, -18.7% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, three pullbacks, market pullbacks, rs recovery, rs outperform |
| Base on top of base | 2026-05-07 | Breakout on 2026-05-27 over the pivot ₹863.00 on volume +160.6% vs normal; last close ₹718.90, -16.7% from the pivot — since fallen below the base's last low | no | clear uptrend, second length, market new lows, consolidation, rs recovery, rs outperform |
| Cup with handle | 2026-02-10 | Breakout on 2026-04-28 over the pivot ₹751.90 on volume -2.1% vs normal; last close ₹718.90, -4.4% from the pivot | no | clear uptrend, rounded, base length, shakeout, no wedge, breakout volume, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
