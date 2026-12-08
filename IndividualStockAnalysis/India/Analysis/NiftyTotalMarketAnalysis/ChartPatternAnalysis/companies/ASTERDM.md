# ASTERDM — Aster DM Quality Care Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 9 sessions; pivot ₹802.80 is 4.7% above the last close ₹767.00.** Does not qualify — fails vs market, rounded, upper half.

![weekly chart with the general market](../charts/ASTERDM.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +14.5%, Nifty 500 +1.3%, Nifty Midcap 150 +2.0%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹767.00 | ₹891.30 | ₹519.10 | 14.0% | ₹724.71 | ₹762.78 | 1,353,427 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹891.30 | 2026-08-10 | ₹891.30 |
| cup low −28% ₹638.00 | 2026-10-23 | ₹638.00 |
| Pivot | 2026-11-25 | ₹802.80 |
| Last close | 2026-12-07 | ₹767.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 71.7% from ₹519.10 (2026-02-04) to ₹891.30 (2026-08-10) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 3 (range ≤ 3.6%; the stock's usual weekly range 6.1%); ranges 6.6%, 6.8%, 2.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 22.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 28.4% from the left peak ₹891.30 (2026-08-10) to the low ₹638.00 (2026-10-23) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 28.4% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 28.4% against the Nifty 500's 9.8% over the same weeks: 2.9x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 5 of the cup's 16 weekly closes (31.2%) in its lower third (≤ ₹722.43) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 3.9 months, 2026-08-10 to 2026-12-07 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 9 sessions (1.8 weeks) from 2026-11-25 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹725.10 on 2026-12-02, 3.6% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 50.3% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹725.10 against the base's midpoint ₹764.65 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹725.10 against the 10-week average ₹715.75 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 9.7% from the pivot ₹802.80 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹802.80 is 9.9% below the left peak ₹891.30 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Ascending base | 2026-03-30 | Ascending base forming for 171 sessions; pivot ₹802.80 is 4.7% above the last close ₹767.00 | no | three pullbacks, market pullbacks |
| Base on top of base | 2026-06-10 | Breakout on 2026-08-05 over the pivot ₹839.40 on volume +89.2% vs normal; last close ₹767.00, -8.6% from the pivot (the same base also meets the flat base rules) | no | market new lows |
| Base on top of base | 2026-05-04 | Breakout on 2026-06-09 over the pivot ₹785.00 on volume +134.3% vs normal; last close ₹767.00, -2.3% from the pivot (the same base also meets the flat base rules) | no | market new lows |
| Cup with handle | 2025-10-23 | Breakout on 2026-04-27 over the pivot ₹709.60 on volume +156.5% vs normal; last close ₹767.00, +8.1% from the pivot | no | vs market, rounded, shakeout, no wedge |
| Base on top of base | 2026-03-06 | Breakout on 2026-04-27 over the pivot ₹709.60 on volume +156.5% vs normal; last close ₹767.00, +8.1% from the pivot (the same base also meets the flat base rules) | no | clear uptrend |
| Ascending base | 2026-01-22 | Breakout on 2026-04-24 over the pivot ₹695.80 on volume +47.1% vs normal; last close ₹767.00, +10.2% from the pivot | no | clear uptrend, three pullbacks, higher lows, market pullbacks |
| Double bottom | 2026-01-07 | Breakout on 2026-02-11 over the pivot ₹586.90 on volume +341.3% vs normal; last close ₹767.00, +30.7% from the pivot | no | clear uptrend, vs market, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
