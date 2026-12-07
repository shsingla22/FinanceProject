# MOTILALOFS — Motilal Oswal Financial Services Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-05-04 over the pivot ₹835.50 on volume +178.6% vs normal; last close ₹1,223.90, +46.5% from the pivot.** Does not qualify — fails clear uptrend, base length.

![weekly chart](../charts/MOTILALOFS.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,223.90 | ₹1,277.80 | ₹614.90 | 4.2% | ₹1,120.78 | ₹1,003.77 | 1,370,000 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-02-11 | ₹829.00 | |
| Cup low | 2026-03-23 | ₹614.90 | 25.8% below the peak |
| Handle starts (the pivot) | 2026-04-21 | ₹835.50 | -0.8% below the left peak |
| Handle low | 2026-04-30 | ₹770.05 | 7.8% below the pivot |
| Breakout | 2026-05-04 | ₹836.60 | volume 3,178,619 |
| Last close | 2026-12-07 | ₹1,223.90 | +46.5% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 24.4% under the year's high ₹1,097.10 (2025-10-28) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 61.6% from ₹513.00 (2025-04-07) to ₹829.00 (2026-02-11) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 4.8%; the stock's usual weekly range 7.9%); ranges 14.2%, 8.1%, 7.8%, 5.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-03-20) traded 100.3% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-04-30); 1 such down week(s) (2026-04-24) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 25.8% from the left peak ₹829.00 (2026-02-11) to the low ₹614.90 (2026-03-23) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 25.8% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 25.8% against the Nifty 500's 13.1% over the same weeks: 2.0x | ✅ pass |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 4 of the cup's 9 weekly closes (44.4%) in its lower third (≤ ₹686.27) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 2.7 months, 2026-02-11 to 2026-05-04 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 8 sessions (1.6 weeks) from 2026-04-21 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹770.05 on 2026-04-30, 2.0% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 88.1% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹770.05 against the base's midpoint ₹721.95 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹770.05 against the 10-week average ₹731.28 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 7.8% from the pivot ₹835.50 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹835.50 is -0.8% ABOVE the left peak ₹829.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +178.6% against the 50-day average on 2026-05-04 | ✅ pass |
| Pivot and breakout | The stock charges upward from the handle. | closed ₹836.60, +0.1% over the pivot, in the upper half of the day's range | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-07-14 | 15.6% | Cup without a handle: the right side ran past the left peak ₹989.75 on 2026-08-25 without a pullback of a week | no | clear uptrend, vs market, base length |
| 2026-10-07 | 18.7% | Cup without a handle: the right side ran past the left peak ₹1,090.25 on 2026-11-08 without a pullback of a week | no | vs market, rounded, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
