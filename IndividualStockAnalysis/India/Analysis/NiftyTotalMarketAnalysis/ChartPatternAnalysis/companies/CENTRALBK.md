# CENTRALBK — Central Bank of India

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 147 sessions; pivot ₹34.95 is 5.0% above the last close ₹33.28.** Does not qualify — fails clear uptrend, prior uptrend, vs market, base length, second bottom, upper half.

![weekly chart with the general market](../charts/CENTRALBK.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -13.4%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹33.28 | ₹40.92 | ₹28.26 | 18.7% | ₹31.51 | ₹31.40 | 8,819,282 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹37.33 | 2026-05-07 | ₹37.33 |
| 1st bottom | 2026-06-02 | ₹29.32 |
| middle of the W | 2026-06-17 | ₹34.48 |
| 2nd bottom +1.9% | 2026-09-02 | ₹29.89 |
| Pivot | 2026-11-23 | ₹34.95 |
| Last close | 2026-12-07 | ₹33.28 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 9.4% under the year's high ₹41.20 (2025-06-02); the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 19.3% from ₹31.30 (2026-03-30) to ₹37.33 (2026-05-07) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.4%; the stock's usual weekly range 5.6%); ranges 7.2%, 6.3%, 8.6%, 6.2%, 6.5%, 1.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-25) traded 36.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-06-19, 2026-09-18, 2026-11-20); 1 such down week(s) (2026-06-05) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 21.5% from the peak ₹37.33 (2026-05-07) to the low ₹29.32 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 21.5% against the Nifty 500's 3.9% over the same weeks: 5.4x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 7.0 months, 2026-05-07 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹29.89 (2026-09-02) is +1.9% against the first ₹29.32 (2026-06-02) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹34.48 (2026-06-17) is 7.6% below the peak ₹37.33 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | a handle formed: its high ₹34.95 (2026-11-23) is the pivot | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 10 sessions (2.0 weeks) from 2026-11-23 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹32.05 on 2026-12-04, 2.6% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 100.1% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹32.05 against the base's midpoint ₹33.33 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹32.05 against the 10-week average ₹31.18 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 8.3% from the pivot ₹34.95 (a big base: up to 15.0% allowed) | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-11-20 | Second base forming for 11 sessions; pivot ₹34.95 is 5.0% above the last close ₹33.28 (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, second length, market new lows |
| Double bottom | 2026-06-17 | Breakout on 2026-11-19 over the pivot ₹33.30 on volume +292.0% vs normal; last close ₹33.28, -0.1% from the pivot | no | clear uptrend, prior uptrend, depth, vs market |
| Double bottom | 2026-09-18 | Breakout on 2026-11-12 over the pivot ₹32.04 on volume +34.0% vs normal; last close ₹33.28, +3.9% from the pivot | no | clear uptrend, prior uptrend, base length, second bottom, breakout volume |
| Cup with handle | 2026-02-26 | Breakout on 2026-05-07 over the pivot ₹37.09 on volume -14.3% vs normal; last close ₹33.28, -10.3% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, rounded, base length, shakeout, upper half, breakout volume |
| Double bottom | 2025-10-28 | Breakout on 2026-02-25 over the pivot ₹39.75 on volume +312.0% vs normal; last close ₹33.28, -16.3% from the pivot | no | clear uptrend, prior uptrend, vs market, second bottom |
| Flat base | 2026-01-16 | Breakout on 2026-02-25 over the pivot ₹40.20 on volume +312.0% vs normal; last close ₹33.28, -17.2% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
