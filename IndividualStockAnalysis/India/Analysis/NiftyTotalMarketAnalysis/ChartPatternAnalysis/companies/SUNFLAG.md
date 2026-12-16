# SUNFLAG — SUNFLAG IRON AND STEEL CO

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 48 sessions; pivot ₹405.00 is 5.4% above the last close ₹384.25.** Does not qualify — fails vs market, base length, upper half, above 10wk, rs recovery.

![weekly chart with the general market](../charts/SUNFLAG.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 684). Its size segment is the Nifty Microcap 250. Over the last year: the stock +50.0%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2005-09-29 (21.2 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.43x the average day of the 10 weeks before them — lighter — week by week 0.54x → 0.39x → 0.28x (falling), while the price went +6.4%: **rising on lighter volume**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (492,354 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 264,704 | 0.54x | +10.2% |
| 2026-12-11 | 5 | 193,062 | 0.39x | +0.5% |
| 2026-12-15 (in progress) | 2 | 136,210 | 0.28x | -3.9% |
| **The 3 weeks** | 12 | 213,437 | **0.43x** | **+6.4%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹384.25 | ₹479.10 | ₹192.15 | 19.8% | ₹390.54 | ₹373.96 | 245,009 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹479.10 | 2026-10-07 | ₹479.10 |
| 1st bottom | 2026-10-23 | ₹366.25 |
| middle of the W | 2026-10-28 | ₹422.50 |
| 2nd bottom -3.9% | 2026-11-25 | ₹352.00 |
| Pivot | 2026-12-07 | ₹405.00 |
| Last close | 2026-12-15 | ₹384.25 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 149.3% from ₹192.15 (2026-03-30) to ₹479.10 (2026-10-07) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 4.8%; the stock's usual weekly range 8.1%); ranges 6.6%, 10.8%, 7.5%, 5.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 52.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 26.5% from the peak ₹479.10 (2026-10-07) to the low ₹352.00 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 26.5% against the Nifty 500's 3.8% over the same weeks: 7.0x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 2.3 months, 2026-10-07 to 2026-12-15 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹352.00 (2026-11-25) is -3.9% against the first ₹366.25 (2026-10-23) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹422.50 (2026-10-28) is 11.8% below the peak ₹479.10 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | a handle formed: its high ₹405.00 (2026-12-07) is the pivot | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 7 sessions (1.4 weeks) from 2026-12-07 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹375.15 on 2026-12-11, 2.3% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 19.0% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹375.15 against the base's midpoint ₹415.55 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹375.15 against the 10-week average ₹396.10 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 7.4% from the pivot ₹405.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 26.5% down from the top, 1.6 months from the start (2026-10-07) to the second bottom (2026-11-25) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 9.6 weeks, 2026-10-07 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 86 then 87 (first third = 100); -21.1% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 25.1% over 7 weeks (2026-10-09 → 2026-11-27) and has improved for 3 weeks since; still 21.1% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +6.5%, the Nifty 500 +5.7% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -5.9% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-10-07 | Second base forming for 48 sessions; pivot ₹479.10 is 24.7% above the last close ₹384.25 | no | short advance, on top, rs recovery |
| Double bottom | 2026-05-07 | Breakout on 2026-09-28 over the pivot ₹427.20 on volume +1539.6% vs normal; last close ₹384.25, -10.1% from the pivot | no | clear uptrend, vs market |
| Cup with handle | 2026-06-05 | Breakout on 2026-09-24 over the pivot ₹394.40 on volume +610.3% vs normal; last close ₹384.25, -2.6% from the pivot | no | vs market, handle length, upper half, above 10wk, handle drop |
| Double bottom | 2026-06-05 | Breakout on 2026-09-24 over the pivot ₹394.40 on volume +610.3% vs normal; last close ₹384.25, -2.6% from the pivot | no | vs market |
| Base on top of base | 2026-08-06 | Breakout on 2026-09-24 over the pivot ₹394.40 on volume +610.3% vs normal; last close ₹384.25, -2.6% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, on top, consolidation |
| Flat base | 2026-07-02 | Breakout on 2026-08-06 over the pivot ₹379.30 on volume +196.0% vs normal; last close ₹384.25, +1.3% from the pivot | no | clear uptrend, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
