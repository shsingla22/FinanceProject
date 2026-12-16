# MARINE — MARINE ELECTRICAL (I) LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 5 sessions; pivot ₹477.25 is 1.7% above the last close ₹469.45.** Does not qualify — fails vs market, rounded, base length, shakeout, no wedge, consolidation, rs recovery.

![weekly chart with the general market](../charts/MARINE.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 778). It ranks 778 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +128.5%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2020-12-02 (6.0 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings). It made its 52-week low ₹150.86 on 2026-03-30, with the Nifty 500 in a correction, and is +211.2% off it, above a rising 10-week average: a newcomer bouncing back (§12).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.62x the average day of the 10 weeks before them — lighter — week by week 0.59x → 0.70x → 0.48x (mixed), while the price went +6.8%: **rising on lighter volume**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,762,383 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 1,044,156 | 0.59x | +0.5% |
| 2026-12-11 | 5 | 1,239,992 | 0.70x | +4.6% |
| 2026-12-15 (in progress) | 2 | 842,996 | 0.48x | +1.7% |
| **The 3 weeks** | 12 | 1,092,228 | **0.62x** | **+6.8%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹469.45 | ₹490.85 | ₹150.86 | 4.4% | ₹426.89 | ₹363.13 | 1,266,959 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹485.00 | 2026-11-05 | ₹485.00 |
| cup low −22% ₹376.85 | 2026-11-06 | ₹376.85 |
| Pivot | 2026-12-09 | ₹477.25 |
| Last close | 2026-12-15 | ₹469.45 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 1.2% under the year's high ₹490.85 (2026-10-07); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 221.5% from ₹150.86 (2026-03-30) to ₹485.00 (2026-11-05) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 6.5%; the stock's usual weekly range 10.9%); ranges 14.2%, 8.6%, 12.4%, 10.4%, 8.5%, 4.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 61.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 22.3% from the left peak ₹485.00 (2026-11-05) to the low ₹376.85 (2026-11-06) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 22.3% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 22.3% while the Nifty 500 did not fall at all over the same weeks | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 1 of the cup's 2 weekly closes (50.0%) in its lower third (≤ ₹412.90) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 1.3 months, 2026-11-05 to 2026-12-15 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 5 sessions (1.0 weeks) from 2026-12-09 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹449.60 on 2026-12-11, made in its first days — no later undercut | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 54.4% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹449.60 against the base's midpoint ₹430.93 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹449.60 against the 10-week average ₹425.50 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 5.8% from the pivot ₹477.25 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹477.25 is 1.6% below the left peak ₹485.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 22.3% down from the top, 0.0 months from the start (2026-11-05) to the low (2026-11-06) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 5.6 weeks, 2026-11-05 to 2026-12-15 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-08), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 106 then 111 (first third = 100); +13.4% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 19.3% over 6 weeks (2026-10-09 → 2026-11-20) and has improved for 4 weeks since; still 6.9% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +90.3%, the Nifty 500 +5.7% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +13.4% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-10-07 | Right side of the W forming for 48 sessions; pivot ₹485.00 is 3.3% above the last close ₹469.45 | no | vs market, base length, rs recovery |
| Cup with handle | 2026-09-03 | Breakout on 2026-10-05 over the pivot ₹446.90 on volume +238.0% vs normal; last close ₹469.45, +5.0% from the pivot | no | vs market, rounded, base length, shakeout, upper half, no wedge, consolidation |
| Base on top of base | 2026-08-13 | Breakout on 2026-08-28 over the pivot ₹395.00 on volume +154.0% vs normal; last close ₹469.45, +18.8% from the pivot | no | short advance, second length, market new lows, consolidation |
| Flat base | 2026-05-29 | Breakout on 2026-08-04 over the pivot ₹297.90 on volume +225.2% vs normal; last close ₹469.45, +57.6% from the pivot | no | flat depth |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
