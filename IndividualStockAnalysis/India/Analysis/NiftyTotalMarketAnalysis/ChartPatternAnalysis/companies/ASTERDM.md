# ASTERDM — Aster DM Quality Care Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-12-14 over the pivot ₹802.80 on volume +55.1% vs normal; last close ₹856.10, +6.6% from the pivot.** Does not qualify — fails vs market, rounded, upper half, no wedge, rs recovery, rs outperform.

**§11:** +6.6% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/ASTERDM.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +37.4%, Nifty 500 +2.9%, Nifty Midcap 150 +4.2%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2018-02-26 (8.8 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 2.01x the average day of the 10 weeks before them — heavier — week by week 0.82x → 3.16x → 2.12x (mixed), while the price went +13.1%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,375,810 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 1,133,752 | 0.82x | +2.0% |
| 2026-12-11 | 5 | 4,345,511 | 3.16x | +2.8% |
| 2026-12-15 (in progress) | 2 | 2,922,994 | 2.12x | +7.9% |
| **The 3 weeks** | 12 | 2,770,192 | **2.01x** | **+13.1%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹856.10 | ₹891.30 | ₹519.10 | 4.0% | ₹742.99 | ₹766.98 | 1,642,583 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹891.30 | 2026-08-10 | ₹891.30 |
| cup low −28% ₹638.00 | 2026-10-23 | ₹638.00 |
| Pivot | 2026-11-25 | ₹802.80 |
| Breakout | 2026-12-14 | ₹825.75 |
| Last close | 2026-12-15 | ₹856.10 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 71.7% from ₹519.10 (2026-02-04) to ₹891.30 (2026-08-10) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 3.6%; the stock's usual weekly range 6.1%); ranges 6.6%, 6.8%, 5.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 22.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08, 2026-12-11); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 28.4% from the left peak ₹891.30 (2026-08-10) to the low ₹638.00 (2026-10-23) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 28.4% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 28.4% against the Nifty 500's 9.8% over the same weeks: 2.9x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 5 of the cup's 16 weekly closes (31.2%) in its lower third (≤ ₹722.43) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 4.1 months, 2026-08-10 to 2026-12-14 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 13 sessions (2.6 weeks) from 2026-11-25 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹725.10 on 2026-12-02, 3.6% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 50.3% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹725.10 against the base's midpoint ₹764.65 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹725.10 against the 10-week average ₹715.75 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 9.7% from the pivot ₹802.80 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹802.80 is 9.9% below the left peak ₹891.30 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +55.1% against the 50-day average on 2026-12-14 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹825.75, +2.9% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 28.4% down from the top, 2.4 months from the start (2026-08-10) to the low (2026-10-23) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 17.2 weeks, 2026-08-10 to 2026-12-11 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-08-21); 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-01), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | a head-and-shoulders bottom: shoulders 2026-09-16 ₹729.05 and 2026-11-09 ₹703.60, head 2026-10-23 ₹638.00 | ❌ **fail** |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 95 then 96 (first third = 100); -6.0% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 18.0% over 11 weeks (2026-08-07 → 2026-10-23) and has improved for 7 weeks since; still 10.7% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-11: the stock -2.5%, the Nifty 500 +9.6% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +5.3% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Ascending base | 2026-03-30 | Breakout on 2026-12-14 over the pivot ₹802.80 on volume +55.1% vs normal; last close ₹856.10, +6.6% from the pivot | no | three pullbacks, market pullbacks, rs recovery, rs outperform |
| Base on top of base | 2026-06-10 | Breakout on 2026-08-05 over the pivot ₹839.40 on volume +89.2% vs normal; last close ₹856.10, +2.0% from the pivot (the same base also meets the flat base rules) | no | market new lows, three bottoms |
| Base on top of base | 2026-05-04 | Breakout on 2026-06-09 over the pivot ₹785.00 on volume +134.3% vs normal; last close ₹856.10, +9.1% from the pivot (the same base also meets the flat base rules) | no | market new lows |
| Cup with handle | 2025-10-23 | Breakout on 2026-04-27 over the pivot ₹709.60 on volume +156.5% vs normal; last close ₹856.10, +20.6% from the pivot | no | vs market, rounded, shakeout, no wedge, heavy selling |
| Base on top of base | 2026-03-06 | Breakout on 2026-04-27 over the pivot ₹709.60 on volume +156.5% vs normal; last close ₹856.10, +20.6% from the pivot (the same base also meets the flat base rules) | no | clear uptrend |
| Ascending base | 2026-01-22 | Breakout on 2026-04-24 over the pivot ₹695.80 on volume +47.1% vs normal; last close ₹856.10, +23.0% from the pivot | no | clear uptrend, three pullbacks, higher lows, market pullbacks |
| Double bottom | 2026-01-07 | Breakout on 2026-02-11 over the pivot ₹586.90 on volume +341.3% vs normal; last close ₹856.10, +45.9% from the pivot | no | clear uptrend, vs market, base length, consolidation, heavy selling, rs in base, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
