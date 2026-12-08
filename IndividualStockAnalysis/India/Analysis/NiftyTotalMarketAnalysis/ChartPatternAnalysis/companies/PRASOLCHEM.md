# PRASOLCHEM — PRASOL CHEMICALS LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 26 sessions; pivot ₹849.00 is 8.7% above the last close ₹781.15.** Qualifies — every core rule passes.

![weekly chart with the general market](../charts/PRASOLCHEM.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 882). It ranks 882 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +16.4%, Nifty 500 +7.6%, Nifty Microcap 250 -2.4%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹781.15 | ₹933.10 | ₹601.00 | 16.3% | ₹780.26 | — | 312,338 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹849.00 | 2026-10-30 | ₹849.00 |
| low −14% | 2026-11-26 | ₹731.55 |
| Pivot | 2026-10-30 | ₹849.00 |
| Last close | 2026-12-07 | ₹781.15 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | only 30 sessions of history before the left peak | — n/a |
| General · core | Look for at least a 30% increase in the prior uptrend. | only 30 sessions of history before the left peak | — n/a |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | too little history for the stock's usual weekly range | — n/a |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 28.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 26 sessions (5.2 weeks) from 2026-10-30 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 13.8% from the base's high ₹849.00 to its low ₹731.55 (2026-11-26) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 13.8% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -2.5% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-10-09 | Handle forming for 26 sessions; pivot ₹849.00 is 8.7% above the last close ₹781.15 | no | vs market, rounded, base length, upper half, above 10wk, handle drop |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
