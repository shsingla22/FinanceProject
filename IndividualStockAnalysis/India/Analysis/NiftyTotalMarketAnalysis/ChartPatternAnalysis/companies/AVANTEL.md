# AVANTEL — AVANTEL LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 16 sessions; pivot ₹168.60 is 8.2% above the last close ₹155.77 (the same base also meets the flat base rules).** Does not qualify — fails clear uptrend, second length, market new lows.

![weekly chart with the general market](../charts/AVANTEL.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 909). It ranks 909 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -0.4%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹155.77 | ₹197.77 | ₹117.05 | 21.2% | ₹149.34 | ₹159.29 | 2,194,630 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-11 | ₹160.22 |
| top +9% | 2026-11-13 | ₹168.60 |
| 2nd base low | 2026-11-25 | ₹145.76 |
| Pivot | 2026-11-13 | ₹168.60 |
| Last close | 2026-12-07 | ₹155.77 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-09-10): the left peak is 22.9% under the year's high ₹215.00 (2025-10-10) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-09-10): up 41.6% from ₹117.05 (2026-03-23) to ₹165.70 (2026-09-10) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 5.2%; the stock's usual weekly range 8.7%); ranges 17.6%, 7.6%, 7.1%, 9.1%, 2.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 41.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-13); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-11-11 over ₹154.90 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +8.8% over that pivot, to ₹168.60 on 2026-11-13 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹145.76 is 5.9% under the first base's pivot ₹154.90 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 16 sessions (3.2 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-09-10 | Breakout on 2026-11-11 over the pivot ₹154.90 on volume +1443.1% vs normal; last close ₹155.77, +0.6% from the pivot | no | clear uptrend, vs market, base length, second bottom, upper half, above 10wk, handle drop |
| Base on top of base | 2026-05-11 | Breakout on 2026-05-26 over the pivot ₹173.44 on volume +140.4% vs normal; last close ₹155.77, -10.2% from the pivot (the same base also meets the ascending base rules) | no | clear uptrend, on top, second length, market new lows |
| Double bottom | 2026-01-08 | Breakout on 2026-05-08 over the pivot ₹162.27 on volume +159.2% vs normal; last close ₹155.77, -4.0% from the pivot | no | clear uptrend, second bottom |
| Ascending base | 2025-05-06 | Breakout on 2025-12-12 over the pivot ₹150.50 on volume -54.8% vs normal; last close ₹155.77, +3.5% from the pivot | no | clear uptrend, prior uptrend, three pullbacks, market pullbacks, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
