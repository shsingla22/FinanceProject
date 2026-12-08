# FEDFINA — Fedbank Financial Services Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-11-12 over the pivot ₹163.08 on volume +5.0% vs normal; last close ₹128.10, -21.4% from the pivot — since fallen below the base's last low.** Does not qualify — fails vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge, breakout volume.

![weekly chart with the general market](../charts/FEDFINA.png)

**The market around it.** It ranks 786 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -15.3%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹128.10 | ₹178.48 | ₹119.07 | 28.2% | ₹145.50 | ₹151.88 | 1,233,657 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹165.10 | 2026-10-19 | ₹165.10 |
| cup low −14% ₹142.30 | 2026-10-30 | ₹142.30 |
| Pivot | 2026-11-05 | ₹163.08 |
| Breakout | 2026-11-12 | ₹164.06 |
| Last close | 2026-12-07 | ₹128.10 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 7.5% under the year's high ₹178.48 (2026-01-14); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 38.7% from ₹119.07 (2026-03-09) to ₹165.10 (2026-10-19) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 2 (range ≤ 4.6%; the stock's usual weekly range 7.7%); ranges 13.2%, 6.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 85.9% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 13.8% from the left peak ₹165.10 (2026-10-19) to the low ₹142.30 (2026-10-30) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 13.8% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 13.8% against the Nifty 500's 2.8% over the same weeks: 5.0x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 2 of the cup's 3 weekly closes (66.7%) in its lower third (≤ ₹149.90) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 0.8 months, 2026-10-19 to 2026-11-12 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 5 sessions (1.0 weeks) from 2026-11-05 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹152.81 on 2026-11-06, made in its first days — no later undercut | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 37.8% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹152.81 against the base's midpoint ₹153.70 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹152.81 against the 10-week average ₹153.47 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 6.3% from the pivot ₹163.08 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹163.08 is 1.2% below the left peak ₹165.10 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +5.0% against the 50-day average on 2026-11-12 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹164.06, +0.6% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-09-07 | Breakout on 2026-10-14 over the pivot ₹156.90 on volume +174.7% vs normal; last close ₹128.10, -18.4% from the pivot | no | base length, second bottom |
| Cup with handle | 2026-07-15 | Breakout on 2026-09-07 over the pivot ₹163.25 on volume +46.7% vs normal; last close ₹128.10, -21.5% from the pivot — since fallen below the base's last low | no | vs market, base length, upper half, above 10wk |
| Cup with handle | 2026-04-28 | Breakout on 2026-05-25 over the pivot ₹159.15 on volume +225.3% vs normal; last close ₹128.10, -19.5% from the pivot — since fallen below the base's last low | no | clear uptrend, depth, vs market, rounded, base length, upper half, no wedge |
| Double bottom | 2026-04-28 | Breakout on 2026-05-25 over the pivot ₹159.15 on volume +225.3% vs normal; last close ₹128.10, -19.5% from the pivot | no | clear uptrend, depth, vs market, base length, second bottom |
| Flat base | 2026-04-28 | Breakout on 2026-05-25 over the pivot ₹161.09 on volume +225.3% vs normal; last close ₹128.10, -20.5% from the pivot — since fallen below the base's last low | no | clear uptrend, flat length |
| Cup with handle | 2025-10-07 | Breakout on 2026-01-14 over the pivot ₹167.10 on volume +461.6% vs normal; last close ₹128.10, -23.3% from the pivot — since fallen below the base's last low | no | vs market |
| Flat base | 2025-12-01 | Breakout on 2026-01-01 over the pivot ₹153.00 on volume +75.1% vs normal; last close ₹128.10, -16.3% from the pivot — since fallen below the base's last low | no | flat length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
