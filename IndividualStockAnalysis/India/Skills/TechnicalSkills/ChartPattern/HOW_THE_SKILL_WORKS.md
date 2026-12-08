# How the ChartPattern skill works — every rule, exactly

This document describes what the skill does from start to finish and how
each rule of *Common chart patterns* is turned into a measurement. Every
number below is in `scripts/config.py`; the code for each rule is named so
you can find it.

Two kinds of number appear:

- **Document** — the number is in *Common chart patterns* and is used as written.
- **Skill** — the document states the rule in words only ("rounded", "tight", "clear and definite"). The number is this skill's reading of it. It is marked *Skill* everywhere and can be tuned in `config.py`.

---

## 1. What the skill does, in one paragraph

For each of the 752 NiftyTotalMarket companies, the skill:
1. loads 2½ years of daily prices and volume from the exchanges' own files, adjusted for splits and bonuses;
2. builds weekly bars;
3. looks for every **cup with handle** whose handle formed in the last year;
4. judges each one against **20 rules**: 5 general rules, 5 cup rules, 7 handle rules and 3 pivot/breakout rules;
5. labels where the pattern stands today (breakout, handle forming, …);
6. draws a weekly chart, writes a page per company, and writes one report over all companies.

A pattern **qualifies** only when all 13 **core** rules pass. The other 7 rules are **strengtheners**: shown, but not required.

---

## 2. The steps

```
 exchange files ──► per-company daily data ──► split/bonus adjustment ──► weekly bars
                                                                              │
   report ◄── company pages + charts ◄── status ◄── 20 rules ◄── find every cup with handle
```

| Step | Where | What happens |
|---|---|---|
| 1. Collect | `PriceVolume/fetch_price_volume.py` | Reads NSE's and BSE's daily files, NSE's index closes and NSE's corporate-action file, day by day from 8 July 2024. Stores one CSV per company. |
| 2. Adjust | `fetch_price_volume.adjusted()` | Each earlier price is multiplied by the factors of later splits and bonuses; each earlier volume is divided by them. |
| 3. Bars | `scripts/data.py` | Daily bars: NSE open, high, low and close, with volume = NSE + BSE. Weekly bars: Monday to Friday (open of the first day, highest high, lowest low, last close, summed volume). |
| 4. Find | `patterns/cup_with_handle.py` · `find`, `trace` | Every left peak is followed into a cup, a handle and a breakout (section 4). |
| 5. Judge | `rules.py` and `cup_with_handle.judge` | The 20 rules (section 5). |
| 6. Status | `cup_with_handle.status` | Breakout, handle forming, and so on (section 7). |
| 7. Write | `scripts/scan.py`, `scripts/chart.py` | Charts, company pages, the report, `_patterns.csv`. |
| 8. Check | `scripts/evaluate.py`, `scripts/test_skill.py` | The evaluation and the tests (section 11). |

**Nothing after the day being examined is ever used.** Averages are taken as they stood on the day. Run `scan.py --as-of 2026-06-30` and the skill sees only the data up to that day. The evaluation proves this by re-running every breakout on the bars of the day before.

---

## 3. The data

| Item | Exactly |
|---|---|
| Price | NSE's daily open, high, low, close (the company's EQ series; BE/BZ if it trades there) |
| Volume | NSE volume + BSE volume of the same day |
| Market | Nifty 500 daily closes, from NSE's index file |
| Start | 8 July 2024, when NSE and BSE moved to the current daily file layout |
| Splits, bonuses, consolidations | The ratio NSE states (1:1 bonus → price × 0.5; 10-for-1 split → × 0.1), applied **only if the price on the ex-date bears it out** (within 15%) |
| Demergers | NSE states no ratio, so the ex-date's opening price over the previous close is used |
| An action on a day without trading | Applied on the first trading day after it (e.g. a consolidation during a suspension) |
| A split NSE's file misses | Read from the price only if the overnight move is beyond 0.7× / 1.4×, is a clean ratio (½, ⅕, 10× …) within 4%, **and** BSE shows the same move |
| Dividends | Not adjusted |
| Refresh | `python3 fetch_price_volume.py` reads only the days not yet on file |

