# MASFIN — MAS FINANCIAL SERV LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 23 sessions; pivot ₹276.21 is 11.7% above the last close ₹247.25.** Does not qualify — fails clear uptrend, prior uptrend, vs market, rounded, upper half, above 10wk, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/MASFIN.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 821). It ranks 821 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -22.3%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2017-10-18 (9.1 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.48x the average day of the 10 weeks before them — lighter — week by week 0.36x → 0.58x → 0.43x (mixed), while the price went -3.5%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (165,735 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 60,074 | 0.36x | -0.7% |
| 2026-12-04 | 5 | 96,671 | 0.58x | -2.0% |
| 2026-12-08 (in progress) | 2 | 71,964 | 0.43x | -0.9% |
| **The 3 weeks** | 11 | 78,871 | **0.48x** | **-3.5%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹247.25 | ₹358.85 | ₹238.40 | 31.1% | ₹256.72 | ₹288.31 | 137,596 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹310.20 | 2026-09-01 | ₹310.20 |
| cup low −23% ₹238.40 | 2026-10-26 | ₹238.40 |
| Pivot | 2026-11-05 | ₹276.21 |
| Last close | 2026-12-08 | ₹247.25 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 13.6% under the year's high ₹358.85 (2026-05-04) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 11.8% from ₹277.35 (2026-03-30) to ₹310.20 (2026-09-01) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.6%; the stock's usual weekly range 6.0%); ranges 11.9%, 3.9%, 4.8%, 7.7%, 5.7%, 2.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 48.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 23.1% from the left peak ₹310.20 (2026-09-01) to the low ₹238.40 (2026-10-26) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 23.1% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 23.1% against the Nifty 500's 8.2% over the same weeks: 2.8x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 2 of the cup's 10 weekly closes (20.0%) in its lower third (≤ ₹262.33) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 3.2 months, 2026-09-01 to 2026-12-08 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 23 sessions (4.6 weeks) from 2026-11-05 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹243.40 on 2026-12-07, 5.0% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 24.4% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹243.40 against the base's midpoint ₹274.30 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹243.40 against the 10-week average ₹256.51 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 11.9% from the pivot ₹276.21 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹276.21 is 11.0% below the left peak ₹310.20 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 23.1% down from the top, 1.8 months from the start (2026-09-01) to the low (2026-10-26) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 13.4 weeks, 2026-09-01 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 92 then 84 (first third = 100); -19.8% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 32.1% over 31 weeks (2026-05-08 → 2026-12-08) and has improved for 0 weeks since; still 32.1% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock -16.6%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -8.9% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-11-05 | Right side of the W forming for 23 sessions; pivot ₹264.59 is 7.0% above the last close ₹247.25 (another base of the same kind, from 2026-09-01, forming too) | no | clear uptrend, prior uptrend, depth, vs market, base length, second bottom, rs in base, rs recovery, rs outperform |
| Flat base | 2026-11-05 | Flat base forming for 23 sessions; pivot ₹276.21 is 11.7% above the last close ₹247.25 | no | clear uptrend, prior uptrend, flat length, rs in base, rs recovery, rs outperform |
| Cup with handle | 2026-05-04 | Breakout on 2026-07-13 over the pivot ₹327.80 on volume -7.7% vs normal; last close ₹247.25, -24.6% from the pivot — since fallen below the base's last low | no | vs market, base length, upper half, above 10wk, breakout volume |
| Cup with handle | 2026-02-23 | Breakout on 2026-04-16 over the pivot ₹317.20 on volume +10.4% vs normal; last close ₹247.25, -22.1% from the pivot — since fallen below the base's last low | no | base length, upper half, above 10wk, breakout volume, consolidation |
| Cup with handle | 2026-01-07 | Breakout on 2026-02-09 over the pivot ₹331.45 on volume -20.6% vs normal; last close ₹247.25, -25.4% from the pivot — since fallen below the base's last low | no | vs market, rounded, base length, upper half, above 10wk, breakout volume |
| Double bottom | 2026-01-07 | Breakout on 2026-02-09 over the pivot ₹331.45 on volume -20.6% vs normal; last close ₹247.25, -25.4% from the pivot | no | base length, breakout volume |
| Base on top of base | 2025-11-03 | Breakout on 2026-01-06 over the pivot ₹332.80 on volume +556.6% vs normal; last close ₹247.25, -25.7% from the pivot — since fallen below the base's last low | no | market new lows |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
