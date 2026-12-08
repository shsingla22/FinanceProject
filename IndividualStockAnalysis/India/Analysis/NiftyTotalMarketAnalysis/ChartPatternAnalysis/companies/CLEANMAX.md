# CLEANMAX — CLEAN MAX ENVIRO EN SOL L

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 114 sessions; pivot ₹1,481.00 is 14.9% above the last close ₹1,289.30.** Does not qualify — fails vs market.

![weekly chart with the general market](../charts/CLEANMAX.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 423). Its size segment is the Nifty Smallcap 250. Over the last year: the stock +48.6%, Nifty 500 +6.1%, Nifty Smallcap 250 +16.4%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,289.30 | ₹1,536.00 | ₹727.10 | 16.1% | ₹1,263.05 | ₹1,284.84 | 648,323 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹1,536.00 | 2026-06-24 | ₹1,536.00 |
| 1st bottom | 2026-08-26 | ₹1,171.00 |
| middle of the W | 2026-09-23 | ₹1,481.00 |
| 2nd bottom -2.3% | 2026-10-26 | ₹1,143.50 |
| Pivot | 2026-09-23 | ₹1,481.00 |
| Last close | 2026-12-07 | ₹1,289.30 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 111.3% from ₹727.10 (2026-03-30) to ₹1,536.00 (2026-06-24) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 3 tight week(s) of the last 6 (range ≤ 6.8%; the stock's usual weekly range 11.3%); ranges 23.7%, 8.8%, 8.8%, 3.8%, 5.9%, 2.5% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-17) traded 21.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 25.6% from the peak ₹1,536.00 (2026-06-24) to the low ₹1,143.50 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 25.6% against the Nifty 500's 10.0% over the same weeks: 2.6x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 5.5 months, 2026-06-24 to 2026-12-07 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹1,143.50 (2026-10-26) is -2.3% against the first ₹1,171.00 (2026-08-26) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹1,481.00 (2026-09-23) is 3.6% below the peak ₹1,536.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹1,481.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-13 | Flat base forming for 16 sessions; pivot ₹1,345.40 is 4.4% above the last close ₹1,289.30 | no | clear uptrend, flat length |
| Cup with handle | 2026-05-14 | Breakout on 2026-06-22 over the pivot ₹1,421.20 on volume +336.7% vs normal; last close ₹1,289.30, -9.3% from the pivot | no | vs market, rounded, base length, shakeout, upper half, no wedge, handle drop |
| High tight flag | 2026-05-14 | Breakout on 2026-06-22 over the pivot ₹1,421.20 on volume +336.7% vs normal; last close ₹1,289.30, -9.3% from the pivot | no | pole gain, flag volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
