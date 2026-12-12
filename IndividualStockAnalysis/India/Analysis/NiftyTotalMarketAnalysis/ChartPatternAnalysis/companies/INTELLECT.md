# INTELLECT — Intellect Design Arena Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 11 sessions; pivot ₹609.55 is 10.6% above the last close ₹551.10.** Does not qualify — fails clear uptrend, prior uptrend, vs market, base length, upper half, above 10wk, no wedge, handle drop, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/INTELLECT.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -47.8%, Nifty 500 +1.6%, Nifty Microcap 250 +11.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2014-12-18 (12.0 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 4.03x the average day of the 10 weeks before them — heavier — week by week 2.77x → 0.94x → 8.12x (mixed), while the price went +0.4%: **heavier volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (642,829 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 1,781,094 | 2.77x | +6.4% |
| 2026-12-04 | 5 | 604,832 | 0.94x | -9.2% |
| 2026-12-11 | 5 | 5,218,679 | 8.12x | +3.9% |
| **The 3 weeks** | 14 | 2,588,710 | **4.03x** | **+0.4%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹551.10 | ₹1,091.90 | ₹478.00 | 49.5% | ₹557.92 | ₹659.61 | 1,257,456 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹654.00 | 2026-10-21 | ₹654.00 |
| cup low −27% ₹478.00 | 2026-11-02 | ₹478.00 |
| Pivot | 2026-11-27 | ₹609.55 |
| Last close | 2026-12-11 | ₹551.10 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 47.5% under the year's high ₹1,244.60 (2025-11-03) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 15.9% from ₹564.05 (2026-10-08) to ₹654.00 (2026-10-21) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 4.6%; the stock's usual weekly range 7.7%); ranges 10.0%, 13.1%, 12.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-13) traded 48.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08, 2026-11-27, 2026-12-11); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 26.9% from the left peak ₹654.00 (2026-10-21) to the low ₹478.00 (2026-11-02) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 26.9% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 26.9% against the Nifty 500's 1.9% over the same weeks: 14.3x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 3 of the cup's 6 weekly closes (50.0%) in its lower third (≤ ₹536.67) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 1.7 months, 2026-10-21 to 2026-12-11 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 11 sessions (2.2 weeks) from 2026-11-27 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹521.00 on 2026-12-04, 6.8% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 72.9% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹521.00 against the base's midpoint ₹566.00 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹521.00 against the 10-week average ₹563.91 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 14.5% from the pivot ₹609.55 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹609.55 is 6.8% below the left peak ₹654.00 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 26.9% down from the top, 0.4 months from the start (2026-10-21) to the low (2026-11-02) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 7.4 weeks, 2026-10-21 to 2026-12-11 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-10-30); 3 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-30), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 96 then 93 (first third = 100); -16.3% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 50.5% over 50 weeks (2025-12-19 → 2026-12-04) and has improved for 1 weeks since; still 48.9% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-11: the stock -24.5%, the Nifty 500 +9.6% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -1.3% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-11-27 | Handle forming for 5 sessions; pivot ₹602.70 is 9.4% above the last close ₹551.10 | no | clear uptrend, prior uptrend, vs market, rounded, base length, shakeout, upper half, above 10wk, consolidation, rs recovery, rs outperform |
| Double bottom | 2026-06-10 | Breakout on 2026-07-03 over the pivot ₹779.00 on volume +119.7% vs normal; last close ₹551.10, -29.3% from the pivot | no | clear uptrend, depth, vs market, base length, consolidation, rs recovery, rs outperform |
| Ascending base | 2026-03-18 | Breakout on 2026-07-03 over the pivot ₹770.90 on volume +119.7% vs normal; last close ₹551.10, -28.5% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, three pullbacks, market pullbacks, rs recovery, rs outperform |
| Flat base | 2026-03-18 | Breakout on 2026-04-28 over the pivot ₹732.00 on volume +435.7% vs normal; last close ₹551.10, -24.7% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, flat depth, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
