# THEJO — THEJO ENGINEERING LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 18 sessions; pivot ₹2,144.80 is 7.5% above the last close ₹1,995.10.** Does not qualify — fails vs market, rounded, base length, shakeout, upper half, above 10wk.

![weekly chart with the general market](../charts/THEJO.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,113). It ranks 1,113 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +20.5%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,995.10 | ₹2,286.60 | ₹1,443.60 | 12.8% | ₹1,991.34 | ₹1,958.76 | 5,704 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹2,250.00 | 2026-09-15 | ₹2,250.00 |
| cup low −19% ₹1,816.60 | 2026-10-26 | ₹1,816.60 |
| Pivot | 2026-11-11 | ₹2,144.80 |
| Last close | 2026-12-07 | ₹1,995.10 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 1.6% under the year's high ₹2,286.60 (2026-08-11); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 55.9% from ₹1,443.60 (2026-04-02) to ₹2,250.00 (2026-09-15) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 4.0%; the stock's usual weekly range 6.7%); ranges 10.9%, 11.2%, 6.3%, 5.2%, 2.9%, 4.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 52.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 19.3% from the left peak ₹2,250.00 (2026-09-15) to the low ₹1,816.60 (2026-10-26) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 19.3% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 19.3% against the Nifty 500's 6.6% over the same weeks: 2.9x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 2 of the cup's 7 weekly closes (28.6%) in its lower third (≤ ₹1,961.07) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 2.7 months, 2026-09-15 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 18 sessions (3.6 weeks) from 2026-11-11 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹1,930.00 on 2026-11-17, -0.1% under its first days' low | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 48.4% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹1,930.00 against the base's midpoint ₹2,033.30 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹1,930.00 against the 10-week average ₹2,031.45 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 10.0% from the pivot ₹2,144.80 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹2,144.80 is 4.7% below the left peak ₹2,250.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-11-11 | Handle forming for 11 sessions; pivot ₹2,059.00 is 3.2% above the last close ₹1,995.10 | no | depth, vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge |
| Double bottom | 2026-11-11 | Right side of the W forming for 18 sessions; pivot ₹2,059.00 is 3.2% above the last close ₹1,995.10 | no | depth, vs market, base length, second bottom |
| Flat base | 2026-11-11 | Flat base forming for 18 sessions; pivot ₹2,144.80 is 7.5% above the last close ₹1,995.10 | no | flat length |
| Base on top of base | 2026-08-07 | Second base forming for 83 sessions; pivot ₹2,286.60 is 14.6% above the last close ₹1,995.10 | no | clear uptrend, on top |
| Base on top of base | 2026-11-12 | Second base forming for 17 sessions; pivot ₹2,132.80 is 6.9% above the last close ₹1,995.10 | no | second length, market new lows |
| Double bottom | 2026-08-11 | Breakout on 2026-11-12 over the pivot ₹2,094.50 on volume -29.1% vs normal; last close ₹1,995.10, -4.7% from the pivot | no | breakout volume |
| Flat base | 2026-07-01 | Breakout on 2026-07-31 over the pivot ₹2,036.50 on volume +810.3% vs normal; last close ₹1,995.10, -2.0% from the pivot | no | clear uptrend, flat length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
