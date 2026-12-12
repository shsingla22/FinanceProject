# LEAPIND — LEAP INDIA LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 5 sessions; pivot ₹154.99 is 5.7% above the last close ₹146.63.** Does not qualify — fails vs market, rs in base.

![weekly chart with the general market](../charts/LEAPIND.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 756). It ranks 756 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +1.2%, Nifty 500 +2.7%, Nifty Microcap 250 -4.0%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2026-08-14 (0.3 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"). It made its 52-week low ₹111.55 on 2026-11-03, with the Nifty 500 in a correction, and is +31.4% off it, above a rising 10-week average: a newcomer bouncing back (§12).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.05x the average day of the 10 weeks before them — about the same — week by week 0.70x → 1.42x → 0.95x (mixed), while the price went +12.4%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (2,011,690 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 1,406,754 | 0.70x | -1.2% |
| 2026-12-04 | 5 | 2,849,470 | 1.42x | +13.2% |
| 2026-12-11 | 5 | 1,915,531 | 0.95x | +0.5% |
| **The 3 weeks** | 14 | 2,103,716 | **1.05x** | **+12.4%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹146.63 | ₹172.29 | ₹111.55 | 14.9% | ₹132.15 | — | 1,962,661 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹172.29 | 2026-08-31 | ₹172.29 |
| cup low −35% ₹111.55 | 2026-11-03 | ₹111.55 |
| Pivot | 2026-12-07 | ₹154.99 |
| Last close | 2026-12-11 | ₹146.63 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | only 11 sessions of history before the left peak | — n/a |
| General · core | Look for at least a 30% increase in the prior uptrend. | only 11 sessions of history before the left peak | — n/a |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | too little history for the stock's usual weekly range | — n/a |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 35.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-20, 2026-12-04); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 35.3% from the left peak ₹172.29 (2026-08-31) to the low ₹111.55 (2026-11-03) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 35.3% deep | ❌ **fail** |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 35.3% against the Nifty 500's 8.6% over the same weeks: 4.1x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 6 of the cup's 15 weekly closes (40.0%) in its lower third (≤ ₹131.80) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 3.4 months, 2026-08-31 to 2026-12-11 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 5 sessions (1.0 weeks) from 2026-12-07 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹143.61 on 2026-12-11, 1.0% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 54.2% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹143.61 against the base's midpoint ₹141.92 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹143.61 against the 10-week average ₹132.15 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 7.3% from the pivot ₹154.99 (a big base: up to 15.0% allowed) | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹154.99 is 10.0% below the left peak ₹172.29 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 35.3% down from the top, 2.1 months from the start (2026-08-31) to the low (2026-11-03) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 14.2 weeks, 2026-08-31 to 2026-12-11 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 92 then 90 (first third = 100); -6.3% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | under six months of RS history | — n/a |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | under six months of history | — n/a |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +13.7% over the base's last 6 weeks | ✅ pass |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
