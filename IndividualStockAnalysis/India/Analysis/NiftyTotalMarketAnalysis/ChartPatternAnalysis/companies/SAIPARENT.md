# SAIPARENT — SAI PARENTERALS LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 25 sessions; pivot ₹525.70 is 12.9% above the last close ₹465.50 (another base of the same kind, from 2026-08-10, forming too).** Does not qualify — fails clear uptrend, vs market, base length.

![weekly chart with the general market](../charts/SAIPARENT.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,142). It ranks 1,142 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +14.7%, Nifty 500 +15.8%, Nifty Microcap 250 +26.3%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹465.50 | ₹706.00 | ₹400.00 | 34.1% | ₹484.01 | ₹523.88 | 159,755 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹536.95 | 2026-11-02 | ₹536.95 |
| 1st bottom | 2026-11-04 | ₹460.20 |
| middle of the W | 2026-11-16 | ₹525.70 |
| 2nd bottom -0.7% | 2026-11-26 | ₹457.05 |
| Pivot | 2026-11-16 | ₹525.70 |
| Last close | 2026-12-07 | ₹465.50 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 23.9% under the year's high ₹706.00 (2026-07-02) — a lower high: the stock was not rising into the base | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 34.2% from ₹400.00 (2026-04-02) to ₹536.95 (2026-11-02) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 3 (range ≤ 5.2%; the stock's usual weekly range 8.6%); ranges 7.5%, 4.7%, 4.2% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 45.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 14.9% from the peak ₹536.95 (2026-11-02) to the low ₹457.05 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 14.9% against the Nifty 500's 1.4% over the same weeks: 10.5x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 1.1 months, 2026-11-02 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹457.05 (2026-11-26) is -0.7% against the first ₹460.20 (2026-11-04) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹525.70 (2026-11-16) is 2.1% below the peak ₹536.95 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹525.70 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-09-30 | Flat base forming for 46 sessions; pivot ₹539.95 is 16.0% above the last close ₹465.50 | no | clear uptrend, flat depth |
| Ascending base | 2026-10-06 | Ascending base forming for 43 sessions; pivot ₹536.95 is 15.3% above the last close ₹465.50 | no | clear uptrend, higher lows, market pullbacks |
| Base on top of base | 2026-06-04 | Breakout on 2026-06-23 over the pivot ₹599.00 on volume +17.9% vs normal; last close ₹465.50, -22.3% from the pivot — since fallen below the base's last low | no | second length, market new lows, breakout volume |
| Double bottom | 2026-04-17 | Breakout on 2026-06-04 over the pivot ₹524.50; last close ₹465.50, -11.2% from the pivot | no | vs market, base length, second bottom |
| Ascending base | 2026-04-17 | Breakout on 2026-06-04 over the pivot ₹543.20; last close ₹465.50, -14.3% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | three pullbacks, market pullbacks |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
