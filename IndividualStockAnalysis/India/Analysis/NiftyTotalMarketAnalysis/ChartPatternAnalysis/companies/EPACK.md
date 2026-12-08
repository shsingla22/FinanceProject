# EPACK — EPACK DURABLE LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-04-27 over the pivot ₹256.99 on volume +3215.6% vs normal; last close ₹146.04, -43.2% from the pivot — since fallen below the base's last low.** Does not qualify — fails clear uptrend, vs market, rounded, base length, upper half, above 10wk.

![weekly chart with the general market](../charts/EPACK.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,233). It ranks 1,233 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -44.8%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹146.04 | ₹329.70 | ₹141.03 | 55.7% | ₹157.27 | ₹195.72 | 624,748 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹281.49 | 2026-03-12 | ₹281.49 |
| cup low −30% ₹196.15 | 2026-03-30 | ₹196.15 |
| Pivot | 2026-04-17 | ₹256.99 |
| Breakout | 2026-04-27 | ₹269.64 |
| Last close | 2026-12-07 | ₹146.04 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 33.2% under the year's high ₹421.35 (2025-04-22) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 30.0% from ₹216.50 (2026-01-29) to ₹281.49 (2026-03-12) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 2 (range ≤ 4.9%; the stock's usual weekly range 8.2%); ranges 10.9%, 10.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-04-02) traded 67.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 30.3% from the left peak ₹281.49 (2026-03-12) to the low ₹196.15 (2026-03-30) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 30.3% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 30.3% against the Nifty 500's 6.3% over the same weeks: 4.8x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 2 of the cup's 6 weekly closes (33.3%) in its lower third (≤ ₹224.60) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 1.5 months, 2026-03-12 to 2026-04-27 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 6 sessions (1.2 weeks) from 2026-04-17 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹231.18 on 2026-04-24, 5.1% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 74.9% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹231.18 against the base's midpoint ₹238.82 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹231.18 against the 10-week average ₹237.38 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 10.0% from the pivot ₹256.99 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹256.99 is 8.7% below the left peak ₹281.49 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +3215.6% against the 50-day average on 2026-04-27 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹269.64, +4.9% over the pivot, in the upper half of the day's range | ✅ pass |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
