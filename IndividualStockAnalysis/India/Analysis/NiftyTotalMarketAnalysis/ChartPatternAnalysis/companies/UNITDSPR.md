# UNITDSPR — United Spirits Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-11-19 over the pivot ₹1,455.00 on volume +46.2% vs normal; last close ₹1,477.00, +1.5% from the pivot.** Does not qualify — fails prior uptrend, rounded, shakeout, no wedge.

![weekly chart with the general market](../charts/UNITDSPR.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +2.1%, Nifty 500 +1.3%, Nifty Midcap 150 +2.0%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,477.00 | ₹1,563.40 | ₹1,210.80 | 5.5% | ₹1,404.81 | ₹1,402.45 | 1,042,375 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹1,563.40 | 2026-08-21 | ₹1,563.40 |
| cup low −22% ₹1,217.50 | 2026-10-28 | ₹1,217.50 |
| Pivot | 2026-11-11 | ₹1,455.00 |
| Breakout | 2026-11-19 | ₹1,460.00 |
| Last close | 2026-12-07 | ₹1,477.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 29.1% from ₹1,210.80 (2026-04-07) to ₹1,563.40 (2026-08-21) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 2.8%; the stock's usual weekly range 4.7%); ranges 7.4%, 3.9%, 6.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 63.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-30); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 22.1% from the left peak ₹1,563.40 (2026-08-21) to the low ₹1,217.50 (2026-10-28) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 22.1% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 22.1% against the Nifty 500's 9.2% over the same weeks: 2.4x | ✅ pass |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 1 of the cup's 12 weekly closes (8.3%) in its lower third (≤ ₹1,332.80) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 3.0 months, 2026-08-21 to 2026-11-19 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 6 sessions (1.2 weeks) from 2026-11-11 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹1,399.80 on 2026-11-12, made in its first days — no later undercut | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 23.1% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹1,399.80 against the base's midpoint ₹1,390.45 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹1,399.80 against the 10-week average ₹1,369.35 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 3.8% from the pivot ₹1,455.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹1,455.00 is 6.9% below the left peak ₹1,563.40 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +46.2% against the 50-day average on 2026-11-19 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,460.00, +0.3% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-11-04 | Breakout on 2026-11-19 over the pivot ₹1,455.00 on volume +46.2% vs normal; last close ₹1,477.00, +1.5% from the pivot | no | prior uptrend, second length, market new lows |
| Double bottom | 2026-08-21 | Breakout on 2026-11-04 over the pivot ₹1,404.50 on volume -46.4% vs normal; last close ₹1,477.00, +5.2% from the pivot | no | prior uptrend, base length, second bottom, upper half, above 10wk, handle drop, breakout volume |
| Base on top of base | 2026-07-07 | Breakout on 2026-07-24 over the pivot ₹1,441.00 on volume +314.4% vs normal; last close ₹1,477.00, +2.5% from the pivot | no | clear uptrend, prior uptrend, second length, market new lows |
| Cup with handle | 2026-02-18 | Breakout on 2026-07-06 over the pivot ₹1,414.40 on volume +47.1% vs normal; last close ₹1,477.00, +4.4% from the pivot | no | clear uptrend, prior uptrend, rounded, handle length, upper half, above 10wk, no wedge, handle drop |
| Base on top of base | 2026-04-22 | Breakout on 2026-07-06 over the pivot ₹1,414.40 on volume +47.1% vs normal; last close ₹1,477.00, +4.4% from the pivot | no | clear uptrend, prior uptrend, market new lows |
| Double bottom | 2026-04-27 | Breakout on 2026-06-18 over the pivot ₹1,342.10 on volume +151.3% vs normal; last close ₹1,477.00, +10.1% from the pivot | no | clear uptrend, prior uptrend, vs market, base length |
| Double bottom | 2026-02-18 | Breakout on 2026-04-21 over the pivot ₹1,345.40 on volume +102.2% vs normal; last close ₹1,477.00, +9.8% from the pivot | no | clear uptrend, prior uptrend, base length, second bottom |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
