# SRF — SRF Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 6 sessions; pivot ₹2,778.00 is 4.0% above the last close ₹2,670.30.** Does not qualify — fails clear uptrend, prior uptrend, vs market, rounded, rs recovery, rs outperform.

![weekly chart with the general market](../charts/SRF.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock -7.8%, Nifty 500 +2.9%, Nifty Midcap 150 +4.2%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2003-08-18 (23.3 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.28x the average day of the 10 weeks before them — heavier — week by week 1.27x → 1.41x → 0.98x (mixed), while the price went +4.3%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (290,670 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 368,300 | 1.27x | +1.7% |
| 2026-12-11 | 5 | 410,596 | 1.41x | +3.0% |
| 2026-12-15 (in progress) | 2 | 285,392 | 0.98x | -0.4% |
| **The 3 weeks** | 12 | 372,106 | **1.28x** | **+4.3%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,670.30 | ₹3,143.00 | ₹2,178.30 | 15.0% | ₹2,509.01 | ₹2,596.58 | 329,472 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹2,970.00 | 2026-07-21 | ₹2,970.00 |
| cup low −27% ₹2,178.30 | 2026-10-22 | ₹2,178.30 |
| Pivot | 2026-12-08 | ₹2,778.00 |
| Last close | 2026-12-15 | ₹2,670.30 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 9.1% under the year's high ₹3,265.70 (2025-07-11); the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 26.1% from ₹2,355.00 (2026-04-06) to ₹2,970.00 (2026-07-21) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 3.5%; the stock's usual weekly range 5.8%); ranges 3.7%, 6.6%, 4.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-08) traded 61.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-10-23) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 26.7% from the left peak ₹2,970.00 (2026-07-21) to the low ₹2,178.30 (2026-10-22) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 26.7% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 26.7% against the Nifty 500's 9.2% over the same weeks: 2.9x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 2 of the cup's 20 weekly closes (10.0%) in its lower third (≤ ₹2,442.20) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 4.8 months, 2026-07-21 to 2026-12-15 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 6 sessions (1.2 weeks) from 2026-12-08 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹2,594.80 on 2026-12-14, 1.3% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 55.8% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹2,594.80 against the base's midpoint ₹2,574.15 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹2,594.80 against the 10-week average ₹2,505.58 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 6.6% from the pivot ₹2,778.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹2,778.00 is 6.5% below the left peak ₹2,970.00 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 26.7% down from the top, 3.1 months from the start (2026-07-21) to the low (2026-10-22) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 20.4 weeks, 2026-07-21 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-10-23); 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 100 then 97 (first third = 100); -5.1% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 20.0% over 46 weeks (2025-12-26 → 2026-11-13) and has improved for 5 weeks since; still 15.4% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -1.8%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +4.9% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2025-12-26 | Right side of the W forming for 240 sessions; pivot ₹2,970.00 is 11.2% above the last close ₹2,670.30 | no | base length, second bottom, heavy selling, rs in base, rs recovery, rs outperform |
| Cup with handle | 2026-02-03 | Breakout on 2026-07-16 over the pivot ₹2,859.50 on volume +162.4% vs normal; last close ₹2,670.30, -6.6% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, shakeout, upper half, above 10wk, rs recovery, rs outperform |
| Flat base | 2026-05-11 | Breakout on 2026-07-16 over the pivot ₹2,859.50 on volume +162.4% vs normal; last close ₹2,670.30, -6.6% from the pivot | no | clear uptrend, prior uptrend, three bottoms, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
