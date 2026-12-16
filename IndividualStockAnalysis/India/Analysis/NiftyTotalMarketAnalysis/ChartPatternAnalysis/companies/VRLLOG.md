# VRLLOG — VRL LOGISTICS LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 7 sessions; pivot ₹346.80 is 8.4% above the last close ₹319.80.** Does not qualify — fails depth, vs market, rounded, base length, upper half, consolidation, rs in base.

![weekly chart with the general market](../charts/VRLLOG.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 822). It ranks 822 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +18.9%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2015-04-30 (11.6 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"). It made its 52-week low ₹225.00 on 2026-04-02, with the Nifty 500 in a correction, and is +42.1% off it, above a rising 10-week average: a newcomer bouncing back (§12).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.74x the average day of the 10 weeks before them — lighter — week by week 1.11x → 0.58x → 0.22x (falling), while the price went +1.6%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,069,678 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 1,187,076 | 1.11x | +6.6% |
| 2026-12-11 | 5 | 617,037 | 0.58x | -4.6% |
| 2026-12-15 (in progress) | 2 | 238,458 | 0.22x | -0.1% |
| **The 3 weeks** | 12 | 791,456 | **0.74x** | **+1.6%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹319.80 | ₹350.30 | ₹225.00 | 8.7% | ₹308.95 | ₹279.26 | 1,172,211 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹350.30 | 2026-11-18 | ₹350.30 |
| cup low −11% ₹313.05 | 2026-11-30 | ₹313.05 |
| Pivot | 2026-12-07 | ₹346.80 |
| Last close | 2026-12-15 | ₹319.80 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 55.7% from ₹225.00 (2026-04-02) to ₹350.30 (2026-11-18) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 3 (range ≤ 3.6%; the stock's usual weekly range 6.0%); ranges 8.6%, 9.9%, 3.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 52.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 10.6% from the left peak ₹350.30 (2026-11-18) to the low ₹313.05 (2026-11-30) | ❌ **fail** |
| Cup | The usual range tops out a little above 33%. | 10.6% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 10.6% against the Nifty 500's 1.4% over the same weeks: 7.5x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 1 of the cup's 3 weekly closes (33.3%) in its lower third (≤ ₹325.47) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 0.9 months, 2026-11-18 to 2026-12-15 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 7 sessions (1.4 weeks) from 2026-12-07 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹314.65 on 2026-12-15, 1.5% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 30.6% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹314.65 against the base's midpoint ₹331.68 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹314.65 against the 10-week average ₹308.95 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 9.3% from the pivot ₹346.80 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹346.80 is 1.0% below the left peak ₹350.30 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 10.6% down from the top, 0.4 months from the start (2026-11-18) to the low (2026-11-30) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.8 weeks, 2026-11-18 to 2026-12-15 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-27), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 100 then 97 (first third = 100); -6.5% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 7.8% under its 52-week high (2026-11-13) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +34.4%, the Nifty 500 +5.7% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -2.4% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-11-18 | Right side of the W forming for 19 sessions; pivot ₹346.80 is 8.4% above the last close ₹319.80 | no | depth, vs market, base length, consolidation, rs in base |
| Flat base | 2026-11-18 | Flat base forming for 19 sessions; pivot ₹350.30 is 9.5% above the last close ₹319.80 | no | flat length, consolidation, rs in base |
| Base on top of base | 2026-08-11 | Breakout on 2026-11-04 over the pivot ₹319.20 on volume +825.8% vs normal; last close ₹319.80, +0.2% from the pivot | no | clear uptrend, prior uptrend |
| Double bottom | 2026-02-10 | Breakout on 2026-08-04 over the pivot ₹280.00 on volume +1731.6% vs normal; last close ₹319.80, +14.2% from the pivot | no | clear uptrend, second bottom, rs in base, rs recovery |
| Flat base | 2026-04-15 | Breakout on 2026-08-04 over the pivot ₹280.00 on volume +1731.6% vs normal; last close ₹319.80, +14.2% from the pivot | no | clear uptrend, prior uptrend, flat depth, rs recovery |
| Double bottom | 2026-04-15 | Breakout on 2026-08-03 over the pivot ₹270.00 on volume +242.2% vs normal; last close ₹319.80, +18.4% from the pivot | no | clear uptrend, prior uptrend, vs market, second bottom, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
