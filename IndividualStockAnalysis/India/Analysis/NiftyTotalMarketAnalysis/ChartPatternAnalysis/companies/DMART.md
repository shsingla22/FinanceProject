# DMART — Avenue Supermarts Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 6 sessions; pivot ₹3,619.00 is 3.6% above the last close ₹3,493.00.** Does not qualify — fails clear uptrend, prior uptrend, vs market, rounded, base length, upper half, rs recovery, rs outperform.

![weekly chart with the general market](../charts/DMART.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock -11.8%, Nifty 500 +2.0%, Nifty 100 +0.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2017-03-21 (9.7 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.66x the average day of the 10 weeks before them — lighter — week by week 0.88x → 0.61x → 0.36x (falling), while the price went +0.1%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (654,728 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 574,874 | 0.88x | +1.5% |
| 2026-12-04 | 5 | 402,357 | 0.61x | +1.1% |
| 2026-12-08 (in progress) | 2 | 236,477 | 0.36x | -2.4% |
| **The 3 weeks** | 11 | 434,931 | **0.66x** | **+0.1%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹3,493.00 | ₹4,644.00 | ₹3,102.30 | 24.8% | ₹3,418.39 | ₹3,786.45 | 621,417 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹3,880.00 | 2026-10-01 | ₹3,880.00 |
| cup low −20% ₹3,102.30 | 2026-10-23 | ₹3,102.30 |
| Pivot | 2026-12-01 | ₹3,619.00 |
| Last close | 2026-12-08 | ₹3,493.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 18.4% under the year's high ₹4,754.60 (2025-09-24) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 9.9% from ₹3,529.00 (2026-02-01) to ₹3,880.00 (2026-10-01) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 2.7%; the stock's usual weekly range 4.5%); ranges 2.9%, 5.8%, 3.4%, 2.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 88.9% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 20.0% from the left peak ₹3,880.00 (2026-10-01) to the low ₹3,102.30 (2026-10-23) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 20.0% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 20.0% against the Nifty 500's 3.8% over the same weeks: 5.3x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 3 of the cup's 8 weekly closes (37.5%) in its lower third (≤ ₹3,361.53) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 2.2 months, 2026-10-01 to 2026-12-08 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 6 sessions (1.2 weeks) from 2026-12-01 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹3,480.10 on 2026-12-08, 0.5% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 34.6% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹3,480.10 against the base's midpoint ₹3,491.15 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹3,480.10 against the 10-week average ₹3,418.39 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 3.8% from the pivot ₹3,619.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹3,619.00 is 6.7% below the left peak ₹3,880.00 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 20.0% down from the top, 0.7 months from the start (2026-10-01) to the low (2026-10-23) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 9.2 weeks, 2026-10-01 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 92 then 93 (first third = 100); -17.6% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 31.0% over 36 weeks (2026-04-02 → 2026-12-08) and has improved for 0 weeks since; still 31.0% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock -14.0%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -1.6% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Saucer with handle | 2025-09-04 | Breakout on 2026-04-17 over the pivot ₹4,562.60 on volume +119.9% vs normal; last close ₹3,493.00, -23.4% from the pivot — since fallen below the base's last low | no | saucer shallow, vs market, rs recovery |
| Base on top of base | 2026-02-10 | Breakout on 2026-04-01 over the pivot ₹4,056.00 on volume +505.7% vs normal; last close ₹3,493.00, -13.9% from the pivot — since fallen below the base's last low (the same base also meets the ascending base and flat base rules) | no | clear uptrend, prior uptrend, rs recovery, rs outperform |
| Flat base | 2026-01-12 | Breakout on 2026-02-05 over the pivot ₹3,918.60 on volume +91.1% vs normal; last close ₹3,493.00, -10.9% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, flat length, consolidation, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
