# GSPCROP — GSP CROP SCIENCE LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-08-24 over the pivot ₹607.80 on volume +50.4% vs normal; last close ₹494.15, -18.7% from the pivot — since fallen below the base's last low.** Does not qualify — fails short advance, second length, market new lows.

![weekly chart with the general market](../charts/GSPCROP.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,124). It ranks 1,124 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +38.7%, Nifty 500 +15.0%, Nifty Microcap 250 +28.5%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹494.15 | ₹667.95 | ₹328.00 | 26.0% | ₹458.63 | ₹485.61 | 308,982 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-07-16 | ₹493.00 |
| top +21% | 2026-07-29 | ₹591.75 |
| 2nd base low | 2026-07-30 | ₹569.10 |
| Pivot | 2026-08-10 | ₹607.80 |
| Breakout | 2026-08-24 | ₹622.20 |
| Last close | 2026-12-07 | ₹494.15 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-05-08): only 28 sessions of history before the left peak | — n/a |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-05-08): only 28 sessions of history before the left peak | — n/a |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 3 tight week(s) of the last 4 (range ≤ 5.8%; the stock's usual weekly range 9.7%); ranges 12.5%, 3.8%, 4.5%, 3.1% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-31) traded 120.5% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-07-17, 2026-07-24); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-07-16 over ₹489.80 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +20.8% over that pivot, to ₹591.75 on 2026-07-29 | ❌ **fail** |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹569.10 is 16.2% above the first base's pivot ₹489.80 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 18 sessions (3.6 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-08-24 the stock closed at a 52-week high; the Nifty 500 stood 2.4% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +50.4% against the 50-day average on 2026-08-24 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹622.20, +2.4% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-05-08 | Breakout on 2026-07-16 over the pivot ₹489.80 on volume +261.7% vs normal; last close ₹494.15, +0.9% from the pivot | no | flat depth |
| Ascending base | 2026-03-25 | Breakout on 2026-07-10 over the pivot ₹409.30 on volume +74.3% vs normal; last close ₹494.15, +20.7% from the pivot | no | three pullbacks, market pullbacks |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
