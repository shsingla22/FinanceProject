# PGHL — PROCTER & GAMBLE HEALTH L

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 31 sessions; pivot ₹6,036.50 is 3.7% above the last close ₹5,822.00.** Does not qualify — fails clear uptrend, prior uptrend, vs market, rounded, base length, handle length, above 10wk, no wedge, rs recovery, rs outperform.

![weekly chart with the general market](../charts/PGHL.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 618). Its size segment is the Nifty Microcap 250. Over the last year: the stock +3.5%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1996-04-24 (30.6 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.61x the average day of the 10 weeks before them — lighter — week by week 0.67x → 0.57x → 0.54x (falling), while the price went +1.4%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (14,871 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 10,038 | 0.67x | +0.9% |
| 2026-12-11 | 5 | 8,497 | 0.57x | -0.0% |
| 2026-12-15 (in progress) | 2 | 7,976 | 0.54x | +0.5% |
| **The 3 weeks** | 12 | 9,052 | **0.61x** | **+1.4%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹5,822.00 | ₹6,975.00 | ₹4,707.00 | 16.5% | ₹5,614.65 | ₹5,886.45 | 12,843 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹5,880.00 | 2026-09-29 | ₹5,880.00 |
| cup low −19% ₹4,735.00 | 2026-10-23 | ₹4,735.00 |
| Pivot | 2026-11-02 | ₹6,036.50 |
| Last close | 2026-12-15 | ₹5,822.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 15.7% under the year's high ₹6,975.00 (2026-07-15) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 24.9% from ₹4,707.00 (2026-04-06) to ₹5,880.00 (2026-09-29) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 2.5%; the stock's usual weekly range 4.1%); ranges 4.4%, 8.2%, 5.4%, 3.5%, 4.3%, 3.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 52.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 19.5% from the left peak ₹5,880.00 (2026-09-29) to the low ₹4,735.00 (2026-10-23) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 19.5% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 19.5% against the Nifty 500's 3.8% over the same weeks: 5.1x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 1 of the cup's 5 weekly closes (20.0%) in its lower third (≤ ₹5,116.67) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 2.5 months, 2026-09-29 to 2026-12-15 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 31 sessions (6.2 weeks) from 2026-11-02 | ❌ **fail** |
| Handle · core | The handle has a downward shakeout. | low ₹5,360.50 on 2026-11-18, 4.5% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 51.8% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹5,360.50 against the base's midpoint ₹5,307.50 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹5,360.50 against the 10-week average ₹5,439.05 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 11.2% from the pivot ₹6,036.50 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹6,036.50 is -2.7% ABOVE the left peak ₹5,880.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 19.5% down from the top, 0.8 months from the start (2026-09-29) to the low (2026-10-23) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 10.6 weeks, 2026-09-29 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 103 then 101 (first third = 100); -1.9% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 20.8% over 17 weeks (2026-07-24 → 2026-11-20) and has improved for 4 weeks since; still 17.9% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -6.5%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -1.1% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-11-02 | Handle forming for 15 sessions; pivot ₹5,914.50 is 1.6% above the last close ₹5,822.00 | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length, shakeout, upper half, no wedge, rs recovery, rs outperform |
| Flat base | 2026-09-29 | Flat base forming for 53 sessions; pivot ₹6,036.50 is 3.7% above the last close ₹5,822.00 | no | clear uptrend, prior uptrend, flat depth, sideways, rs recovery, rs outperform |
| Base on top of base | 2026-05-27 | Breakout on 2026-07-10 over the pivot ₹6,765.00 on volume +194.8% vs normal; last close ₹5,822.00, -13.9% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, short advance, market new lows |
| Flat base | 2026-02-11 | Breakout on 2026-05-25 over the pivot ₹5,685.00 on volume +6.1% vs normal; last close ₹5,822.00, +2.4% from the pivot | no | clear uptrend, prior uptrend, flat depth, breakout volume, rs recovery, rs outperform |
| Cup with handle | 2026-02-11 | Breakout on 2026-05-21 over the pivot ₹5,420.00 on volume +44.0% vs normal; last close ₹5,822.00, +7.4% from the pivot | no | clear uptrend, prior uptrend, upper half, rs recovery, rs outperform |
| Double bottom | 2026-01-06 | Breakout on 2026-05-21 over the pivot ₹5,420.00 on volume +44.0% vs normal; last close ₹5,822.00, +7.4% from the pivot | no | clear uptrend, prior uptrend, vs market, second bottom, upper half, heavy selling, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
