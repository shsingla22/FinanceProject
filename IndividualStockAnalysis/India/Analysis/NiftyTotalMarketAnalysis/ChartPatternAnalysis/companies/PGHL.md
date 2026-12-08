# PGHL — PROCTER & GAMBLE HEALTH L

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 25 sessions; pivot ₹6,036.50 is 3.9% above the last close ₹5,810.00.** Does not qualify — fails clear uptrend, prior uptrend, vs market, rounded, base length, above 10wk.

![weekly chart with the general market](../charts/PGHL.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 618). Its size segment is the Nifty Microcap 250. Over the last year: the stock -0.1%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹5,810.00 | ₹6,975.00 | ₹4,707.00 | 16.7% | ₹5,554.90 | ₹5,878.13 | 14,745 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹5,880.00 | 2026-09-29 | ₹5,880.00 |
| cup low −19% ₹4,735.00 | 2026-10-23 | ₹4,735.00 |
| Pivot | 2026-11-02 | ₹6,036.50 |
| Last close | 2026-12-07 | ₹5,810.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 15.7% under the year's high ₹6,975.00 (2026-07-15) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 24.9% from ₹4,707.00 (2026-04-06) to ₹5,880.00 (2026-09-29) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 2.5%; the stock's usual weekly range 4.1%); ranges 9.6%, 4.4%, 8.2%, 5.4%, 3.5%, 2.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 52.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 19.5% from the left peak ₹5,880.00 (2026-09-29) to the low ₹4,735.00 (2026-10-23) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 19.5% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 19.5% against the Nifty 500's 3.8% over the same weeks: 5.1x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 1 of the cup's 5 weekly closes (20.0%) in its lower third (≤ ₹5,116.67) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 2.3 months, 2026-09-29 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 25 sessions (5.0 weeks) from 2026-11-02 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹5,360.50 on 2026-11-18, 4.5% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 53.0% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹5,360.50 against the base's midpoint ₹5,307.50 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹5,360.50 against the 10-week average ₹5,439.05 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows rising, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 11.2% from the pivot ₹6,036.50 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹6,036.50 is -2.7% ABOVE the left peak ₹5,880.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-11-02 | Handle forming for 9 sessions; pivot ₹5,914.50 is 1.8% above the last close ₹5,810.00 | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length, shakeout, upper half, no wedge |
| Flat base | 2026-09-29 | Flat base forming for 47 sessions; pivot ₹6,036.50 is 3.9% above the last close ₹5,810.00 | no | clear uptrend, prior uptrend, flat depth, sideways |
| Base on top of base | 2026-05-27 | Breakout on 2026-07-10 over the pivot ₹6,765.00 on volume +194.8% vs normal; last close ₹5,810.00, -14.1% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, short advance, market new lows |
| Flat base | 2026-02-11 | Breakout on 2026-05-25 over the pivot ₹5,685.00 on volume +6.1% vs normal; last close ₹5,810.00, +2.2% from the pivot | no | clear uptrend, prior uptrend, flat depth, breakout volume |
| Cup with handle | 2026-02-11 | Breakout on 2026-05-21 over the pivot ₹5,420.00 on volume +44.0% vs normal; last close ₹5,810.00, +7.2% from the pivot | no | clear uptrend, prior uptrend, upper half |
| Double bottom | 2026-01-06 | Breakout on 2026-05-21 over the pivot ₹5,420.00 on volume +44.0% vs normal; last close ₹5,810.00, +7.2% from the pivot | no | clear uptrend, prior uptrend, vs market, second bottom, upper half |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
