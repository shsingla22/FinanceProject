# CLEANMAX — CLEAN MAX ENVIRO EN SOL L

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 120 sessions; pivot ₹1,481.00 is 16.5% above the last close ₹1,270.90.** Does not qualify — fails vs market, three bottoms, rs recovery, rs outperform.

![weekly chart with the general market](../charts/CLEANMAX.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 423). Its size segment is the Nifty Smallcap 250. Over the last year: the stock +46.5%, Nifty 500 +6.0%, Nifty Smallcap 250 +15.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2026-03-02 (0.8 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.29x the average day of the 10 weeks before them — lighter — week by week 0.35x → 0.16x → 0.47x (mixed), while the price went +1.6%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (707,968 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 250,015 | 0.35x | +3.1% |
| 2026-12-11 | 5 | 116,698 | 0.16x | -1.5% |
| 2026-12-15 (in progress) | 2 | 334,212 | 0.47x | +0.0% |
| **The 3 weeks** | 12 | 208,499 | **0.29x** | **+1.6%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,270.90 | ₹1,536.00 | ₹727.10 | 17.3% | ₹1,256.00 | ₹1,289.25 | 258,635 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹1,536.00 | 2026-06-24 | ₹1,536.00 |
| 1st bottom | 2026-08-26 | ₹1,171.00 |
| middle of the W | 2026-09-23 | ₹1,481.00 |
| 2nd bottom -2.3% | 2026-10-26 | ₹1,143.50 |
| Pivot | 2026-09-23 | ₹1,481.00 |
| Last close | 2026-12-15 | ₹1,270.90 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 111.3% from ₹727.10 (2026-03-30) to ₹1,536.00 (2026-06-24) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 4 tight week(s) of the last 6 (range ≤ 6.8%; the stock's usual weekly range 11.3%); ranges 8.8%, 8.8%, 3.8%, 5.9%, 4.8%, 1.9% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-17) traded 21.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 25.6% from the peak ₹1,536.00 (2026-06-24) to the low ₹1,143.50 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 25.6% against the Nifty 500's 10.0% over the same weeks: 2.6x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 5.7 months, 2026-06-24 to 2026-12-15 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹1,143.50 (2026-10-26) is -2.3% against the first ₹1,171.00 (2026-08-26) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹1,481.00 (2026-09-23) is 3.6% below the peak ₹1,536.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹1,481.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 25.6% down from the top, 4.1 months from the start (2026-06-24) to the second bottom (2026-10-26) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 24.0 weeks, 2026-06-24 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-10-01); 2 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 3 bottom(s) in the lowest quarter of the base (weeks to 2026-07-10, 2026-08-14, 2026-10-16), each after a weekly close back above its midpoint and 3+ weeks after the one before | ❌ **fail** |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 103 then 95 (first third = 100); -10.2% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 19.9% over 17 weeks (2026-07-24 → 2026-11-20) and has improved for 4 weeks since; still 17.4% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -0.3%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -0.3% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-13 | Flat base forming for 22 sessions; pivot ₹1,345.40 is 5.9% above the last close ₹1,270.90 | no | clear uptrend, flat length, rs in base, rs recovery, rs outperform |
| Cup with handle | 2026-05-14 | Breakout on 2026-06-22 over the pivot ₹1,421.20 on volume +336.7% vs normal; last close ₹1,270.90, -10.6% from the pivot | no | vs market, rounded, base length, shakeout, upper half, no wedge, handle drop, consolidation |
| High tight flag | 2026-05-14 | Breakout on 2026-06-22 over the pivot ₹1,421.20 on volume +336.7% vs normal; last close ₹1,270.90, -10.6% from the pivot | no | pole gain, flag volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
