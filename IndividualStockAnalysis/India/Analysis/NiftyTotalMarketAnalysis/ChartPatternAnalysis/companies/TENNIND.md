# TENNIND — Tenneco Clean Air India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 23 sessions; pivot ₹491.00 is 5.0% above the last close ₹467.65.** Does not qualify — fails clear uptrend, prior uptrend, vs market, base length, shakeout, upper half, above 10wk, no wedge, handle drop, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/TENNIND.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -4.1%, Nifty 500 +2.0%, Nifty Smallcap 250 +8.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2025-11-19 (1.1 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.60x the average day of the 10 weeks before them — heavier — week by week 0.81x → 1.75x → 2.83x (rising), while the price went +2.8%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (964,213 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 777,736 | 0.81x | -1.2% |
| 2026-12-04 | 5 | 1,691,359 | 1.75x | +0.6% |
| 2026-12-08 (in progress) | 2 | 2,727,646 | 2.83x | +3.4% |
| **The 3 weeks** | 11 | 1,547,549 | **1.60x** | **+2.8%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹467.65 | ₹657.00 | ₹419.10 | 28.8% | ₹451.18 | ₹520.58 | 1,095,284 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹541.70 | 2026-09-23 | ₹541.70 |
| cup low −23% ₹419.10 | 2026-10-30 | ₹419.10 |
| Pivot | 2026-11-05 | ₹491.00 |
| Last close | 2026-12-08 | ₹467.65 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 17.5% under the year's high ₹657.00 (2026-05-06) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 23.7% from ₹438.05 (2025-12-18) to ₹541.70 (2026-09-23) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 4.9%; the stock's usual weekly range 8.1%); ranges 16.2%, 8.9%, 6.3%, 5.5%, 5.0%, 4.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 66.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08, 2026-11-13, 2026-12-04); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 22.6% from the left peak ₹541.70 (2026-09-23) to the low ₹419.10 (2026-10-30) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 22.6% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 22.6% against the Nifty 500's 6.6% over the same weeks: 3.4x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 4 of the cup's 7 weekly closes (57.1%) in its lower third (≤ ₹459.97) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 2.5 months, 2026-09-23 to 2026-12-08 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 23 sessions (4.6 weeks) from 2026-11-05 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹420.10 on 2026-11-09, 0.0% under its first days' low | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 88.2% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹420.10 against the base's midpoint ₹480.40 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹420.10 against the 10-week average ₹469.90 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 14.4% from the pivot ₹491.00 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹491.00 is 9.4% below the left peak ₹541.70 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 22.6% down from the top, 1.2 months from the start (2026-09-23) to the low (2026-10-30) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 10.4 weeks, 2026-09-23 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 89 then 86 (first third = 100); -15.5% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 32.7% over 26 weeks (2026-05-08 → 2026-11-08) and has improved for 5 weeks since; still 30.5% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock -18.8%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -2.3% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-09-23 | Right side of the W forming for 52 sessions; pivot ₹491.00 is 5.0% above the last close ₹467.65 | no | clear uptrend, prior uptrend, vs market, base length, rs in base, rs recovery, rs outperform |
| Flat base | 2026-11-05 | Flat base forming for 23 sessions; pivot ₹491.00 is 5.0% above the last close ₹467.65 | no | clear uptrend, prior uptrend, flat length, rs recovery, rs outperform |
| Cup with handle | 2026-11-05 | Breakout on 2026-11-30 over the pivot ₹460.00 on volume +3.8% vs normal; last close ₹467.65, +1.7% from the pivot | no | clear uptrend, prior uptrend, vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge, breakout volume, consolidation, rs recovery, rs outperform |
| Ascending base | 2026-03-19 | Breakout on 2026-05-06 over the pivot ₹644.00 on volume -4.9% vs normal; last close ₹467.65, -27.4% from the pivot — since fallen below the base's last low | no | prior uptrend, three pullbacks, market pullbacks, breakout volume |
| Cup with handle | 2026-02-26 | Breakout on 2026-04-08 over the pivot ₹564.75 on volume -15.9% vs normal; last close ₹467.65, -17.2% from the pivot — since fallen below the base's last low | no | rounded, base length, upper half, above 10wk, breakout volume, consolidation |
| Double bottom | 2026-02-26 | Breakout on 2026-04-08 over the pivot ₹564.75 on volume -15.9% vs normal; last close ₹467.65, -17.2% from the pivot | no | base length, breakout volume, consolidation |
| Ascending base | 2025-12-04 | Breakout on 2026-02-26 over the pivot ₹589.80 on volume -59.7% vs normal; last close ₹467.65, -20.7% from the pivot — since fallen below the base's last low | no | market pullbacks, breakout volume |
| Flat base | 2026-01-05 | Breakout on 2026-02-04 over the pivot ₹556.40 on volume -18.5% vs normal; last close ₹467.65, -16.0% from the pivot — since fallen below the base's last low | no | flat length, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
