# RISHABH — RISHABH INSTRUMENTS LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 60 sessions; pivot ₹728.80 is 31.3% above the last close ₹555.10.** Does not qualify — fails vs market.

![weekly chart with the general market](../charts/RISHABH.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,056). It ranks 1,056 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +32.1%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹555.10 | ₹852.00 | ₹315.00 | 34.8% | ₹623.44 | ₹636.30 | 192,528 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹852.00 | 2026-09-09 | ₹852.00 |
| 1st bottom | 2026-10-09 | ₹621.20 |
| middle of the W | 2026-10-21 | ₹728.80 |
| 2nd bottom -3.3% | 2026-11-04 | ₹601.00 |
| Pivot | 2026-10-21 | ₹728.80 |
| Last close | 2026-12-07 | ₹555.10 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 170.5% from ₹315.00 (2026-01-27) to ₹852.00 (2026-09-09) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 6.5%; the stock's usual weekly range 10.9%); ranges 9.4%, 6.4%, 9.5%, 6.8%, 7.3%, 5.4% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 26.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 29.5% from the peak ₹852.00 (2026-09-09) to the low ₹601.00 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 29.5% against the Nifty 500's 6.7% over the same weeks: 4.4x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 2.9 months, 2026-09-09 to 2026-12-07 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹601.00 (2026-11-04) is -3.3% against the first ₹621.20 (2026-10-09) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹728.80 (2026-10-21) is 14.5% below the peak ₹852.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹728.80 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-08-17 | Breakout on 2026-09-02 over the pivot ₹729.85 on volume +263.3% vs normal; last close ₹555.10, -23.9% from the pivot — since fallen below the base's last low | no | second length, market new lows |
| Double bottom | 2026-07-06 | Breakout on 2026-08-17 over the pivot ₹692.70 on volume +435.3% vs normal; last close ₹555.10, -19.9% from the pivot | no | vs market, base length |
| Base on top of base | 2026-07-02 | Breakout on 2026-08-17 over the pivot ₹692.80 on volume +435.3% vs normal; last close ₹555.10, -19.9% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | market new lows |
| Flat base | 2026-05-26 | Breakout on 2026-07-02 over the pivot ₹609.00 on volume +466.7% vs normal; last close ₹555.10, -8.9% from the pivot | no | flat depth, sideways |
| Base on top of base | 2026-04-22 | Breakout on 2026-05-08 over the pivot ₹515.00 on volume +262.0% vs normal; last close ₹555.10, +7.8% from the pivot | no | short advance, second length, market new lows |
| Double bottom | 2026-02-18 | Breakout on 2026-04-08 over the pivot ₹412.00 on volume +97.3% vs normal; last close ₹555.10, +34.7% from the pivot | no | base length, second bottom |
| Double bottom | 2025-11-19 | Breakout on 2026-01-01 over the pivot ₹419.40 on volume +245.6% vs normal; last close ₹555.10, +32.4% from the pivot | no | vs market, base length, second bottom, upper half, above 10wk, no wedge, handle drop |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
