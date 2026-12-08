# CAPILLARY — Capillary Technologies India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 42 sessions; pivot ₹609.95 is 20.6% above the last close ₹505.95.** Does not qualify — fails clear uptrend, prior uptrend, vs market, rounded, handle length, upper half, above 10wk, handle drop.

![weekly chart with the general market](../charts/CAPILLARY.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -19.2%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹505.95 | ₹742.00 | ₹438.15 | 31.8% | ₹523.69 | ₹515.27 | 270,928 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹597.40 | 2026-08-05 | ₹597.40 |
| cup low −27% ₹438.15 | 2026-09-09 | ₹438.15 |
| Pivot | 2026-10-07 | ₹609.95 |
| Last close | 2026-12-07 | ₹505.95 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 25.2% under the year's high ₹798.95 (2025-11-26) — a lower high: the stock was not rising into the base | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 28.7% from ₹464.25 (2026-03-27) to ₹597.40 (2026-08-05) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 3 tight week(s) of the last 6 (range ≤ 4.9%; the stock's usual weekly range 8.1%); ranges 14.0%, 3.9%, 8.4%, 5.3%, 3.5%, 1.2% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-11) traded 32.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 26.7% from the left peak ₹597.40 (2026-08-05) to the low ₹438.15 (2026-09-09) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 26.7% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 26.7% against the Nifty 500's 3.3% over the same weeks: 8.1x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 3 of the cup's 8 weekly closes (37.5%) in its lower third (≤ ₹491.23) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 4.1 months, 2026-08-05 to 2026-12-07 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 42 sessions (8.4 weeks) from 2026-10-07 | ❌ **fail** |
| Handle · core | The handle has a downward shakeout. | low ₹484.50 on 2026-11-02, 12.1% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 4.5% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹484.50 against the base's midpoint ₹517.77 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹484.50 against the 10-week average ₹527.86 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 20.6% from the pivot ₹609.95 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹609.95 is -2.1% ABOVE the left peak ₹597.40 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-05-07 | Breakout on 2026-07-27 over the pivot ₹529.80 on volume +3356.4% vs normal; last close ₹505.95, -4.5% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, upper half, above 10wk |
| Double bottom | 2026-06-12 | Breakout on 2026-07-27 over the pivot ₹529.80 on volume +3356.4% vs normal; last close ₹505.95, -4.5% from the pivot | no | clear uptrend, prior uptrend, vs market, base length |
| Cup with handle | 2025-11-26 | Breakout on 2025-12-11 over the pivot ₹724.80; last close ₹505.95, -30.2% from the pivot — since fallen below the base's last low | no | vs market, rounded, base length, upper half, handle drop |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
