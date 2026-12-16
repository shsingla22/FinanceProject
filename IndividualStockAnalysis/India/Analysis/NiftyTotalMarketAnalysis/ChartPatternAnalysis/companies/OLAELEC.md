# OLAELEC — Ola Electric Mobility Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 56 sessions; pivot ₹37.47 is 22.7% above the last close ₹30.54.** Does not qualify — fails clear uptrend, vs market, base length, middle, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/OLAELEC.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -12.1%, Nifty 500 +2.9%, Nifty Smallcap 250 +10.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2024-08-09 (2.3 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 2.10x the average day of the 10 weeks before them — heavier — week by week 2.17x → 2.42x → 1.14x (mixed), while the price went -4.7%: **selling — heavier volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (88,115,029 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 191,045,054 | 2.17x | +6.5% |
| 2026-12-11 | 5 | 212,889,915 | 2.42x | -2.1% |
| 2026-12-15 (in progress) | 2 | 100,540,066 | 1.14x | -8.5% |
| **The 3 weeks** | 12 | 185,062,915 | **2.10x** | **-4.7%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹30.54 | ₹49.05 | ₹22.25 | 37.7% | ₹32.99 | ₹37.57 | 97,801,231 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹44.55 | 2026-09-24 | ₹44.55 |
| 1st bottom | 2026-10-26 | ₹29.18 |
| middle of the W | 2026-10-28 | ₹37.47 |
| 2nd bottom -1.9% | 2026-12-03 | ₹28.63 |
| Pivot | 2026-10-28 | ₹37.47 |
| Last close | 2026-12-15 | ₹30.54 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 25.7% under the year's high ₹59.94 (2025-09-17) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 100.2% from ₹22.25 (2026-03-16) to ₹44.55 (2026-09-24) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 6.4%; the stock's usual weekly range 10.6%); ranges 17.5%, 12.5%, 11.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 23.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-12-04); 1 such down week(s) (2026-12-11) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 35.7% from the peak ₹44.55 (2026-09-24) to the low ₹28.63 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 35.7% against the Nifty 500's 5.2% over the same weeks: 6.9x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 2.7 months, 2026-09-24 to 2026-12-15 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹28.63 (2026-12-03) is -1.9% against the first ₹29.18 (2026-10-26) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹37.47 (2026-10-28) is 15.9% below the peak ₹44.55 | ❌ **fail** |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹37.47 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 35.7% down from the top, 2.3 months from the start (2026-09-24) to the second bottom (2026-12-03) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 11.2 weeks, 2026-09-24 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-12-11); 2 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 91 then 85 (first third = 100); -25.9% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 37.6% over 27 weeks (2026-06-12 → 2026-12-15) and has improved for 0 weeks since; still 37.6% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -30.8%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -14.0% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-10-28 | Right side of the W forming for 34 sessions; pivot ₹35.34 is 15.7% above the last close ₹30.54 | no | clear uptrend, vs market, base length, consolidation, three bottoms, rs in base, rs recovery, rs outperform |
| Double bottom | 2026-08-05 | Breakout on 2026-09-24 over the pivot ₹42.25 on volume +534.9% vs normal; last close ₹30.54, -27.7% from the pivot | no | clear uptrend, vs market, base length |
| Double bottom | 2026-08-31 | Breakout on 2026-09-23 over the pivot ₹40.51 on volume +646.2% vs normal; last close ₹30.54, -24.6% from the pivot | no | clear uptrend, vs market, base length, consolidation |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
