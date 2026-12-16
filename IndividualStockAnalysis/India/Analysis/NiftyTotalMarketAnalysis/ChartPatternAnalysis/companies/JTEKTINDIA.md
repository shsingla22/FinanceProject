# JTEKTINDIA — JTEKT INDIA LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 16 sessions; pivot ₹122.63 is 8.4% above the last close ₹113.13.** Does not qualify — fails clear uptrend, prior uptrend, vs market, base length, second bottom, consolidation, rs recovery, rs outperform.

![weekly chart with the general market](../charts/JTEKTINDIA.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 983). It ranks 983 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -22.5%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2004-01-12 (22.9 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.05x the average day of the 10 weeks before them — about the same — week by week 0.48x → 1.44x → 1.51x (rising), while the price went -4.8%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (106,797 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 51,037 | 0.48x | -1.7% |
| 2026-12-11 | 5 | 153,535 | 1.44x | +1.9% |
| 2026-12-15 (in progress) | 2 | 160,850 | 1.51x | -5.0% |
| **The 3 weeks** | 12 | 112,046 | **1.05x** | **-4.8%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹113.13 | ₹164.80 | ₹106.81 | 31.4% | ₹116.75 | ₹124.95 | 106,906 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹127.00 | 2026-11-23 | ₹127.00 |
| 1st bottom | 2026-11-27 | ₹116.92 |
| middle of the W | 2026-12-10 | ₹122.63 |
| 2nd bottom -5.9% | 2026-12-15 | ₹110.00 |
| Pivot | 2026-12-10 | ₹122.63 |
| Last close | 2026-12-15 | ₹113.13 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 22.9% under the year's high ₹164.80 (2026-02-27) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 18.9% from ₹106.81 (2026-10-26) to ₹127.00 (2026-11-23) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 1 (range ≤ 4.5%; the stock's usual weekly range 7.5%); ranges 9.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-15) traded 72.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 13.4% from the peak ₹127.00 (2026-11-23) to the low ₹110.00 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 13.4% against the Nifty 500's 1.4% over the same weeks: 9.6x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 0.7 months, 2026-11-23 to 2026-12-15 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹110.00 (2026-12-15) is -5.9% against the first ₹116.92 (2026-11-27) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹122.63 (2026-12-10) is 3.4% below the peak ₹127.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹122.63 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 13.4% down from the top, 0.7 months from the start (2026-11-23) to the second bottom (2026-12-15) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.2 weeks, 2026-11-23 to 2026-12-15 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-12-15), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 100 then 95 (first third = 100); -5.8% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 27.5% over 42 weeks (2026-02-27 → 2026-12-15) and has improved for 0 weeks since; still 27.5% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -14.2%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -7.5% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-04 | Flat base forming for 29 sessions; pivot ₹127.00 is 12.3% above the last close ₹113.13 | no | clear uptrend, prior uptrend, rs in base, rs recovery, rs outperform |
| Cup with handle | 2026-05-11 | Breakout on 2026-07-01 over the pivot ₹140.00 on volume +10757.4% vs normal; last close ₹113.13, -19.2% from the pivot — since fallen below the base's last low (another base of the same kind, from 2026-02-27, broke out the same day) | no | clear uptrend, prior uptrend, vs market, base length, shakeout, upper half, above 10wk, no wedge, rs recovery, rs outperform |
| Double bottom | 2026-02-27 | Breakout on 2026-07-01 over the pivot ₹148.97 on volume +10757.4% vs normal; last close ₹113.13, -24.1% from the pivot | no | clear uptrend, vs market, second bottom, rs in base, rs recovery, rs outperform |
| Double bottom | 2026-05-11 | Breakout on 2026-06-18 over the pivot ₹135.90 on volume -15.5% vs normal; last close ₹113.13, -16.8% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, second bottom, breakout volume, consolidation, rs recovery, rs outperform |
| Double bottom | 2025-11-03 | Breakout on 2026-01-05 over the pivot ₹159.50 on volume +1220.1% vs normal; last close ₹113.13, -29.1% from the pivot | no | vs market, base length, second bottom, rs in base, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
