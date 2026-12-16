# NATIONALUM — National Aluminium Co. Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 12 sessions; pivot ₹313.25 is 4.9% above the last close ₹298.50.** Does not qualify — fails clear uptrend, vs market, rounded, base length, upper half, above 10wk, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/NATIONALUM.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +12.4%, Nifty 500 +2.9%, Nifty Midcap 150 +4.2%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1999-04-28 (27.6 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.85x the average day of the 10 weeks before them — about the same — week by week 1.05x → 0.76x → 0.59x (falling), while the price went -2.0%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (5,958,861 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 6,267,553 | 1.05x | -1.2% |
| 2026-12-11 | 5 | 4,504,294 | 0.76x | -1.5% |
| 2026-12-15 (in progress) | 2 | 3,503,816 | 0.59x | +0.7% |
| **The 3 weeks** | 12 | 5,072,238 | **0.85x** | **-2.0%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹298.50 | ₹445.15 | ₹259.30 | 32.9% | ₹310.00 | ₹346.10 | 5,963,203 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹334.75 | 2026-11-12 | ₹334.75 |
| cup low −15% ₹285.20 | 2026-11-25 | ₹285.20 |
| Pivot | 2026-11-30 | ₹313.25 |
| Last close | 2026-12-15 | ₹298.50 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 24.8% under the year's high ₹445.15 (2026-04-27) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 46.8% from ₹228.00 (2025-11-07) to ₹334.75 (2026-11-12) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 3 (range ≤ 4.5%; the stock's usual weekly range 7.6%); ranges 6.7%, 6.3%, 3.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-04) traded 93.4% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-27); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 14.8% from the left peak ₹334.75 (2026-11-12) to the low ₹285.20 (2026-11-25) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 14.8% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 14.8% against the Nifty 500's 1.4% over the same weeks: 10.5x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 1 of the cup's 4 weekly closes (25.0%) in its lower third (≤ ₹301.72) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 1.1 months, 2026-11-12 to 2026-12-15 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 12 sessions (2.4 weeks) from 2026-11-30 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹291.30 on 2026-12-15, 2.9% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 67.8% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹291.30 against the base's midpoint ₹309.98 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹291.30 against the 10-week average ₹310.00 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 7.0% from the pivot ₹313.25 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹313.25 is 6.4% below the left peak ₹334.75 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 14.8% down from the top, 0.4 months from the start (2026-11-12) to the low (2026-11-25) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.6 weeks, 2026-11-12 to 2026-12-15 — a square box (4–7 weeks, 14.8% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-20), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 95 then 93 (first third = 100); -11.3% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 36.8% over 33 weeks (2026-04-24 → 2026-12-11) and has improved for 1 weeks since; still 36.3% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -21.9%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -11.1% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-11-12 | Right side of the W forming for 23 sessions; pivot ₹313.25 is 4.9% above the last close ₹298.50 | no | clear uptrend, vs market, base length, second bottom, rs in base, rs recovery, rs outperform |
| Flat base | 2026-11-12 | Flat base forming for 23 sessions; pivot ₹334.75 is 12.1% above the last close ₹298.50 | no | clear uptrend, flat length, rs in base, rs recovery, rs outperform |
| Cup with handle | 2026-04-27 | Breakout on 2026-05-27 over the pivot ₹420.95 on volume +28.9% vs normal; last close ₹298.50, -29.1% from the pivot — since fallen below the base's last low | no | vs market, rounded, base length, upper half, above 10wk, no wedge, breakout volume |
| Double bottom | 2026-04-27 | Breakout on 2026-05-27 over the pivot ₹420.95 on volume +28.9% vs normal; last close ₹298.50, -29.1% from the pivot | no | vs market, base length, breakout volume |
| Base on top of base | 2026-03-12 | Breakout on 2026-04-15 over the pivot ₹421.70 on volume -33.7% vs normal; last close ₹298.50, -29.2% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | on top, breakout volume, consolidation |
| Cup with handle | 2026-01-29 | Breakout on 2026-03-05 over the pivot ₹391.95 on volume +175.2% vs normal; last close ₹298.50, -23.8% from the pivot — since fallen below the base's last low | no | vs market, rounded, base length, upper half, above 10wk, handle drop, consolidation |
| Double bottom | 2026-01-29 | Breakout on 2026-03-05 over the pivot ₹391.95 on volume +175.2% vs normal; last close ₹298.50, -23.8% from the pivot | no | vs market, base length, second bottom, consolidation |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