---

## 4. Finding a cup with handle (before any rule is applied)

Detection is deliberately permissive. It finds anything shaped like a cup and a handle, so the rules can judge it and the report can say which rule it fails.

| Part | How it is found | Number |
|---|---|---|
| **Left peak** | A day whose high is the highest within 15 sessions (three weeks) on either side | *Skill*: 15 sessions |
| **Cup** | From the left peak, the lowest low that follows, until the right side comes back | — |
| **Not a cup at all** | A decline smaller than 10% is ignored (the depth rule then requires 12%) | *Skill*: 10% |
| **Right side back** | The high is back within 12% of the left peak **and** in the upper half of the base (above the midpoint of peak and cup low) | *Skill*: 12% |
| **Cup too long** | A cup is not followed beyond 260 sessions (a year) | *Skill* |
| **Handle** | From the right side's highest high, the pullback that follows. Each new high restarts the handle. | — |
| **Pivot** | The high of the day the handle starts | Document: "the stock charges upwards from the handle" |
| **Breakout** | The first day that **closes** above the pivot, after a handle of at least 5 sessions | — |
| **Cup without a handle** | The right side runs 3% or more past the left peak before any week-long pullback. Listed, never qualifies | *Skill*: 3% |
| **Base failed** | During the handle, the price falls below the cup's low | — |
| **Handle stalled** | No breakout within 60 sessions (12 weeks) of the handle's start | *Skill*: 60 sessions |
| **Duplicates** | When several left peaks lead to the same handle, the highest is the left peak | — |
| **Which year** | Bases whose handle starts in the last 365 days, or that are still forming on the last day | Document: "the last year" |

---

## 5. The 20 rules

**Core** = must pass for the pattern to qualify. **Strengthener** = reported, not required.
A rule shown as **n/a** cannot be judged yet (for example the breakout volume of a handle still forming, or too little history); it does not count against the pattern.

### 5.1 General rules for strong price patterns — `scripts/rules.py`

Shared by every pattern the skill will ever have.

