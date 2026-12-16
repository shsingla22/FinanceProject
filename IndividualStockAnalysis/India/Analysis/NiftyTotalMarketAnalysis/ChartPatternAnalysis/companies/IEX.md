# IEX — Indian Energy Exchange Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 18 sessions; pivot ₹119.00 is 8.7% above the last close ₹109.44.** Does not qualify — fails clear uptrend, prior uptrend, vs market, rounded, shakeout, upper half, above 10wk, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/IEX.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -22.5%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2017-10-23 (9.1 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.01x the average day of the 10 weeks before them — about the same — week by week 1.46x → 0.72x → 0.57x (falling), while the price went -1.3%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (4,785,970 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 6,996,104 | 1.46x | -0.2% |
| 2026-12-11 | 5 | 3,457,736 | 0.72x | -0.1% |
| 2026-12-15 (in progress) | 2 | 2,733,950 | 0.57x | -1.0% |
| **The 3 weeks** | 12 | 4,811,425 | **1.01x** | **-1.3%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹109.44 | ₹160.27 | ₹99.50 | 31.7% | ₹109.16 | ₹116.76 | 5,024,621 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹134.76 | 2026-07-29 | ₹134.76 |
| cup low −26% ₹99.50 | 2026-10-26 | ₹99.50 |
| Pivot | 2026-11-19 | ₹119.00 |
| Last close | 2026-12-15 | ₹109.44 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 34.3% under the year's high ₹205.00 (2025-07-21) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 17.6% from ₹114.60 (2026-03-30) to ₹134.76 (2026-07-29) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 3.4%; the stock's usual weekly range 5.7%); ranges 5.7%, 5.8%, 5.8%, 5.2%, 3.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 51.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 2 such down week(s) (2026-11-20, 2026-12-04) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 26.2% from the left peak ₹134.76 (2026-07-29) to the low ₹99.50 (2026-10-26) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 26.2% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 26.2% against the Nifty 500's 10.0% over the same weeks: 2.6x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 6 of the cup's 17 weekly closes (35.3%) in its lower third (≤ ₹111.25) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 4.6 months, 2026-07-29 to 2026-12-15 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 18 sessions (3.6 weeks) from 2026-11-19 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹107.90 on 2026-12-03, 0.5% under its first days' low | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 62.2% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹107.90 against the base's midpoint ₹117.13 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹107.90 against the 10-week average ₹108.04 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 9.3% from the pivot ₹119.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹119.00 is 11.7% below the left peak ₹134.76 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 26.2% down from the top, 2.9 months from the start (2026-07-29) to the low (2026-10-26) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 19.2 weeks, 2026-07-29 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-11-20); 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-01), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 92 then 89 (first third = 100); -19.8% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 23.8% over 35 weeks (2026-04-17 → 2026-12-15) and has improved for 0 weeks since; still 23.8% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -11.0%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -4.1% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-01-09 | Right side of the W forming for 230 sessions; pivot ₹137.34 is 25.5% above the last close ₹109.44 | no | clear uptrend, prior uptrend, base length, heavy selling, rs in base, rs recovery, rs outperform |
| Flat base | 2026-11-19 | Flat base forming for 18 sessions; pivot ₹119.00 is 8.7% above the last close ₹109.44 | no | clear uptrend, prior uptrend, flat length, consolidation, rs in base, rs recovery, rs outperform |
| Double bottom | 2026-05-11 | Breakout on 2026-07-28 over the pivot ₹129.80 on volume +208.2% vs normal; last close ₹109.44, -15.7% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, rs in base, rs recovery, rs outperform |
| Flat base | 2026-02-26 | Breakout on 2026-04-15 over the pivot ₹131.40 on volume -13.9% vs normal; last close ₹109.44, -16.7% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, breakout volume, rs recovery, rs outperform |
| Double bottom | 2026-02-26 | Breakout on 2026-04-07 over the pivot ₹126.19 on volume -2.5% vs normal; last close ₹109.44, -13.3% from the pivot | no | clear uptrend, prior uptrend, base length, breakout volume, rs recovery, rs outperform |
| Base on top of base | 2025-10-24 | Breakout on 2026-01-07 over the pivot ₹153.43 on volume +1242.6% vs normal; last close ₹109.44, -28.7% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, market new lows, rs recovery, rs outperform |
| Double bottom | 2025-12-04 | Breakout on 2026-01-06 over the pivot ₹144.15 on volume +1039.4% vs normal; last close ₹109.44, -24.1% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, second bottom, rs in base, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
