# GVPIL — GE POWER INDIA LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 5 sessions; pivot ₹595.20 is 4.2% above the last close ₹570.95.** Does not qualify — fails clear uptrend, vs market, rounded, base length, upper half, above 10wk.

![weekly chart with the general market](../charts/GVPIL.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 880). It ranks 880 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +59.6%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹570.95 | ₹1,084.00 | ₹270.90 | 47.3% | ₹594.03 | ₹718.69 | 184,464 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹655.00 | 2026-11-13 | ₹655.00 |
| cup low −21% ₹514.55 | 2026-11-25 | ₹514.55 |
| Pivot | 2026-12-01 | ₹595.20 |
| Last close | 2026-12-07 | ₹570.95 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 39.6% under the year's high ₹1,084.00 (2026-06-22) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 141.8% from ₹270.90 (2026-01-27) to ₹655.00 (2026-11-13) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 2 (range ≤ 6.8%; the stock's usual weekly range 11.4%); ranges 7.1%, 2.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 81.0% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 21.4% from the left peak ₹655.00 (2026-11-13) to the low ₹514.55 (2026-11-25) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 21.4% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 21.4% against the Nifty 500's 1.4% over the same weeks: 15.2x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 1 of the cup's 4 weekly closes (25.0%) in its lower third (≤ ₹561.37) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 0.8 months, 2026-11-13 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 5 sessions (1.0 weeks) from 2026-12-01 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹565.55 on 2026-12-07, 0.7% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 36.6% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹565.55 against the base's midpoint ₹584.77 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹565.55 against the 10-week average ₹594.03 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 5.0% from the pivot ₹595.20 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹595.20 is 9.1% below the left peak ₹655.00 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-08-13 | Right side of the W forming for 79 sessions; pivot ₹739.00 is 29.4% above the last close ₹570.95 | no | clear uptrend, vs market, second bottom |
| Double bottom | 2025-09-16 | Breakout on 2026-02-12 over the pivot ₹376.45 on volume +1297.2% vs normal; last close ₹570.95, +51.7% from the pivot | no | clear uptrend, vs market, second bottom |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
