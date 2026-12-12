# HDFCAMC — HDFC Asset Management Company Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 21 sessions; pivot ₹2,766.50 is 3.1% above the last close ₹2,682.50.** Does not qualify — fails prior uptrend, rounded, rs recovery.

![weekly chart with the general market](../charts/HDFCAMC.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +4.1%, Nifty 500 +1.6%, Nifty Midcap 150 +2.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2018-08-06 (8.3 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.81x the average day of the 10 weeks before them — about the same — week by week 0.83x → 1.01x → 0.61x (mixed), while the price went -0.5%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (864,279 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 716,591 | 0.83x | +0.3% |
| 2026-12-04 | 5 | 869,713 | 1.01x | -3.5% |
| 2026-12-11 | 5 | 526,560 | 0.61x | +2.7% |
| **The 3 weeks** | 14 | 703,409 | **0.81x** | **-0.5%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,682.50 | ₹2,901.50 | ₹2,205.60 | 7.5% | ₹2,522.31 | ₹2,549.10 | 858,161 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹2,698.00 | 2026-08-25 | ₹2,698.00 |
| cup low −18% ₹2,215.60 | 2026-10-23 | ₹2,215.60 |
| Pivot | 2026-11-12 | ₹2,766.50 |
| Last close | 2026-12-11 | ₹2,682.50 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 9.1% under the year's high ₹2,967.25 (2025-10-16); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 22.3% from ₹2,205.60 (2026-03-30) to ₹2,698.00 (2026-08-25) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.7%; the stock's usual weekly range 6.1%); ranges 14.4%, 6.1%, 5.5%, 3.5%, 6.0%, 4.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 80.9% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 17.9% from the left peak ₹2,698.00 (2026-08-25) to the low ₹2,215.60 (2026-10-23) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 17.9% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 17.9% against the Nifty 500's 9.2% over the same weeks: 1.9x | ✅ pass |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 4 of the cup's 11 weekly closes (36.4%) in its lower third (≤ ₹2,376.40) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 3.5 months, 2026-08-25 to 2026-12-11 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 21 sessions (4.2 weeks) from 2026-11-12 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹2,575.80 on 2026-12-02, 1.9% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 59.0% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹2,575.80 against the base's midpoint ₹2,456.80 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹2,575.80 against the 10-week average ₹2,484.27 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 6.9% from the pivot ₹2,766.50 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹2,766.50 is -2.5% ABOVE the left peak ₹2,698.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 17.9% down from the top, 1.9 months from the start (2026-08-25) to the low (2026-10-23) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 15.0 weeks, 2026-08-25 to 2026-12-11 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-01), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 101 then 105 (first third = 100); +1.4% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 16.2% over 22 weeks (2026-05-08 → 2026-10-09) and has improved for 9 weeks since; still 10.3% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-11: the stock +12.2%, the Nifty 500 +9.6% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +5.0% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-02-18 | Right side of the W forming for 201 sessions; pivot ₹2,766.50 is 3.1% above the last close ₹2,682.50 (another base of the same kind, from 2026-05-08, forming too) | no | base length, rs in base, rs recovery |
| Base on top of base | 2026-11-12 | Second base forming for 21 sessions; pivot ₹2,766.50 is 3.1% above the last close ₹2,682.50 (the same base also meets the flat base rules) | no | prior uptrend, market new lows, rs in base, rs recovery |
| Double bottom | 2026-07-06 | Breakout on 2026-11-11 over the pivot ₹2,698.00 on volume +49.9% vs normal; last close ₹2,682.50, -0.6% from the pivot | no | clear uptrend, prior uptrend, vs market, second bottom, three bottoms, rs recovery, rs outperform |
| Double bottom | 2026-08-25 | Breakout on 2026-11-04 over the pivot ₹2,458.70 on volume +91.3% vs normal; last close ₹2,682.50, +9.1% from the pivot | no | prior uptrend, base length, rs recovery, rs outperform |
| Cup with handle | 2026-05-08 | Breakout on 2026-07-01 over the pivot ₹2,735.00 on volume +14.6% vs normal; last close ₹2,682.50, -1.9% from the pivot | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, breakout volume |
| Double bottom | 2025-10-16 | Breakout on 2026-02-10 over the pivot ₹2,786.00 on volume -7.1% vs normal; last close ₹2,682.50, -3.7% from the pivot | no | vs market, second bottom, breakout volume, rs in base, rs recovery, rs outperform |
| Double bottom | 2025-12-19 | Breakout on 2026-02-04 over the pivot ₹2,696.00 on volume +218.1% vs normal; last close ₹2,682.50, -0.5% from the pivot | no | base length, second bottom, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
