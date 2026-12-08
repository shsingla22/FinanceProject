# VOLTAS — Voltas Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 9 sessions; pivot ₹1,262.40 is 4.8% above the last close ₹1,204.80.** Does not qualify — fails clear uptrend, prior uptrend, vs market, rounded, upper half.

![weekly chart with the general market](../charts/VOLTAS.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock -11.4%, Nifty 500 +1.3%, Nifty Midcap 150 +2.0%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,204.80 | ₹1,582.50 | ₹930.50 | 23.9% | ₹1,105.15 | ₹1,200.60 | 1,218,866 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹1,403.00 | 2026-07-16 | ₹1,403.00 |
| cup low −34% ₹930.50 | 2026-10-28 | ₹930.50 |
| Pivot | 2026-11-25 | ₹1,262.40 |
| Last close | 2026-12-07 | ₹1,204.80 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 11.3% under the year's high ₹1,582.50 (2026-02-27) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 18.2% from ₹1,186.80 (2026-04-02) to ₹1,403.00 (2026-07-16) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 4 (range ≤ 3.6%; the stock's usual weekly range 6.1%); ranges 10.9%, 7.5%, 6.7%, 1.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 78.1% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-30, 2026-11-20); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 33.7% from the left peak ₹1,403.00 (2026-07-16) to the low ₹930.50 (2026-10-28) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 33.7% deep | ❌ **fail** |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 33.7% against the Nifty 500's 10.0% over the same weeks: 3.4x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 6 of the cup's 19 weekly closes (31.6%) in its lower third (≤ ₹1,088.00) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 4.7 months, 2026-07-16 to 2026-12-07 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 9 sessions (1.8 weeks) from 2026-11-25 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹1,163.30 on 2026-12-01, 0.8% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 57.3% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹1,163.30 against the base's midpoint ₹1,166.75 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹1,163.30 against the 10-week average ₹1,088.95 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows rising, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 7.9% from the pivot ₹1,262.40 (a big base: up to 15.0% allowed) | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹1,262.40 is 10.0% below the left peak ₹1,403.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-01-07 | Breakout on 2026-02-12 over the pivot ₹1,530.00 on volume +106.6% vs normal; last close ₹1,204.80, -21.3% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, on top |
| Base on top of base | 2025-09-02 | Breakout on 2026-01-05 over the pivot ₹1,470.00 on volume +84.2% vs normal; last close ₹1,204.80, -18.0% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, market new lows |
| Cup with handle | 2025-09-04 | Breakout on 2026-01-02 over the pivot ₹1,425.90 on volume +34.3% vs normal; last close ₹1,204.80, -15.5% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, vs market, rounded, upper half, above 10wk, breakout volume |
| Double bottom | 2025-09-04 | Breakout on 2026-01-02 over the pivot ₹1,425.90 on volume +34.3% vs normal; last close ₹1,204.80, -15.5% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, vs market, upper half, above 10wk, breakout volume |
| Double bottom | 2025-10-23 | Breakout on 2026-01-02 over the pivot ₹1,425.90 on volume +34.3% vs normal; last close ₹1,204.80, -15.5% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, vs market, base length, second bottom, upper half, above 10wk, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
