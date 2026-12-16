# EIDPARRY — E.I.D. Parry (India) Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 12 sessions; pivot ₹675.00 is 5.0% above the last close ₹642.85.** Does not qualify — fails clear uptrend, prior uptrend, vs market, rounded, base length, upper half, above 10wk, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/EIDPARRY.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -36.3%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1995-05-10 (31.6 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.92x the average day of the 10 weeks before them — about the same — week by week 0.86x → 0.73x → 1.54x (mixed), while the price went -3.6%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (289,779 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 249,283 | 0.86x | -1.0% |
| 2026-12-11 | 5 | 210,572 | 0.73x | -1.1% |
| 2026-12-15 (in progress) | 2 | 445,639 | 1.54x | -1.6% |
| **The 3 weeks** | 12 | 265,880 | **0.92x** | **-3.6%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹642.85 | ₹1,079.90 | ₹594.35 | 40.5% | ₹649.99 | ₹711.94 | 280,280 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹717.45 | 2026-10-14 | ₹717.45 |
| cup low −17% ₹594.35 | 2026-10-30 | ₹594.35 |
| Pivot | 2026-11-30 | ₹675.00 |
| Last close | 2026-12-15 | ₹642.85 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 35.8% under the year's high ₹1,118.00 (2025-10-28) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 6.7% from ₹672.30 (2026-10-01) to ₹717.45 (2026-10-14) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 3 tight week(s) of the last 6 (range ≤ 3.6%; the stock's usual weekly range 6.0%); ranges 5.1%, 3.2%, 4.5%, 2.9%, 4.3%, 3.1% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 72.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 17.2% from the left peak ₹717.45 (2026-10-14) to the low ₹594.35 (2026-10-30) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 17.2% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 17.2% against the Nifty 500's 3.8% over the same weeks: 4.5x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 2 of the cup's 4 weekly closes (50.0%) in its lower third (≤ ₹635.38) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 2.0 months, 2026-10-14 to 2026-12-15 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 12 sessions (2.4 weeks) from 2026-11-30 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹639.10 on 2026-12-15, 2.6% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 58.9% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹639.10 against the base's midpoint ₹655.90 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹639.10 against the 10-week average ₹649.99 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 5.3% from the pivot ₹675.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹675.00 is 5.9% below the left peak ₹717.45 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 17.2% down from the top, 0.5 months from the start (2026-10-14) to the low (2026-10-30) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 8.6 weeks, 2026-10-14 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 95 then 93 (first third = 100); -14.8% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 40.9% over 51 weeks (2025-12-26 → 2026-12-15) and has improved for 0 weeks since; still 40.9% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -11.4%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -4.3% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-07-13 | Breakout on 2026-08-04 over the pivot ₹788.75 on volume +11.7% vs normal; last close ₹642.85, -18.5% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, flat length, breakout volume, consolidation, rs recovery, rs outperform |
| Double bottom | 2025-10-28 | Breakout on 2025-12-23 over the pivot ₹1,054.00 on volume +87.3% vs normal; last close ₹642.85, -39.0% from the pivot — since fallen below the base's last low | no | clear uptrend, depth, vs market, base length, upper half, above 10wk, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
