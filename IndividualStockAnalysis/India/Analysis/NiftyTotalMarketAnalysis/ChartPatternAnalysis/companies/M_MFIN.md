# M&MFIN — Mahindra & Mahindra Financial Services Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-07-29 over the pivot ₹384.50 on volume +78.0% vs normal; last close ₹271.75, -29.3% from the pivot — since fallen below the base's last low.** Qualifies — every core rule passes.

**§11:** -29.3% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/M_MFIN.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock -23.1%, Nifty 500 +2.9%, Nifty Midcap 150 +4.2%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2006-03-17 (20.7 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.37x the average day of the 10 weeks before them — lighter — week by week 0.53x → 0.27x → 0.24x (falling), while the price went -4.2%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (3,524,809 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 1,857,374 | 0.53x | -3.0% |
| 2026-12-11 | 5 | 937,090 | 0.27x | +0.1% |
| 2026-12-15 (in progress) | 2 | 830,647 | 0.24x | -1.4% |
| **The 3 weeks** | 12 | 1,302,801 | **0.37x** | **-4.2%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹271.75 | ₹415.00 | ₹253.40 | 34.5% | ₹281.77 | ₹322.61 | 3,320,963 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹396.90 | 2026-02-10 | ₹396.90 |
| cup low −31% ₹272.65 | 2026-04-07 | ₹272.65 |
| Pivot | 2026-07-22 | ₹384.50 |
| Breakout | 2026-07-29 | ₹393.75 |
| Last close | 2026-12-15 | ₹271.75 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 3.7% under the year's high ₹412.20 (2025-12-23); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 66.8% from ₹237.95 (2025-04-07) to ₹396.90 (2026-02-10) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 2 (range ≤ 3.8%; the stock's usual weekly range 6.3%); ranges 18.8%, 12.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-03-27) traded 34.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 5 up week(s) on volume ≥ 1.5x the 10-week average (2026-04-30, 2026-06-25, 2026-07-03, 2026-07-24); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 31.3% from the left peak ₹396.90 (2026-02-10) to the low ₹272.65 (2026-04-07) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 31.3% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 31.3% against the Nifty 500's 13.7% over the same weeks: 2.3x | ✅ pass |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 12 of the cup's 24 weekly closes (50.0%) in its lower third (≤ ₹314.07) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 5.6 months, 2026-02-10 to 2026-07-29 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 5 sessions (1.0 weeks) from 2026-07-22 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹352.65 on 2026-07-28, 0.8% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 145.6% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹352.65 against the base's midpoint ₹334.77 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹352.65 against the 10-week average ₹323.63 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs rising | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 8.3% from the pivot ₹384.50 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹384.50 is 3.1% below the left peak ₹396.90 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +78.0% against the 50-day average on 2026-07-29 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹393.75, +2.4% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 31.3% down from the top, 1.8 months from the start (2026-02-10) to the low (2026-04-07) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 22.6 weeks, 2026-02-10 to 2026-07-28 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 3 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-03-27, 2026-05-22), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 90 then 95 (first third = 100); +3.6% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 3.4% under its 52-week high (2026-01-02), back from a 24.0% fall — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-07-28: the stock +6.8%, the Nifty 500 +1.2% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +27.2% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-11-25 | Right side of the W forming for 15 sessions; pivot ₹291.70 is 7.3% above the last close ₹271.75 | no | clear uptrend, prior uptrend, depth, vs market, base length, second bottom, consolidation, rs in base, rs recovery, rs outperform |
| Flat base | 2026-11-25 | Flat base forming for 15 sessions; pivot ₹302.30 is 11.2% above the last close ₹271.75 | no | clear uptrend, prior uptrend, flat length, consolidation, rs in base, rs recovery, rs outperform |
| Ascending base | 2026-05-08 | Breakout on 2026-07-29 over the pivot ₹384.50 on volume +78.0% vs normal; last close ₹271.75, -29.3% from the pivot — since fallen below the base's last low | no | clear uptrend, three pullbacks, market pullbacks |
| Cup with handle | 2026-05-08 | Breakout on 2026-07-21 over the pivot ₹347.00 on volume +519.5% vs normal; last close ₹271.75, -21.7% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, rounded, base length, rs recovery, rs outperform |
| Double bottom | 2026-02-10 | Breakout on 2026-07-21 over the pivot ₹347.00 on volume +519.5% vs normal; last close ₹271.75, -21.7% from the pivot — since fallen below the base's last low | no | upper half, rs recovery, rs outperform |
| Flat base | 2026-05-08 | Breakout on 2026-07-21 over the pivot ₹347.00 on volume +519.5% vs normal; last close ₹271.75, -21.7% from the pivot — since fallen below the base's last low | no | clear uptrend, flat depth, rs recovery, rs outperform |
| Double bottom | 2025-12-23 | Breakout on 2026-02-09 over the pivot ₹386.90 on volume -36.8% vs normal; last close ₹271.75, -29.8% from the pivot | no | vs market, base length, breakout volume, consolidation |
| Ascending base | 2025-04-22 | Breakout on 2025-12-22 over the pivot ₹387.00 on volume +34.4% vs normal; last close ₹271.75, -29.8% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, market pullbacks, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
