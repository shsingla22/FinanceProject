# BORORENEW — Borosil Renewables Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 265 sessions; pivot ₹669.90 is 66.2% above the last close ₹403.15.** Does not qualify — fails vs market, base length.

![weekly chart with the general market](../charts/BORORENEW.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -28.7%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹403.15 | ₹669.90 | ₹358.95 | 39.8% | ₹401.66 | ₹494.98 | 604,293 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹721.00 | 2025-11-12 | ₹721.00 |
| 1st bottom | 2026-03-30 | ₹374.40 |
| middle of the W | 2026-07-10 | ₹669.90 |
| 2nd bottom -1.4% | 2026-11-02 | ₹369.00 |
| Pivot | 2026-07-10 | ₹669.90 |
| Last close | 2026-12-07 | ₹403.15 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 70.1% from ₹423.75 (2024-11-21) to ₹721.00 (2025-11-12) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 5.4%; the stock's usual weekly range 9.1%); ranges 13.8%, 5.7%, 13.3%, 5.5%, 14.0%, 2.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 10.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08, 2026-12-04); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 48.8% from the peak ₹721.00 (2025-11-12) to the low ₹369.00 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 48.8% against the Nifty 500's 14.8% over the same weeks: 3.3x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 12.8 months, 2025-11-12 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹369.00 (2026-11-02) is -1.4% against the first ₹374.40 (2026-03-30) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹669.90 (2026-07-10) is 7.1% below the peak ₹721.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹669.90 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-11 | Flat base forming for 18 sessions; pivot ₹431.80 is 7.1% above the last close ₹403.15 | no | clear uptrend, prior uptrend, flat length, flat depth |
| Base on top of base | 2026-06-18 | Breakout on 2026-07-09 over the pivot ₹631.90 on volume +529.0% vs normal; last close ₹403.15, -36.2% from the pivot — since fallen below the base's last low | no | clear uptrend, second length, market new lows |
| Flat base | 2026-05-08 | Breakout on 2026-06-17 over the pivot ₹574.70 on volume +62.6% vs normal; last close ₹403.15, -29.9% from the pivot — since fallen below the base's last low | no | clear uptrend, flat depth |
| Double bottom | 2026-05-08 | Breakout on 2026-06-03 over the pivot ₹533.65 on volume +1388.5% vs normal; last close ₹403.15, -24.5% from the pivot | no | clear uptrend, vs market, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
