# ROUTE — Route Mobile Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 5 sessions; pivot ₹459.40 is 3.3% above the last close ₹444.65.** Does not qualify — fails clear uptrend, prior uptrend, vs market, rounded, base length, upper half, above 10wk, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/ROUTE.png)

**The market around it.** It ranks 1,027 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -35.7%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2020-09-21 (6.2 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.71x the average day of the 10 weeks before them — lighter — week by week 0.73x → 0.68x → 0.73x (mixed), while the price went +2.5%: **rising on lighter volume**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (227,199 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 166,778 | 0.73x | +0.5% |
| 2026-12-11 | 5 | 154,420 | 0.68x | -1.6% |
| 2026-12-15 (in progress) | 2 | 166,004 | 0.73x | +3.5% |
| **The 3 weeks** | 12 | 161,500 | **0.71x** | **+2.5%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹444.65 | ₹769.45 | ₹407.10 | 42.2% | ₹437.86 | ₹486.48 | 207,938 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹469.75 | 2026-11-03 | ₹469.75 |
| cup low −13% ₹409.10 | 2026-11-26 | ₹409.10 |
| Pivot | 2026-12-09 | ₹459.40 |
| Last close | 2026-12-15 | ₹444.65 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 38.9% under the year's high ₹769.45 (2025-12-18) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 15.4% from ₹407.10 (2026-10-26) to ₹469.75 (2026-11-03) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 4.6%; the stock's usual weekly range 7.6%); ranges 7.1%, 6.7%, 7.3%, 5.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-04) traded 91.0% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 12.9% from the left peak ₹469.75 (2026-11-03) to the low ₹409.10 (2026-11-26) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 12.9% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 12.9% against the Nifty 500's 1.4% over the same weeks: 9.1x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 1 of the cup's 4 weekly closes (25.0%) in its lower third (≤ ₹429.32) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 1.4 months, 2026-11-03 to 2026-12-15 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 5 sessions (1.0 weeks) from 2026-12-09 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹425.70 on 2026-12-14, 0.5% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 55.2% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹425.70 against the base's midpoint ₹439.43 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹425.70 against the 10-week average ₹436.68 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs rising | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 7.3% from the pivot ₹459.40 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹459.40 is 2.2% below the left peak ₹469.75 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 12.9% down from the top, 0.8 months from the start (2026-11-03) to the low (2026-11-26) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 6.0 weeks, 2026-11-03 to 2026-12-15 — a square box (4–7 weeks, 12.9% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-20), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 97 then 97 (first third = 100); -5.3% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 41.2% over 46 weeks (2026-01-02 → 2026-11-20) and has improved for 4 weeks since; still 37.7% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -15.5%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -5.3% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2025-12-18 | Right side of the W forming for 245 sessions; pivot ₹649.95 is 46.2% above the last close ₹444.65 | no | clear uptrend, prior uptrend, vs market, base length, middle, wide loose, rs in base, rs recovery, rs outperform |
| Flat base | 2026-11-03 | Flat base forming for 30 sessions; pivot ₹469.75 is 5.6% above the last close ₹444.65 | no | clear uptrend, prior uptrend, rs in base, rs recovery, rs outperform |
| Cup with handle | 2026-05-07 | Breakout on 2026-07-13 over the pivot ₹564.25 on volume +969.5% vs normal; last close ₹444.65, -21.2% from the pivot — since fallen below the base's last low (another base of the same kind, from 2026-02-10, broke out the same day) | no | clear uptrend, vs market, base length, upper half, rs recovery, rs outperform |
| Base on top of base | 2026-05-07 | Breakout on 2026-07-13 over the pivot ₹580.20 on volume +969.5% vs normal; last close ₹444.65, -23.4% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) (another base of the same kind, from 2026-06-19, broke out the same day) | no | clear uptrend, prior uptrend, market new lows, rs recovery, rs outperform |
| Double bottom | 2026-05-07 | Breakout on 2026-06-19 over the pivot ₹541.95 on volume -30.5% vs normal; last close ₹444.65, -18.0% from the pivot | no | clear uptrend, vs market, base length, second bottom, breakout volume, consolidation, rs recovery, rs outperform |
| Flat base | 2026-03-18 | Breakout on 2026-04-22 over the pivot ₹518.60 on volume -55.0% vs normal; last close ₹444.65, -14.3% from the pivot | no | clear uptrend, prior uptrend, flat length, flat depth, sideways, breakout volume, consolidation, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
