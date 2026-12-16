# TATAPOWER — Tata Power Co. Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 84 sessions; pivot ₹370.20 is 14.0% above the last close ₹324.80.** Does not qualify — fails clear uptrend, prior uptrend, upper half, above 10wk, handle drop, heavy selling, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/TATAPOWER.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock -13.7%, Nifty 500 +2.9%, Nifty 100 +1.6%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1996-04-03 (30.7 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.93x the average day of the 10 weeks before them — about the same — week by week 1.17x → 0.75x → 0.81x (mixed), while the price went +1.5%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (6,228,884 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 7,256,968 | 1.17x | +0.9% |
| 2026-12-11 | 5 | 4,674,441 | 0.75x | +1.6% |
| 2026-12-15 (in progress) | 2 | 5,044,634 | 0.81x | -1.1% |
| **The 3 weeks** | 12 | 5,812,193 | **0.93x** | **+1.5%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹324.80 | ₹464.90 | ₹319.10 | 30.1% | ₹338.43 | ₹364.80 | 6,504,599 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹390.40 | 2026-08-14 | ₹390.40 |
| 1st bottom | 2026-08-31 | ₹347.00 |
| middle of the W | 2026-09-15 | ₹377.65 |
| 2nd bottom -3.9% | 2026-10-09 | ₹333.60 |
| Pivot | 2026-11-11 | ₹370.20 |
| Last close | 2026-12-15 | ₹324.80 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 16.0% under the year's high ₹464.90 (2026-04-28) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 14.0% from ₹342.50 (2026-01-27) to ₹390.40 (2026-08-14) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 2.6%; the stock's usual weekly range 4.4%); ranges 6.7%, 4.1%, 7.1%, 4.0%, 2.4%, 1.8% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 59.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 2 such down week(s) (2026-11-13, 2026-11-20) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 14.5% from the peak ₹390.40 (2026-08-14) to the low ₹333.60 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 14.5% against the Nifty 500's 8.5% over the same weeks: 1.7x | ✅ pass |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 4.0 months, 2026-08-14 to 2026-12-15 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹333.60 (2026-10-09) is -3.9% against the first ₹347.00 (2026-08-31) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹377.65 (2026-09-15) is 3.3% below the peak ₹390.40 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | a handle formed: its high ₹370.20 (2026-11-11) is the pivot | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 24 sessions (4.8 weeks) from 2026-11-11 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹319.10 on 2026-11-25, 8.1% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 97.6% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹319.10 against the base's midpoint ₹362.00 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹319.10 against the 10-week average ₹347.09 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 13.8% from the pivot ₹370.20 | ❌ **fail** |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 14.5% down from the top, 1.8 months from the start (2026-08-14) to the second bottom (2026-10-09) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 16.8 weeks, 2026-08-14 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 2 down week(s) on 2x+ the 10-week average volume (2026-11-13, 2026-11-20); 0 up week(s) on such volume | ❌ **fail** |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-09-04, 2026-10-01), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 99 then 86 (first third = 100); -17.1% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 31.8% over 30 weeks (2026-04-30 → 2026-11-27) and has improved for 3 weeks since; still 31.5% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -19.6%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -10.8% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-07-21 | Flat base forming for 102 sessions; pivot ₹390.40 is 20.2% above the last close ₹324.80 | no | clear uptrend, prior uptrend, flat depth, sideways, heavy selling, rs recovery, rs outperform |
| Base on top of base | 2026-03-12 | Breakout on 2026-04-15 over the pivot ₹418.45 on volume +149.3% vs normal; last close ₹324.80, -22.4% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend |
| Double bottom | 2025-06-11 | Breakout on 2026-03-12 over the pivot ₹399.95 on volume +510.5% vs normal; last close ₹324.80, -18.8% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, depth, base length, second bottom, handle length, upper half, above 10wk |
| Base on top of base | 2026-01-02 | Breakout on 2026-03-12 over the pivot ₹393.65 on volume +510.5% vs normal; last close ₹324.80, -17.5% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | prior uptrend, on top |
| Base on top of base | 2026-02-16 | Breakout on 2026-03-11 over the pivot ₹385.40 on volume +145.3% vs normal; last close ₹324.80, -15.7% from the pivot — since fallen below the base's last low | no | prior uptrend, second length, consolidation |
| Cup with handle | 2026-01-02 | Breakout on 2026-02-11 over the pivot ₹372.25 on volume -15.6% vs normal; last close ₹324.80, -12.7% from the pivot — since fallen below the base's last low | no | prior uptrend, rounded, base length, shakeout, upper half, above 10wk, no wedge, breakout volume, rs outperform |
| Double bottom | 2025-10-30 | Breakout on 2026-01-02 over the pivot ₹383.70 on volume +180.2% vs normal; last close ₹324.80, -15.4% from the pivot — since fallen below the base's last low | no | prior uptrend, depth, vs market, base length, upper half, above 10wk, no wedge, rs in base, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
