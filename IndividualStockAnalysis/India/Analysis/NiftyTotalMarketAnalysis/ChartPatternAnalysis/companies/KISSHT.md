# KISSHT — ONEMI TECHNOLOGY SOL LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 55 sessions; pivot ₹388.15 is 20.2% above the last close ₹322.80.** Qualifies — every core rule passes.

![weekly chart with the general market](../charts/KISSHT.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 772). It ranks 772 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +54.7%, Nifty 500 +4.9%, Nifty Microcap 250 +4.7%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹322.80 | ₹388.15 | ₹190.00 | 16.8% | ₹335.21 | ₹316.96 | 1,274,393 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-09-07 | ₹320.95 |
| top +15% | 2026-09-17 | ₹366.80 |
| 2nd base low | 2026-11-02 | ₹298.40 |
| Pivot | 2026-10-05 | ₹388.15 |
| Last close | 2026-12-07 | ₹322.80 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-07-27): only 54 sessions of history before the left peak | — n/a |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-07-27): only 54 sessions of history before the left peak | — n/a |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 6.5%; the stock's usual weekly range 10.9%); ranges 16.3%, 10.8%, 9.7%, 8.5%, 9.2%, 2.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 78.4% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-09-18); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-09-07 over ₹320.05 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +14.6% over that pivot, to ₹366.80 on 2026-09-17 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹298.40 is 6.8% under the first base's pivot ₹320.05 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 55 sessions (11.0 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 6 new three-month low(s) during the second base (the last on 2026-10-23) | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-10-05 | Handle forming for 18 sessions; pivot ₹381.60 is 18.2% above the last close ₹322.80 | no | vs market, rounded, base length, upper half, above 10wk, handle drop |
| Double bottom | 2026-11-11 | Right side of the W forming for 18 sessions; pivot ₹361.20 is 11.9% above the last close ₹322.80 | no | vs market, base length |
| Flat base | 2026-11-11 | Flat base forming for 18 sessions; pivot ₹381.60 is 18.2% above the last close ₹322.80 | no | flat length, flat depth |
| Flat base | 2026-07-27 | Breakout on 2026-09-17 over the pivot ₹351.50 on volume +63.8% vs normal; last close ₹322.80, -8.2% from the pivot | no | flat depth |
| Double bottom | 2026-07-27 | Breakout on 2026-09-07 over the pivot ₹320.05 on volume +0.9% vs normal; last close ₹322.80, +0.9% from the pivot | no | vs market, base length, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
