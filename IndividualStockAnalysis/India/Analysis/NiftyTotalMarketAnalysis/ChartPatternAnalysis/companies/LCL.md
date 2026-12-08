# LCL — LOHIA CORP LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Breakout on 2026-10-06 over the pivot ₹609.40; last close ₹467.90, -23.2% from the pivot — since fallen below the base's last low.** Does not qualify — fails vs market, base length, second bottom, upper half, above 10wk.

![weekly chart with the general market](../charts/LCL.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 750). Its size segment is the Nifty Microcap 250. Over the last year: the stock -5.4%, Nifty 500 +3.8%, Nifty Microcap 250 +0.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹467.90 | ₹680.70 | ₹424.40 | 31.3% | ₹521.54 | — | 504,007 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹604.70 | 2026-08-26 | ₹604.70 |
| 1st bottom | 2026-09-01 | ₹532.00 |
| middle of the W | 2026-09-04 | ₹598.00 |
| 2nd bottom -5.2% | 2026-09-16 | ₹504.40 |
| Pivot | 2026-09-25 | ₹609.40 |
| Breakout | 2026-10-06 | ₹627.55 |
| Last close | 2026-12-07 | ₹467.90 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | only 19 sessions of history before the left peak | — n/a |
| General · core | Look for at least a 30% increase in the prior uptrend. | only 19 sessions of history before the left peak | — n/a |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | too little history for the stock's usual weekly range | — n/a |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-18) traded 57.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 16.6% from the peak ₹604.70 (2026-08-26) to the low ₹504.40 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 16.6% against the Nifty 500's 4.6% over the same weeks: 3.6x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 1.3 months, 2026-08-26 to 2026-10-06 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹504.40 (2026-09-16) is -5.2% against the first ₹532.00 (2026-09-01) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹598.00 (2026-09-04) is 1.1% below the peak ₹604.70 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | a handle formed: its high ₹609.40 (2026-09-25) is the pivot | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 6 sessions (1.2 weeks) from 2026-09-25 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹537.25 on 2026-10-01, 4.8% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | — | — n/a |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹537.25 against the base's midpoint ₹554.55 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹537.25 against the 10-week average ₹555.81 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 11.8% from the pivot ₹609.40 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | — | — n/a |
| Pivot and breakout | The stock charges upward from the base. | closed ₹627.55, +3.0% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-08-26 | Breakout on 2026-10-06 over the pivot ₹609.40; last close ₹467.90, -23.2% from the pivot — since fallen below the base's last low | no | flat depth |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
