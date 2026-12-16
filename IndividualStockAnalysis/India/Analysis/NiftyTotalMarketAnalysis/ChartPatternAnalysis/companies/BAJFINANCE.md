# BAJFINANCE — Bajaj Finance Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 15 sessions; pivot ₹1,148.00 is 4.9% above the last close ₹1,094.70.** Does not qualify — fails clear uptrend, rounded.

![weekly chart with the general market](../charts/BAJFINANCE.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +7.7%, Nifty 500 +2.9%, Nifty 100 +1.6%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2003-04-01 (23.7 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.81x the average day of the 10 weeks before them — about the same — week by week 0.98x → 0.73x → 0.58x (falling), while the price went +1.4%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (9,212,183 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 9,046,411 | 0.98x | -1.8% |
| 2026-12-11 | 5 | 6,761,516 | 0.73x | +3.3% |
| 2026-12-15 (in progress) | 2 | 5,379,288 | 0.58x | -0.1% |
| **The 3 weeks** | 12 | 7,483,184 | **0.81x** | **+1.4%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,094.70 | ₹1,176.40 | ₹787.90 | 6.9% | ₹1,050.21 | ₹1,026.76 | 9,104,912 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹1,176.40 | 2026-08-03 | ₹1,176.40 |
| cup low −24% ₹899.15 | 2026-10-28 | ₹899.15 |
| Pivot | 2026-11-25 | ₹1,148.00 |
| Last close | 2026-12-15 | ₹1,094.70 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 49.3% from ₹787.90 (2026-03-23) to ₹1,176.40 (2026-08-03) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.4%; the stock's usual weekly range 5.6%); ranges 5.0%, 4.3%, 6.4%, 4.5%, 5.7%, 2.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-01) traded 79.4% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 23.6% from the left peak ₹1,176.40 (2026-08-03) to the low ₹899.15 (2026-10-28) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 23.6% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 23.6% against the Nifty 500's 10.0% over the same weeks: 2.4x | ✅ pass |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 5 of the cup's 14 weekly closes (35.7%) in its lower third (≤ ₹991.57) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 4.4 months, 2026-08-03 to 2026-12-15 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 15 sessions (3.0 weeks) from 2026-11-25 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹1,050.10 on 2026-12-07, 2.7% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 63.6% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹1,050.10 against the base's midpoint ₹1,037.78 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹1,050.10 against the 10-week average ₹1,035.93 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 8.5% from the pivot ₹1,148.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹1,148.00 is 2.4% below the left peak ₹1,176.40 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 23.6% down from the top, 2.8 months from the start (2026-08-03) to the low (2026-10-28) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 18.6 weeks, 2026-08-03 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-01), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 96 then 100 (first third = 100); -0.5% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 7.0% under its 52-week high (2026-07-31) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +16.2%, the Nifty 500 +5.7% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -1.8% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-25 | Flat base forming for 15 sessions; pivot ₹1,148.00 is 4.9% above the last close ₹1,094.70 | no | flat length, consolidation |
| Base on top of base | 2026-08-03 | Second base forming for 93 sessions; pivot ₹1,176.40 is 7.5% above the last close ₹1,094.70 (the same base also meets the ascending base rules) | no | clear uptrend, prior uptrend, short advance |
| Cup with handle | 2026-02-23 | Breakout on 2026-07-17 over the pivot ₹1,052.90 on volume +31.9% vs normal; last close ₹1,094.70, +4.0% from the pivot | no | prior uptrend, shakeout, no wedge, breakout volume |
| Flat base | 2026-05-07 | Breakout on 2026-07-01 over the pivot ₹1,010.95 on volume -28.8% vs normal; last close ₹1,094.70, +8.3% from the pivot | no | clear uptrend, prior uptrend, breakout volume, rs recovery |
| Double bottom | 2026-05-07 | Breakout on 2026-06-16 over the pivot ₹948.40 on volume -3.3% vs normal; last close ₹1,094.70, +15.4% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, breakout volume, rs recovery, rs outperform |
| Double bottom | 2025-12-05 | Breakout on 2026-02-06 over the pivot ₹975.70 on volume +90.9% vs normal; last close ₹1,094.70, +12.2% from the pivot | no | vs market, base length, second bottom, rs in base |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
