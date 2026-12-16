# RVNL — Rail Vikas Nigam Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 24 sessions; pivot ₹220.32 is 19.8% above the last close ₹183.86.** Does not qualify — fails clear uptrend, prior uptrend, vs market, rounded, upper half, above 10wk, handle drop, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/RVNL.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock -41.2%, Nifty 500 +2.9%, Nifty Midcap 150 +4.2%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2019-04-11 (7.7 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.70x the average day of the 10 weeks before them — lighter — week by week 0.77x → 0.69x → 0.54x (falling), while the price went -3.6%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (7,027,292 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 5,376,784 | 0.77x | -2.5% |
| 2026-12-11 | 5 | 4,846,086 | 0.69x | +0.7% |
| 2026-12-15 (in progress) | 2 | 3,776,662 | 0.54x | -1.8% |
| **The 3 weeks** | 12 | 4,888,972 | **0.70x** | **-3.6%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹183.86 | ₹400.70 | ₹177.86 | 54.1% | ₹189.28 | ₹212.08 | 6,625,822 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹236.76 | 2026-08-07 | ₹236.76 |
| cup low −25% ₹177.86 | 2026-10-26 | ₹177.86 |
| Pivot | 2026-11-11 | ₹220.32 |
| Last close | 2026-12-15 | ₹183.86 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 40.9% under the year's high ₹400.70 (2025-12-29) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 7.5% from ₹220.16 (2026-07-28) to ₹236.76 (2026-08-07) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.8%; the stock's usual weekly range 6.3%); ranges 14.3%, 6.6%, 6.3%, 5.8%, 4.9%, 4.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 51.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08, 2026-11-13); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 24.9% from the left peak ₹236.76 (2026-08-07) to the low ₹177.86 (2026-10-26) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 24.9% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 24.9% against the Nifty 500's 9.8% over the same weeks: 2.6x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 5 of the cup's 15 weekly closes (33.3%) in its lower third (≤ ₹197.49) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 4.3 months, 2026-08-07 to 2026-12-15 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 24 sessions (4.8 weeks) from 2026-11-11 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹182.01 on 2026-12-15, 8.3% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 78.4% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹182.01 against the base's midpoint ₹207.31 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹182.01 against the 10-week average ₹189.28 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 17.4% from the pivot ₹220.32 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹220.32 is 6.9% below the left peak ₹236.76 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 24.9% down from the top, 2.6 months from the start (2026-08-07) to the low (2026-10-26) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 17.8 weeks, 2026-08-07 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-09), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 93 then 84 (first third = 100); -22.8% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 53.4% over 51 weeks (2025-12-26 → 2026-12-15) and has improved for 0 weeks since; still 53.4% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -23.3%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -8.1% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-08-07 | Right side of the W forming for 89 sessions; pivot ₹220.32 is 19.8% above the last close ₹183.86 | no | clear uptrend, prior uptrend, second bottom, upper half, above 10wk, handle drop, rs in base, rs recovery, rs outperform |
| Flat base | 2026-11-11 | Flat base forming for 24 sessions; pivot ₹220.32 is 19.8% above the last close ₹183.86 | no | clear uptrend, prior uptrend, flat length, flat depth, consolidation, rs in base, rs recovery, rs outperform |
| Flat base | 2025-09-17 | Breakout on 2025-12-26 over the pivot ₹369.85 on volume +2215.5% vs normal; last close ₹183.86, -50.3% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, flat depth, sideways, rs in base, rs recovery, rs outperform |
| Double bottom | 2025-09-17 | Breakout on 2025-12-23 over the pivot ₹335.65 on volume +440.6% vs normal; last close ₹183.86, -45.2% from the pivot | no | clear uptrend, prior uptrend, vs market, rs in base, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
