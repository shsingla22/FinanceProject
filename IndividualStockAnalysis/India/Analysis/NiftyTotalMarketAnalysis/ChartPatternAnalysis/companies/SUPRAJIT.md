# SUPRAJIT — SUPRAJIT ENGINEERING LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 88 sessions; pivot ₹499.80 is 10.4% above the last close ₹452.85.** Does not qualify — fails rs in base, rs recovery, rs outperform.

It passes the pattern's own rules and the general rules, and fails only the rules of the document's sections 9–11 (wide and loose structures, faulty patterns, relative strength): rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/SUPRAJIT.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 726). Its size segment is the Nifty Microcap 250. Over the last year: the stock -1.4%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2005-02-18 (21.8 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.86x the average day of the 10 weeks before them — about the same — week by week 0.55x → 0.91x → 1.50x (rising), while the price went -1.7%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (93,311 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 51,202 | 0.55x | -2.0% |
| 2026-12-11 | 5 | 84,807 | 0.91x | +4.5% |
| 2026-12-15 (in progress) | 2 | 139,835 | 1.50x | -4.0% |
| **The 3 weeks** | 12 | 79,976 | **0.86x** | **-1.7%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹452.85 | ₹559.25 | ₹389.95 | 19.0% | ₹461.44 | ₹478.75 | 94,899 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹559.25 | 2026-08-10 | ₹559.25 |
| 1st bottom | 2026-10-23 | ₹440.60 |
| middle of the W | 2026-11-05 | ₹499.80 |
| 2nd bottom -1.2% | 2026-11-18 | ₹435.15 |
| Pivot | 2026-11-05 | ₹499.80 |
| Last close | 2026-12-15 | ₹452.85 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 43.4% from ₹389.95 (2026-03-16) to ₹559.25 (2026-08-10) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 5 (range ≤ 4.2%; the stock's usual weekly range 7.0%); ranges 6.5%, 3.5%, 3.6%, 6.3%, 6.8% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 33.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-11-20) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 22.2% from the peak ₹559.25 (2026-08-10) to the low ₹435.15 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 22.2% against the Nifty 500's 9.8% over the same weeks: 2.3x | ✅ pass |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 4.2 months, 2026-08-10 to 2026-12-15 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹435.15 (2026-11-18) is -1.2% against the first ₹440.60 (2026-10-23) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹499.80 (2026-11-05) is 10.6% below the peak ₹559.25 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹499.80 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 22.2% down from the top, 3.3 months from the start (2026-08-10) to the second bottom (2026-11-18) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 17.6 weeks, 2026-08-10 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-09-11, 2026-10-09), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 98 then 89 (first third = 100); -15.8% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 15.9% over 14 weeks (2026-08-14 → 2026-11-20) and has improved for 4 weeks since; still 15.8% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -3.3%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -7.3% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-05 | Flat base forming for 28 sessions; pivot ₹499.80 is 10.4% above the last close ₹452.85 | no | clear uptrend, prior uptrend, rs recovery, rs outperform |
| Base on top of base | 2026-07-09 | Breakout on 2026-08-06 over the pivot ₹526.00 on volume +96.3% vs normal; last close ₹452.85, -13.9% from the pivot — since fallen below the base's last low (the same base also meets the base on top of base and flat base rules) | no | market new lows |
| Ascending base | 2026-05-26 | Breakout on 2026-08-05 over the pivot ₹514.50 on volume -23.8% vs normal; last close ₹452.85, -12.0% from the pivot — since fallen below the base's last low | no | clear uptrend, three pullbacks, market pullbacks, breakout volume |
| Double bottom | 2026-05-26 | Breakout on 2026-07-10 over the pivot ₹498.00 on volume +9.7% vs normal; last close ₹452.85, -9.1% from the pivot | no | clear uptrend, vs market, base length, second bottom, breakout volume |
| Double bottom | 2026-01-09 | Breakout on 2026-07-09 over the pivot ₹483.10 on volume +13.5% vs normal; last close ₹452.85, -6.3% from the pivot | no | vs market, second bottom, breakout volume |
| Base on top of base | 2026-05-08 | Breakout on 2026-05-26 over the pivot ₹450.00 on volume +4543.0% vs normal; last close ₹452.85, +0.6% from the pivot | no | clear uptrend, prior uptrend, second length, market new lows, consolidation, rs recovery, rs outperform |
| Ascending base | 2026-02-25 | Breakout on 2026-05-26 over the pivot ₹453.85 on volume +4543.0% vs normal; last close ₹452.85, -0.2% from the pivot | no | clear uptrend, prior uptrend, three pullbacks, market pullbacks, rs recovery, rs outperform |
| Double bottom | 2026-02-03 | Breakout on 2026-05-08 over the pivot ₹441.95 on volume +184.5% vs normal; last close ₹452.85, +2.5% from the pivot | no | second bottom, shakeout, upper half, above 10wk, no wedge, rs recovery |
| Cup with handle | 2026-04-10 | Breakout on 2026-05-07 over the pivot ₹432.00 on volume +79.6% vs normal; last close ₹452.85, +4.8% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length, upper half, above 10wk, consolidation, rs in base, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
