# TVSHLTD — TVS HOLDINGS LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-02-11 over the pivot ₹15,700.00 on volume -3.2% vs normal; last close ₹12,447.00, -20.7% from the pivot — since fallen below the base's last low.** Does not qualify — fails vs market, rounded, base length, shakeout, no wedge, breakout volume.

![weekly chart with the general market](../charts/TVSHLTD.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 313). Its size segment is the Nifty Smallcap 250. Over the last year: the stock -13.2%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.4%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹12,447.00 | ₹15,800.00 | ₹10,790.00 | 21.2% | ₹12,398.50 | ₹13,195.27 | 22,391 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹15,390.00 | 2026-01-08 | ₹15,390.00 |
| cup low −15% ₹13,071.00 | 2026-01-27 | ₹13,071.00 |
| Pivot | 2026-02-03 | ₹15,700.00 |
| Breakout | 2026-02-11 | ₹15,738.00 |
| Last close | 2026-12-07 | ₹12,447.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 5.6% under the year's high ₹16,297.00 (2025-11-18); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 95.9% from ₹7,855.25 (2025-02-28) to ₹15,390.00 (2026-01-08) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 4.2%; the stock's usual weekly range 7.0%); ranges 15.3%, 9.3%, 6.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-01-23) traded 38.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 15.1% from the left peak ₹15,390.00 (2026-01-08) to the low ₹13,071.00 (2026-01-27) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 15.1% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 15.1% against the Nifty 500's 4.1% over the same weeks: 3.7x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 1 of the cup's 4 weekly closes (25.0%) in its lower third (≤ ₹13,844.00) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 1.1 months, 2026-01-08 to 2026-02-11 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 6 sessions (1.2 weeks) from 2026-02-03 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹14,753.00 on 2026-02-04, made in its first days — no later undercut | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 79.5% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹14,753.00 against the base's midpoint ₹14,230.50 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹14,753.00 against the 10-week average ₹14,485.50 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 6.0% from the pivot ₹15,700.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹15,700.00 is -2.0% ABOVE the left peak ₹15,390.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | -3.2% against the 50-day average on 2026-02-11 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹15,738.00, +0.2% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2025-11-18 | Breakout on 2026-02-11 over the pivot ₹15,700.00 on volume -3.2% vs normal; last close ₹12,447.00, -20.7% from the pivot — since fallen below the base's last low | no | vs market, shakeout, no wedge, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
