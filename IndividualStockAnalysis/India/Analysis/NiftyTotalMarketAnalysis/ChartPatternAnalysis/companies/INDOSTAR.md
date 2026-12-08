# INDOSTAR — INDOSTAR CAPITAL FIN LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 15 sessions; pivot ₹213.00 is 15.1% above the last close ₹184.98.** Does not qualify — fails clear uptrend, flat length, flat depth.

![weekly chart with the general market](../charts/INDOSTAR.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 958). It ranks 958 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -23.6%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹184.98 | ₹292.00 | ₹160.83 | 36.6% | ₹187.44 | ₹225.55 | 194,832 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹213.00 | 2026-11-16 | ₹213.00 |
| low −18% | 2026-11-26 | ₹175.00 |
| Pivot | 2026-11-16 | ₹213.00 |
| Last close | 2026-12-07 | ₹184.98 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 27.1% under the year's high ₹292.00 (2026-07-29) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 32.4% from ₹160.83 (2026-10-23) to ₹213.00 (2026-11-16) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 4 (range ≤ 6.3%; the stock's usual weekly range 10.5%); ranges 16.2%, 6.4%, 12.5%, 4.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 52.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-12-04); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 15 sessions (3.0 weeks) from 2026-11-16 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 17.8% from the base's high ₹213.00 to its low ₹175.00 (2026-11-26) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 17.8% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -2.9% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -6.9% from the double bottom pivot ₹228.88 (breakout 2026-05-27) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-06-09 | Breakout on 2026-06-24 over the pivot ₹259.35 on volume +124.9% vs normal; last close ₹184.98, -28.7% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, second length, market new lows |
| Double bottom | 2025-12-03 | Breakout on 2026-06-09 over the pivot ₹253.00 on volume +32.9% vs normal; last close ₹184.98, -26.9% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, shakeout, upper half, no wedge, breakout volume |
| Flat base | 2026-04-10 | Breakout on 2026-06-09 over the pivot ₹253.00 on volume +32.9% vs normal; last close ₹184.98, -26.9% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, flat depth, breakout volume |
| Double bottom | 2026-04-10 | Breakout on 2026-05-27 over the pivot ₹228.88 on volume +476.8% vs normal; last close ₹184.98, -19.2% from the pivot | no | clear uptrend, prior uptrend, vs market, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