| # | Document says | Exactly how it is measured | Passes when | Type |
|---|---|---|---|---|
| G1 | "Should have a clear and definite price uptrend prior to beginning of base pattern." | (a) Over the 252 sessions (a year) before the left peak, find the highest high. Is the left peak within 10% of it? A left peak further below is a **lower high** under an earlier top — a base in a downtrend. (b) The 30-week moving average of weekly closes on the peak day, against its value 10 weeks earlier. | (a) within 10% **and** (b) the average is rising. *n/a* with under 63 sessions of history. | **Core** · *Skill*: 10%, 30 weeks, 10 weeks |
| G2 | "Look for at least 30% increase in prior uptrend." | The left peak's high divided by the lowest low of the 252 sessions before it (at least 63 sessions needed), minus 1 | **30% or more** | **Core** · Document: 30% · *Skill*: the one-year look-back |
| G3 | "Constructive patterns have tight price areas — small price variation from high to low of a week." | Each week's range = (weekly high − weekly low) ÷ weekly close. The stock's *usual* range = the median of the 52 weeks before the left peak. A **tight week** has a range at most 60% of the usual. Counted over the last 6 weeks of the base (to the handle's end). | **2 or more** tight weeks | Strengthener · *Skill*: 60%, 2 of 6 weeks |
| G4 | "Look for volume dry ups near the lows of a price pattern." | Take the weeks from the left peak to the handle's start whose low lies in the **lowest quarter** of the cup. The quietest of them, against the base's average weekly volume (left peak to handle start). | **75% or less** | Strengthener · *Skill*: lowest quarter, 75% |
| G5 | "Big volume increases are valuable … accumulation with high volume and price advancing. Check weekly volume." | From the cup's low to the handle's end, week by week. An **accumulation week** closes up on volume ≥ 1.5× the average of the 10 weeks before it. A **distribution week** closes down on such volume. | **At least 1** accumulation week, and **more** accumulation than distribution weeks | Strengthener · *Skill*: 1.5×, 10 weeks |

### 5.2 The cup — `cup_with_handle.judge`

| # | Document says | Exactly how it is measured | Passes when | Type |
|---|---|---|---|---|
| C1 | "The usual correction from the top to bottom varies from 12-15% range to upwards of 33%." / "Deep 50% cuts generally don't work." | Depth = 1 − (cup's lowest low ÷ left peak's high) | **12% ≤ depth < 50%** | **Core** · Document |
| C2 | (the same sentence) | The same depth | **33% or less** (the usual range) | Strengthener · Document |
| C3 | "The stock downturn that exceeds 2.5 times the average market decline are too wide and loose." / "The percentage of decline is a severity of general market decline." | The market's decline = the Nifty 500's deepest fall (peak close to later trough close) between the left peak's date and the cup low's date. Ratio = cup depth ÷ market decline. | **Ratio ≤ 2.5** (n/a without market data) | **Core** · Document: 2.5× |
| C4 | "The bottom part of the U should be rounded rather than narrow V." | Count the cup's weekly closes (left-peak week to the week the right side comes back) that lie in the cup's **lower third** (below cup low + ⅓ × (peak − cup low)). | **At least 40%** of the cup's weeks **and** at least 3 weeks | **Core** · *Skill*: lower third, 40%, 3 weeks. A straight V spends about ⅓ of its time there; a U with a month-long bottom over half. |
| C5 | "The base length or bottom can be 3-6 months." | Calendar days from the left peak to the breakout (or to the handle's last day if no breakout yet), ÷ 30.44 | **2.75 to 6.25 months** | **Core** · Document: 3–6 months · *Skill*: ± a quarter month |
| — | "Best choice the stocks with base patterns that deteriorate the least." | Not a pass/fail rule: the **cup vs market** ratio (C3) is shown beside every pattern in the report, so the shallowest bases relative to the market stand out | — | Shown |

### 5.3 The handle — `cup_with_handle.judge`

| # | Document says | Exactly how it is measured | Passes when | Type |
|---|---|---|---|---|
| H1 | "Generally takes more than 1 or 2 weeks to form. Can take up to 6 weeks also." | Sessions from the handle's start (the pivot day) to the day before the breakout (or to today) | **5 to 30 sessions** (1 to 6 weeks) | **Core** · Document |
| H2 | "Has a downward shakeout." | The handle's lowest low must come **after its first three days** and be at least 0.5% **below** the lowest low of those first three days, so the price shakes out downward. *n/a* if the handle is shorter than 4 sessions. | Both | **Core** · *Skill*: three days, 0.5% |
| H3 | "Volumes may dry up near the lows of the handle." | For each day of the handle, the average volume of the 5 sessions ending that day (within the handle). The quietest of these, against the average daily volume of the 50 sessions before the handle. | **75% or less** | Strengthener · *Skill*: 5 sessions, 75% |
| H4 | "Form in the upper half of the base structure." / "Handles that form in the bottom half … are weak." | The handle's lowest low against the base's midpoint = cup low + ½ × (left peak − cup low) | **Handle low ≥ midpoint** | **Core** · Document |
| H5 | "Form above the 10 week moving average line." / "… below 10 week moving average are weak." | The 10-week moving average **as it stood on the day of the handle's low** = (the 9 completed weekly closes before + that day's close) ÷ 10 | **Handle low ≥ that average** (n/a with under 10 weeks of history) | **Core** · Document: 10 weeks |
| H6 | "Upward wedging of handle is also error prone." | Straight-line (least-squares) slopes of the handle's daily lows and daily highs, from the day after the pivot | Fails if **both slopes rise**. *n/a* under 4 sessions. | **Core** · *Skill*: the slopes as the test of "wedging" |
| H7 | "Price drop in an handle should be contained within 10-12% unless stock forms a very big cup." | 1 − (handle's lowest low ÷ pivot) | **≤ 12%**, or **≤ 15%** for a very big cup (depth ≥ 33% or base longer than 6 months) | **Core** · Document: 12% · *Skill*: 15% and the "very big cup" test |

### 5.4 Pivot and breakout — `cup_with_handle.judge`

| # | Document says | Exactly how it is measured | Passes when | Type |
|---|---|---|---|---|
| P1 | "Pivot points usually happen 5-10% below stocks previous peak." | 1 − (pivot ÷ left peak's high) | **5% to 10%** | Strengthener (the document says "usually") · Document |
| P2 | "Volume should be at least 40-50% abve normal." / "Major breakouts volume up 200%, 500%, 1000%." | Breakout day's volume (NSE + BSE) against the average of the 50 sessions before it. +200% and more is labelled a **major breakout**. | **+40% or more**. *n/a* while the handle is still forming. | **Core** · Document: 40% · *Skill*: 50 sessions as "normal" |
| P3 | "The stock charges upwards from the handle." | The breakout day closes above the pivot (by definition) **and** in the upper half of that day's high-to-low range | Upper half | Strengthener · *Skill*: the upper half of the day's range |

### 5.5 The 13 core rules at a glance

G1 clear uptrend · G2 30% prior rise · C1 depth 12–50% · C3 ≤ 2.5× the market · C4 rounded · C5 base 3–6 months · H1 handle 1–6 weeks · H2 shakeout · H4 upper half · H5 above the 10-week average · H6 no upward wedge · H7 handle drop ≤ 12% · P2 breakout volume +40%

---

## 6. When a pattern qualifies

```
qualifies  =  stage is "breakout" or "handle forming"
              AND no core rule FAILS
              (a core rule that is n/a — not yet judgeable — does not count against it)
```

So a **handle still forming** can qualify "so far": its breakout volume (P2) is n/a until the breakout happens. Its pivot is the price to watch, and the breakout must then come on volume at least 40% above normal.

---

## 7. Stages and what the status line says

| Stage | Meaning | Judged on |
|---|---|---|
| **Breakout** | A close above the pivot after a handle of 5+ sessions. Status gives the date, the breakout volume vs normal, and the last close vs the pivot. Adds "since fallen below the handle's low" when it has. | All 20 rules |
| **Handle forming** | No breakout yet; the handle is 5+ sessions old and still intact today. Status gives the sessions so far and how far the pivot is above the last close. | All rules (P2 n/a) |
| **Right side at the high — handle not yet formed** | Back near the peak, but less than 5 sessions of pullback so far | Never qualifies |
| **Cup forming — right side not yet recovered** | Still down from the left peak; only the latest one is kept | General and cup rules only |
| **Cup without a handle** | Ran 3%+ past the left peak with no week-long pullback | General and cup rules only |
| **Base failed** | The handle broke below the cup's low | All rules (it fails) |
| **Handle stalled** | No breakout within 12 weeks | All rules |

---

## 8. Which pattern leads a company's page and chart

A company can have several bases in a year. The page and the chart lead with, in this order:
1. a qualifying pattern whose handle is forming now;
2. a qualifying breakout (the most recent first);
3. any handle forming now;
4. any other breakout;
5. a right side or cup still forming;
6. anything else.

Within each group the most recent comes first. The others are listed under "Other bases found in the year". A company with no base gets the **general rules as they stand today**: the rise into its latest 52-week high, its last weeks' tightness, and its accumulation over the last quarter.

---

## 9. What each output contains

| Output | Contents |
|---|---|
| `CHART_PATTERN_REPORT.md` | **1** qualifying breakouts of the last 21 sessions (pivot, breakout volume, last close vs pivot, depth, cup vs market, base length, handle length) · **2** qualifying handles forming now (pivot and distance to it, handle so far, handle drop, volume drying up, tight weeks) · **3** earlier qualifying breakouts of the year and what followed (best, worst and latest close vs the pivot) · **4** near misses: fail exactly one core rule, which is named with its measurement · **5** how many cups fail each core rule · **6** how each rule is read · **7** every company with its status |
| `companies/<SYMBOL>.md` | The chart; where the stock stands (last close, 52-week high and low, 10- and 30-week averages, average volume); the pattern's key levels (left peak, cup low, pivot, handle low, breakout, last close); **all 20 rules** with the document's words, the exact measurement and pass / fail / n/a; the other bases of the year |
| `charts/<SYMBOL>.png` | Weekly bars (range, open tick, close tick); the 10-week and 30-week averages; the cup shaded blue and the handle orange; left peak, cup low, pivot line and breakout marked; weekly NSE + BSE volume with its 10-week average, the breakout week outlined |
| `_patterns.csv` | One row per base found, with every rule's result — for filtering in a spreadsheet |

---

## 10. A worked example — Varroc Engineering (qualifies)

| Step | Value |
|---|---|
| Left peak | ₹630.00 on 4 Feb 2026 |
| Cup low | ₹462.00 on 30 Mar 2026 → depth **26.7%** |
| Market over those weeks | Nifty 500 fell 13.7% → cup is **1.9×** the market |
| Pivot (handle start) | ₹606.55 on 5 Jun 2026, 3.7% below the left peak |
| Handle low | ₹560.00 on 11 Jun 2026 → handle drop **7.7%**, 7 sessions long |
| Breakout | Closed ₹623.00 on 16 Jun 2026 on volume **+315%** vs the 50-day average (a major breakout) |
| Now | ₹815.00, +34.4% from the pivot |

| Rule | Measured | Result |
|---|---|---|
| G1 clear uptrend | left peak 9.3% under the year's high (within 10%); 30-week average rising | pass (core) |
| G2 30% prior rise | +68.4% from ₹374.10 | pass (core) |
| G3 tightness | 1 tight week of the last 6 (needs 2) | fail (strengthener) |
| G4 dry-up at the low | quietest week near the low at 42% of the base's average | pass |
| G5 accumulation | 2 heavy up weeks, 0 heavy down weeks | pass |
| C1 depth | 26.7% | pass (core) |
| C2 usual depth | ≤ 33% | pass |
| C3 vs market | 1.9× (limit 2.5×) | pass (core) |
| C4 rounded | 6 of 14 weekly closes (43%) in the lower third | pass (core) |
| C5 base length | 4.3 months | pass (core) |
| H1 handle length | 7 sessions | pass (core) |
| H2 shakeout | handle low 1.2% under its first days' low, made later | pass (core) |
| H3 handle dry-up | quietest 5 sessions at 27% of normal | pass |
| H4 upper half | ₹560 ≥ midpoint ₹546 | pass (core) |
| H5 above 10-week average | ₹560 ≥ ₹550.45 | pass (core) |
| H6 no upward wedge | lows rising, highs falling | pass (core) |
| H7 handle drop | 7.7% (limit 12%) | pass (core) |
| P1 pivot 5–10% below peak | 3.7% (closer than usual) | fail (strengthener) |
| P2 breakout volume | +315% | pass (core) |
| P3 charges up | closed in the upper half of the day's range | pass |

All 13 core rules pass, so the pattern **qualifies**. Two strengtheners do not: tightness and the pivot's place.

---

## 11. How the skill is checked

**Tests** (`scripts/test_skill.py`, 21, offline):
- **A textbook cup with handle qualifies**, and one variant breaks each rule in turn: a narrow V, a 50% cut, a cup too deep for the market, a handle in the lower half, an upward-wedging handle, a weak-volume breakout, too deep a handle, a right side running through the peak, no prior uptrend, a base under an earlier top, and too little history.
- **No lookahead:** a breakout's cup is found the day before, with the same pivot.
- **The data:** weekly bars and averages, the split adjustment, the market's fall.
- **The collector's corporate actions:** a superseded ex-date, an action during a suspension, and a split NSE missed (accepted only with BSE agreeing).

**Evaluation** (`scripts/evaluate.py` → `CHART_PATTERN_EVAL.md`), from the last run:

| Check | Result |
|---|---|
| E1 every company has every trading day | 752 companies, 600 trading days; one suspension and one stock trading once a week, reviewed |
| E2 NSE vs BSE closes the same day | 99.72% within 1% |
| E3 every corporate action borne out by the price | 115 of 115; no unexplained large overnight move |
| E4 adjusted prices vs an independent source (Yahoo) | 752 of 752 within 1% |
| E5 no lookahead: every breakout found the day before | 719 of 719 |
| E6 what breakouts did afterwards | descriptive; qualifying vs failing one rule vs failing more |

---

## 12. The skill's own numbers — the ones to tune

Every number the document does not give, in one list (`config.py`):

| Setting | Value | Rule |
|---|---|---|
| `PEAK_NEAR_HIGH` | 10% | G1 — left peak within this of the year's high |
| `PRIOR_MA_WEEKS`, `PRIOR_MA_RISE_WEEKS` | 30, 10 | G1 — the rising 30-week average |
| `PRIOR_LOOKBACK`, `PRIOR_LOOKBACK_MIN` | 252, 63 sessions | G1, G2 — look-back for the uptrend |
| `TIGHT_REL`, `TIGHT_MIN_WEEKS`, `TIGHT_LAST_WEEKS` | 60%, 2, 6 | G3 — tight weeks |
| `DRYUP_RATIO` | 75% | G4, H3 — volume dry-up |
| `ACCUM_VOL` | 1.5× | G5 — a big-volume week |
| `ROUND_LOWER_PART`, `ROUND_MIN_SHARE`, `ROUND_MIN_WEEKS` | ⅓, 40%, 3 | C4 — rounded bottom |
| `BASE_MONTHS_TOLERANCE` | ¼ month | C5 |
| `SHAKEOUT_UNDERCUT` | 0.5% | H2 |
| `HANDLE_MAX_DROP_BIG`, `BIG_CUP_DEPTH` | 15%, 33% | H7 — the "very big cup" exception |
| `NORMAL_VOL_SESSIONS` | 50 | P2, H3 — "normal" volume |
| `LIP_WINDOW` | 15 sessions | detection — a left peak |
| `DETECT_MIN_DEPTH` | 10% | detection — smallest decline looked at |
| `RIGHT_SIDE_NEAR` | 12% | detection — right side back near the peak |
| `RIGHT_SIDE_OVER` | 3% | detection — a cup without a handle |
| `HANDLE_TRACK_MAX`, `MAX_CUP_SESSIONS` | 60, 260 sessions | detection — how long a handle / cup is followed |
| `RECENT_BREAKOUT_SESSIONS` | 21 | report — "breakouts in the last month" |

---

## 13. Limits

- **History:** data starts on 8 July 2024, so a left peak early in that history has less than a year before it. G1 and G2 then use what there is (three months at least), or show n/a.
- **Prices:** NSE prices are used; BSE contributes volume, and serves as a check.
- **Dividends:** prices are not adjusted for dividends, so a large special dividend shows as a small gap.
- **The market rule (C3) is strict in calm markets:** when the Nifty 500 barely fell during a cup, even a modest cup fails it. This follows the document as written.
- **Qualitative rules:** where the document is qualitative, the numbers in section 12 are this skill's reading. They are stated wherever they are used and are meant to be tuned.
- **Patterns:** only the cup with handle so far. A new pattern is added as a module beside `patterns/cup_with_handle.py` and is judged with the same general rules (G1–G5).
