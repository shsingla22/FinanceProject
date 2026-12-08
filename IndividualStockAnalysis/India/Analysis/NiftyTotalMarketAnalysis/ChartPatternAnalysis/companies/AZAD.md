# AZAD — Azad Engineering Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 77 sessions; pivot ₹3,127.90 is 20.2% above the last close ₹2,601.20.** Qualifies — every core rule passes.

![weekly chart with the general market](../charts/AZAD.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +56.2%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,601.20 | ₹3,127.90 | ₹1,360.00 | 16.8% | ₹2,548.30 | ₹2,486.76 | 966,060 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-08-10 | ₹2,549.70 |
| top +20% | 2026-08-17 | ₹2,986.60 |
| 2nd base low | 2026-11-25 | ₹2,254.10 |
| Pivot | 2026-09-30 | ₹3,127.90 |
| Last close | 2026-12-07 | ₹2,601.20 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-07-13): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-07-13): up 86.0% from ₹1,360.00 (2026-03-23) to ₹2,530.00 (2026-07-13) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 5.0%; the stock's usual weekly range 8.3%); ranges 11.0%, 5.6%, 8.7%, 7.4%, 8.6%, 2.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 56.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-08-14, 2026-08-21, 2026-10-01); 1 such down week(s) (2026-11-20) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-08-10 over ₹2,493.90 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +19.8% over that pivot, to ₹2,986.60 on 2026-08-17 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹2,254.10 is 9.6% under the first base's pivot ₹2,493.90 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 77 sessions (15.4 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 8 new three-month low(s) during the second base (the last on 2026-10-23) | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-07-13 | Breakout on 2026-08-10 over the pivot ₹2,493.90 on volume +120.2% vs normal; last close ₹2,601.20, +4.3% from the pivot | no | depth, vs market, base length |
| Base on top of base | 2026-07-09 | Breakout on 2026-08-10 over the pivot ₹2,530.00 on volume +120.2% vs normal; last close ₹2,601.20, +2.8% from the pivot (the same base also meets the flat base rules) | no | market new lows |
| Base on top of base | 2026-06-04 | Breakout on 2026-07-09 over the pivot ₹2,333.80 on volume +359.6% vs normal; last close ₹2,601.20, +11.5% from the pivot (the same base also meets the flat base rules) | no | market new lows |
| Double bottom | 2026-06-10 | Breakout on 2026-07-07 over the pivot ₹2,248.00 on volume +90.1% vs normal; last close ₹2,601.20, +15.7% from the pivot | no | vs market, base length, second bottom |
| Cup with handle | 2026-05-08 | Breakout on 2026-06-04 over the pivot ₹2,145.90 on volume +67.1% vs normal; last close ₹2,601.20, +21.2% from the pivot | no | vs market, rounded, base length, upper half, above 10wk |
| Double bottom | 2026-05-08 | Breakout on 2026-06-04 over the pivot ₹2,145.90 on volume +67.1% vs normal; last close ₹2,601.20, +21.2% from the pivot | no | vs market, base length, second bottom |
| Double bottom | 2025-06-02 | Breakout on 2026-04-15 over the pivot ₹1,769.00 on volume +183.7% vs normal; last close ₹2,601.20, +47.0% from the pivot | no | vs market, base length, second bottom, upper half, above 10wk, handle drop |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
