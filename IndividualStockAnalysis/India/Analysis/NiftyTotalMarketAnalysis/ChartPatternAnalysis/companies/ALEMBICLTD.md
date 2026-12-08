# ALEMBICLTD — ALEMBIC LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 5 sessions; pivot ₹110.55 is 4.7% above the last close ₹105.63.** Does not qualify — fails vs market, rounded, base length, upper half.

![weekly chart with the general market](../charts/ALEMBICLTD.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,058). It ranks 1,058 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +5.4%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹105.63 | ₹118.23 | ₹70.46 | 10.7% | ₹100.61 | ₹96.01 | 1,533,547 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹118.23 | 2026-11-13 | ₹118.23 |
| cup low −13% ₹102.71 | 2026-11-27 | ₹102.71 |
| Pivot | 2026-12-01 | ₹110.55 |
| Last close | 2026-12-07 | ₹105.63 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 67.8% from ₹70.46 (2026-03-30) to ₹118.23 (2026-11-13) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 2 (range ≤ 4.0%; the stock's usual weekly range 6.6%); ranges 6.5%, 5.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 16.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 13.1% from the left peak ₹118.23 (2026-11-13) to the low ₹102.71 (2026-11-27) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 13.1% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 13.1% against the Nifty 500's 1.4% over the same weeks: 9.3x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 2 of the cup's 4 weekly closes (50.0%) in its lower third (≤ ₹107.88) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 0.8 months, 2026-11-13 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 5 sessions (1.0 weeks) from 2026-12-01 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹103.72 on 2026-12-04, 1.3% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 21.3% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹103.72 against the base's midpoint ₹110.47 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹103.72 against the 10-week average ₹100.45 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 6.2% from the pivot ₹110.55 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹110.55 is 6.5% below the left peak ₹118.23 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-09-03 | Second base forming for 64 sessions; pivot ₹118.23 is 11.9% above the last close ₹105.63 (the same base also meets the flat base rules) | no | clear uptrend, short advance |
| Base on top of base | 2026-05-07 | Breakout on 2026-08-26 over the pivot ₹97.00 on volume +242.0% vs normal; last close ₹105.63, +8.9% from the pivot (the same base also meets the base on top of base and flat base rules) | no | clear uptrend, prior uptrend, on top, market new lows |
| Double bottom | 2026-06-18 | Breakout on 2026-08-21 over the pivot ₹92.17 on volume +90.3% vs normal; last close ₹105.63, +14.6% from the pivot | no | clear uptrend, vs market, base length, second bottom |
| Double bottom | 2026-05-07 | Breakout on 2026-06-15 over the pivot ₹88.40 on volume +47.1% vs normal; last close ₹105.63, +19.5% from the pivot | no | clear uptrend, vs market, base length, shakeout, upper half, above 10wk |
| Cup with handle | 2026-02-10 | Breakout on 2026-05-07 over the pivot ₹95.00 on volume +96.7% vs normal; last close ₹105.63, +11.2% from the pivot | no | clear uptrend, prior uptrend, rounded |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
