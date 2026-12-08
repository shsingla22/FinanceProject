# BHARATCOAL — BHARAT COKING COAL LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 73 sessions; pivot ₹33.67 is 11.4% above the last close ₹30.23.** Does not qualify — fails clear uptrend, prior uptrend, depth, second bottom, handle length, upper half, above 10wk, handle drop.

![weekly chart with the general market](../charts/BHARATCOAL.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 459). Its size segment is the Nifty Smallcap 250. Over the last year: the stock -25.5%, Nifty 500 +3.7%, Nifty Smallcap 250 +13.2%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹30.23 | ₹45.09 | ₹28.92 | 33.0% | ₹30.80 | ₹34.32 | 6,675,996 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹35.70 | 2026-08-21 | ₹35.70 |
| 1st bottom | 2026-09-01 | ₹33.26 |
| middle of the W | 2026-09-02 | ₹34.83 |
| 2nd bottom -4.4% | 2026-09-16 | ₹31.81 |
| Pivot | 2026-09-29 | ₹33.67 |
| Last close | 2026-12-07 | ₹30.23 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 20.8% under the year's high ₹45.09 (2026-01-19) — a lower high: the stock was not rising into the base | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 20.0% from ₹29.74 (2026-03-30) to ₹35.70 (2026-08-21) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 3 tight week(s) of the last 6 (range ≤ 4.9%; the stock's usual weekly range 8.1%); ranges 7.3%, 2.9%, 4.4%, 7.9%, 5.8%, 0.9% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-18) traded 51.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-16); 1 such down week(s) (2026-10-30) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 10.9% from the peak ₹35.70 (2026-08-21) to the low ₹31.81 | ❌ **fail** |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 10.9% against the Nifty 500's 4.8% over the same weeks: 2.3x | ✅ pass |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 3.5 months, 2026-08-21 to 2026-12-07 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹31.81 (2026-09-16) is -4.4% against the first ₹33.26 (2026-09-01) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹34.83 (2026-09-02) is 2.4% below the peak ₹35.70 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | a handle formed: its high ₹33.67 (2026-09-29) is the pivot | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 47 sessions (9.4 weeks) from 2026-09-29 | ❌ **fail** |
| Handle · core | The handle has a downward shakeout. | low ₹28.92 on 2026-10-23, 7.2% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 38.0% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹28.92 against the base's midpoint ₹33.76 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹28.92 against the 10-week average ₹32.48 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 14.1% from the pivot ₹33.67 | ❌ **fail** |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-08-21 | Flat base forming for 73 sessions; pivot ₹35.70 is 18.1% above the last close ₹30.23 | no | clear uptrend, prior uptrend, flat depth, sideways |
| Base on top of base | 2026-05-29 | Breakout on 2026-06-18 over the pivot ₹42.50 on volume +437.3% vs normal; last close ₹30.23, -28.9% from the pivot — since fallen below the base's last low | no | second length, market new lows |
| Cup with handle | 2026-03-13 | Breakout on 2026-05-15 over the pivot ₹36.99 on volume +1510.6% vs normal; last close ₹30.23, -18.3% from the pivot — since fallen below the base's last low | no | vs market, rounded, base length, upper half, above 10wk, handle drop |
| Flat base | 2026-04-16 | Breakout on 2026-05-15 over the pivot ₹36.99 on volume +1510.6% vs normal; last close ₹30.23, -18.3% from the pivot — since fallen below the base's last low | no | flat length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
