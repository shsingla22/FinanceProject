---
name: management-change
description: Find every NiftyTotalMarket company going through a management change — the promoters / owners changing, or the CEO / MD or CFO changing — from the text of exchange filings, NSE's shareholding and takeover registers, bulk and block deals and the stored conference calls; then give each company's last three years of financials and the track record of the outgoing and the incoming management. Use when asked which companies have a new owner, a new promoter, an open offer, a new CEO, MD or CFO, or to analyse a company after such a change.
---

# ManagementChangeSkill

Two kinds of management change, for every company in the NiftyTotalMarket:

1. **Ownership** — the promoters or owners of the company changing: a change
   of control (completed or in progress), a large stake change under the same
   controller, a hand-over inside the promoter family.
2. **The seat** — the chief executive (CEO, Managing Director, MD & CEO,
   Chairman & Managing Director, an Executive Chairman who is the chief
   executive) or the CFO (or Director (Finance) of a public-sector company)
   changing.

## What the report lists

The run reads everything above; the REPORT is kept to what changes who runs
the company, in four sections:

1. **Companies where the ownership is changing** — a change in WHO the
   promoters are, completed or in progress, of three kinds: a **new
   controlling owner**; a **new co-promoter** beside one who stays (Aster
   DM: the Moopen family stays, Blackstone joins through the merger); a
   **promoter exit** with nobody arriving (EPL's promoter sold to the
   market). Each row gives the OUTGOING promoter and **its final holding**
   (0% when it sold out; what it kept, and that it is now a public
   shareholder, when it did not), the NEW promoter and **its final holding**
   (what it will hold on completion while the change is in progress), **how
   the stake was acquired** — every route, in order: share purchase from the
   earlier promoter (buyout), open offer, preferential issue, warrants,
   merger or scheme, insolvency resolution, block or bulk deal, acquisition
   of the parent, rights issue, gift or inheritance, market sale,
   reclassification — and who is STAYING. A promoter who remains a promoter
   is never shown as outgoing, and each owner is named by who ultimately
   stands behind it, with its vehicles in brackets. The same two things are
   repeated in words in the explanation under the table: a **Final
   shareholding** line (each side, the figure, and the date or condition it
   stands on) and a **How the stake was acquired** line (from whom, by which
   routes, how much each gave, at what price; for an exit, how the promoter
   left). Where the promoter who left held under 5% the row and the
   block under it say so (India Shelter's founder, 1.45%). A promoter
   selling a block while keeping control, shares moving inside a promoter
   family, and **the same owner moving its holding between its own
   vehicles** (Aadhar Housing: one Blackstone fund to another, open offer
   and all) are read and kept in `_ownership_changes.csv` but not counted;
   the last are shown in a short table of their own. Under the list, for each company,
   **how the change was structured and its timeline**: the legs of the deal
   (share purchase agreement, preferential issue, warrants, open offer, block
   deal, scheme, insolvency resolution, reclassification) with from, to,
   shares, % of capital, price and status; then one dated table of what
   happened when and what the incoming owner, the outgoing owner and the
   promoter group held after each step — the documents' steps in plain type,
   and in italics the exchange's own record of the same change (the
   quarter-end promoter holding from NSE's register, Reg 29 disclosures,
   bulk and block deals); then before, after and what is still to come.
   Beside every date of the timeline are three columns of **the share
   price**: the NSE close on that date, the move on the day (against the
   previous session's close) and the move since the previous step; under the
   table, the price from the last close before the first step to the latest
   close, beside the Nifty 500. "Deal price" is the transaction's own price.
   The report shows the steps that move shares, change a holding, pass
   control or are a firm milestone; `companies/<SYMBOL>.md` has every dated
   step.
2. **The incoming owners** — for each company in section 1, who the new owner
   is, who controls them, their size and own numbers, what else they own,
   their record, why they are buying, what they plan, the board changes, the
   price and the open offer, how it is paid for, approvals, disclosed
   concerns, and what the documents do not say.
3. **MD / CEO changes** — the company's own chief executive only (Managing
   Director, CEO, MD & CEO, Chairman & Managing Director). CFO changes are
   read and kept in `_seat_changes.csv` but not listed; other directors, the
   heads of divisions and subsidiaries, deputies and re-appointments never
   count.
4. **The new MDs and CEOs** — for each incoming person: when they take the
   seat and whom they replace, background, whether they have run a company
   before, earlier roles, their record at an earlier company where it is on
   file, the filing's own profile, and the company they take over in one
   line. An interim holder who has already handed over is in list 3 only.

`scripts/analyze.py` sets the scope in two constants, `REPORT_OWNERSHIP` and
`REPORT_SEAT_GROUPS` (add `"CFO"` to bring the CFO lists back). Each listed
company's three years of financials, the outgoing management's record and
the call passages are in `companies/<SYMBOL>.md`.

**Listed companies only.** A company that has stopped trading — bought out
and taken off the exchange, delisted under a resolution plan, merged away —
is not reported in any section. Two tests, neither a guess:

- *the exchange's price files*: no trade in the last five sessions on file,
  under the company's own symbol or the symbol its ISIN carries today (a
  renamed symbol — AKZOINDIA → JSWDULUX, ICICIPRULI → ICICILIFE — has not
  stopped trading);
- *the ownership documents*: the change itself takes THIS company off the
  exchange (a delisting offer, a plan under which its shares stand
  delisted). A parent or a subsidiary being delisted does not count.

Whatever is left out is named, with the reason, in a short table at the end
of the report, and in `_ownership_changes.csv` (`left_out_of_report`). With
no price files on hand the first test is unknown and leaves nothing out.

## The rule the skill is built on

**A headline decides nothing.** "…has informed the Exchange about change in
Management" is the headline of a new head of internal audit and of a new CEO
alike. Every filing's TEXT is read; the exchange's own registers are read
beside it; a reading model then reads each candidate company's complete
documents and decides; and every name and quote it gives is checked against
the documents before it is reported.

## Sources

| Source | What it shows | Where it is kept |
|---|---|---|
| NSE filings in the management, board and takeover categories — Change in Management, Appointment, Change in Director(s), Resignation, Resignation of Director/KMP/SMP, Cessation, Retirement, Disclosure under SEBI Takeover Regulations, open-offer categories | Read in full (15 pages): PDFs through `pdftotext`, then PyPDF2; a `.zip` is opened and its structured XML read (NSE files resignations as XBRL: `TypeOfChange`, `DesignationOfDesignatedPerson`, `NameOfDesignatedPerson`, `ReasonOfResignationInBrief`); a scanned letter goes through OCR when `rapidocr-onnxruntime` is installed | `ManagementChange/NiftyTotalMarket/_filings.csv.gz`, `text/` |
| Every other material filing — board outcomes, press releases, updates, acquisitions, agreements, schemes, news verification | The first pages the all-filings store already keeps | `Announcements/NiftyTotalMarket/_all_filings.csv.gz` |
| NSE shareholding register | Promoter-and-group % quarter by quarter, with the company's notes | `_shareholding.csv` |
| NSE Regulation 29 feed | Every acquisition or sale disclosed under the takeover code: who, promoter or not, the holding after | `_sast_reg29.csv` |
| NSE bulk and block deals | A client selling or buying a large slice | `_deals.csv` |
| Stored conference calls | What management said; and the transcript's own list of who the CEO / MD / CFO is | `ConferenceCalls/NiftyTotalMarket/` |
| Statements (screener.in, consolidated), annual-report management history, bhavcopy closes | Financials and track records | `ProfitStatement/`, `BalanceSheet/`, `CashFlow/`, `WorkingCapital/`, `ManagementInfo/`, `Announcements/_bhav_bundles/` |

BSE's announcement API and SEBI's site refuse this environment; every
universe company is NSE-listed and Regulation 30 / SAST disclosures go to
both exchanges, so the NSE record is the complete one.

## Steps

1. **Collect** — `ManagementChange/fetch_management_change.py` refreshes the
   all-filings store to today, reads every management / takeover filing of
   the window in full, and pulls the Reg 29 feed, the deals and the
   shareholding register for every member. Re-runs read only what is new;
   `--retry no-text,skipped,failed,zip,short` re-reads what gave no text.
2. **Mechanical read, for recall** (`scripts/mgmt.py`).
   - *The seat*: every mention of a CEO / MD / CFO seat with an appointment
     word or a cessation word inside the same two sentences. A
     re-appointment is recognised and not counted. SEBI's table labels
     ("Reason for change viz. appointment, re-appointment, resignation,
     removal, death or otherwise") are blanked first — they print every event
     word in every filing. A deputy seat, the seat of a division ("CEO –
     Emerging Business"), and a letter addressed to the MD are marked and not
     counted. In a category that is not about management the mention must be
     in the opening of the document.
   - *Ownership*: the promoter holding moved five points, or crossed 50%,
     25% or nil (register); promoters sold 5% or an outsider reached 25%
     (Reg 29); one client sold 5% net (deals); an open-offer filing; or text
     that speaks of control, an open offer or a promoter reclassification
     WITH THIS COMPANY AS THE TARGET (a company buying another is not
     changing hands). Two smaller signs together also qualify.
   - *Calls*: "our new CFO", "taken over as", "stepping down", "open
     offer", "new promoter"; and the roster — a seat whose listed holder
     differs between the first and the last call of the window.
3. **The judge, for precision** (`scripts/analyze.py`, `scripts/judge.py`).
   One forced-choice question per candidate company and kind over its
   COMPLETE documents (all of them when they fit; otherwise every filing's
   opening pages first, then whole filings shortest first).
   - Seat: one entry per seat — outgoing (name, last day, reason, in their
     words, since when), incoming (name, effective date, interim or not,
     internal / external / promoter family, age, qualifications, experience,
     every earlier role with employer and years, the filing's own profile),
     status, the verbatim sentence. Re-appointments, title changes, division
     heads, deputies and other senior management are returned as "not a
     change" with the reason, so the reader sees they were read.
   - Ownership: one of change of control · control change in progress ·
     stake change, same controller · within the promoter family · dilution
     only · none — with the outgoing and incoming owner, stakes, price, mode,
     the open offer, the dates, what changes on the board, and what the
     documents say about the buyer.
   The model is `MGMT_JUDGE_MODEL`, else the default set in
   `scripts/judge.py`, through the `claude` CLI. Answers are cached by the
   documents' content, the prompt and the model (`.judge_cache.json`), so
   changing the model re-reads everything.
3b. **The incoming owner, read in depth.** For every change of control a
   third question is put over the complete ownership documents (open-offer
   announcements and letters of offer, share purchase agreements, exchange
   disclosures, the calls): the profile of the incoming owner listed in
   section 2. Where the buyer is itself a universe company its last three
   years are added, and NSE's Reg 29 feed shows where else it has disclosed
   a stake. Nothing is added from outside the documents; a line the
   documents do not answer says "not stated".
3c. **How the change was structured.** For the same companies a fourth
   question sets out the legs and EVERY dated step in the documents, with
   the holdings after each (`analyze.judge_structure`); `exchange_events`
   adds the exchange's dated rows mechanically; `key_steps` picks what the
   report shows. A holding is printed only where the documents or the
   exchange state it — never estimated.
3d. **The ownership verdict is held to its own lists** (`analyze.settle_own`).
   The reading sorts every promoter into leaving / staying / arriving and
   names the ultimate owner of each; the kind of change then follows from
   the lists, whatever the reading called it: the same sponsor on both
   sides is "same owner, different vehicle"; somebody arriving while a
   promoter stays and nobody leaves is a new co-promoter; somebody leaving
   with nobody arriving is a promoter exit; a holder named in two lists
   stays. `same_ultimate_owner` compares the ultimate owners the reading
   named and, failing that, the entities' own names ("BCP …" on both
   sides).
   The same reading gives each side's **final holding** and **the routes of
   acquisition** (`final_of`, `routes_of`). A total the reading states is
   used; without one the holders' own final stakes are added up when every
   one is given; otherwise the cell says "not stated" — a holding is never
   estimated. A stated total must be a figure of the record (in the filings'
   text, or the holders' own stakes, or nil): `checks.final_holdings_in_record`.
   An open offer the reading itself records is always one of the routes.
3f. **The share price beside each step** (`track.step_prices`,
   `analyze.timeline_rows`). The close comes from the exchange's daily price
   file of that date; when the market was shut that day the NEXT session's
   close is used and the cell names it. The company is read under the symbol
   it carried on the day (`track.symbol_on`, from NSE's list of symbol
   changes: JSWDULUX was AKZOINDIA until 15 April 2026). Prices are shown as
   they traded; the MOVES allow for every split and bonus with an ex-date in
   between (`track.corporate_actions`, from the corporate-action file inside
   each day's price bundle) and say so under the table; a demerger,
   consolidation or capital reduction in between is marked † as not
   comparable; rights issues and dividends are not adjusted for. A date after
   the last price file, or before the first, is a dash. Every step with its
   price is also in `_ownership_timelines.csv`.
3g. **The return since the announcement** (`track.returns_since`,
   `analyze.returns_of`). For every ownership change: the share price at the
   announcement — the close on the day the change was first shown, the next
   session's when the market was shut — the present share price (the latest
   close on file), the total move, and the CAGR once a year has passed (a
   few months' move is not annualised), beside the Nifty 500 over the same
   days. Price only; splits and bonuses since are allowed for and the old
   price is also given in today's shares; a demerger in between is marked †.
   In the table (three columns), in each explanation, in the CSVs, and — in
   the multi-year report — as a table of every change ranked by CAGR.
3h. **How the change happened, and like changes together** (`analyze.change_way`,
   `way_cell`, `by_way`, `returns_by_way`). Every route the reading found is
   reduced to the ONE way that decided the change: an insolvency plan, a
   merger or scheme, the parent being bought come first; then, where a new
   owner arrives, a preferential issue to it, a share purchase from the
   promoter, an open offer or market purchases alone; where nobody arrives,
   a sale on the market, a private sale, or reclassification alone. The
   ownership table carries it in bold right after the return columns (the
   other routes in brackets), and its rows are grouped by it — every
   preferential issue together, every insolvency together. A summary table
   gives, per way, the median return till today, the median CAGR and how
   many beat the Nifty 500. The MD / CEO table carries the return since the
   new chief took the seat (or since it was announced, before that).
3e. **Still listed?** (`track.trading_statuses`, `analyze.listing_of`,
   `analyze.left_out`). Each company's last trade is read from the daily
   price files, following a changed symbol through its ISIN; the ownership
   question also asks what the change does to the company's own listing
   (`listing_after`). A company not trading, or being delisted by the change,
   is left out of every section and named in the "Left out" table.
4. **Check** — a change is reported only when it is a change, falls in the
   window, and the people named are in the documents. The window is judged
   by the EVENT — the day the new person takes the seat or the old one
   leaves — not by a later shareholders' vote; and because a change is
   often announced months before it takes effect, the filings of the 120
   days before the window opens are read as well. Each carries
   `verified` (names and an eight-word run of the quote found in the text);
   an unverified one is printed with a warning.
5. **Analyse each company with a change** (`scripts/track.py`).
   - *Financials*: the last three fiscal years — revenue, operating profit,
     PAT with growth and margins, cash from operations, free cash flow, ROCE,
     ROE, borrowings, debt / equity, working-capital days — computed here
     from the stored statements (lenders use Revenue / Financing profit).
     The share price from the close before the announcement to the latest
     close, beside the Nifty 500; not compared across a split, bonus or
     demerger.
   - *Outgoing*: the company's results while the person held the seat — from
     the fiscal year before they took it to the last full year they held it:
     sales, operating profit and PAT growth a year, margin, ROCE, ROE and
     borrowings start to end. The start comes from the filing, else from the
     annual reports on file (a floor). When neither says, the last five years
     are shown as context only and said to be so. It is the record of the
     company under them, not a claim about what one person caused.
   - *Incoming*: the filing's own profile, age, qualifications, experience
     and earlier roles; seats the annual reports on file show them in at any
     universe company; and — where an earlier TOP seat was at a universe
     company — that company's results in those years. For a new owner: what
     the documents say about the buyer, and its own three years when it is a
     universe company.
   - *Calls*: every question about the change with every answer to it, uncut.
6. **Report** — `MANAGEMENT_CHANGE_REPORT.md` in the four sections above.
   `companies/<SYMBOL>.md` carries, for each listed company, what is
   changing, the financials, both track records, the incoming owner's
   reading in full and the call passages.
7. **Evaluate** — `scripts/evaluate.py` (below). Run it after every run.

## Run

```bash
cd IndividualStockAnalysis/India
python3 ManagementChange/fetch_management_change.py            # collect (365 days; price files of the last sessions too)
python3 ManagementChange/fetch_management_change.py --only filings --no-refresh --retry no-text,skipped,failed,zip,short
cd Skills/ManagementChangeSkill/scripts
python3 analyze.py run --workers 6                             # last 365 days
python3 analyze.py run --only RBLBANK,EPL                      # some companies
python3 analyze.py run --quick                                 # no judge
python3 analyze.py render                                      # re-render the saved run
python3 evaluate.py                                            # the evaluation
python3 -m pytest -q test_skill.py                             # offline tests
```

Optional, for scanned letters: `python3 -m pip install rapidocr-onnxruntime`
(with poppler's `pdftoppm`). Without it a scan is recorded as `no-text` and
shows in the evaluation.

## Several years — the promoter changes only

`analyze.py history --years 5` reads the ownership part over five years: the
ordinary run, a year at a time, with the MD / CEO reading switched off
(`run --part ownership`), then one report of every change of promoters,
newest year first — the same table (outgoing and new promoter, their final
holdings, how the stake was acquired), the same timelines with the share
price beside each step, the same analysis of each incoming owner. A change
announced in one year and completed in the next is read in both and listed
once (`merge_history`). Each year keeps its own readings in the judge cache.

The older years need their data first — `ManagementChange/fetch_history.py`:

```bash
cd IndividualStockAnalysis/India
python3 ManagementChange/fetch_history.py --years 5 --stage registers   # filings index, Reg 29, deals, price files
python3 ManagementChange/fetch_history.py --years 5 --stage plan        # what would be read, by year and reason
MGMT_NO_OCR=1 python3 ManagementChange/fetch_history.py --years 5 --stage read --workers 12
cd Skills/ManagementChangeSkill/scripts
python3 analyze.py history --years 5 --workers 8                        # the five runs and the report
python3 analyze.py history --years 5 --render                           # re-render from the runs on file
python3 evaluate.py --history ../../../Analysis/NiftyTotalMarketAnalysis/ManagementChangeAnalysis/PromoterChange5Y
```

What the older years rest on. The store of every filing's first pages begins
in 2024; before it the text read in full is (a) every filing in an ownership
category — open offers, offers for sale, schemes, delistings; (b) around each
move the exchange's registers show (a point or more in the quarterly promoter
holding, a Reg 29 disclosure by a promoter of a point or more or by an
outsider reaching 10%), every board outcome, update, press release,
shareholders' meeting, agreement and takeover disclosure of that company from
five months before to eight months after; (c) for every company, any such
filing whose index line itself speaks of promoters, control, an open offer or
reclassification. Scanned letters are not put through OCR there. The
registers themselves — shareholding, Reg 29, deals — cover all five years for
every company, and a company is followed under the symbols it carried.

**When the exchange's site will not answer** (it refuses automated requests
at times), the older years can still be built from two other public sources —
never by getting around the refusal:

```bash
python3 ManagementChange/fetch_history.py --years 8 --stage archive   # index + summaries from the daily archive bundles on disk
MGMT_NO_OCR=1 python3 ManagementChange/fetch_history.py --years 8 --stage sebi   # takeover filings from SEBI's public list
```

- `archive`: each trading day's price bundle (from the exchange's archive
  host) carries `An<ddmmyy>.txt` — every announcement of the day as the
  exchange's own summary, without the attachment. They become the index of
  the days the feed has not given; a summary in an ownership or takeover
  category, or one that speaks of promoters, control, an open offer or
  reclassification, is kept as that filing's text (marked as a summary, and
  read by the detector as a statement about its own company).
- `sebi`: the regulator's list of takeover filings; for every index company
  on it (matched by today's name and the names it carried in the archive)
  the offer's documents — public announcement, detailed statement, letter of
  offer, post-offer advertisement — are read in full.

Years built this way have no shareholding register, Reg 29 feed or deals
feed. Two things make up for it:

- **A large preferential allotment is itself a signal** (`mgmt.preferential_allotment`,
  `analyze.big_allotment`). New shares of a tenth or more of the company can
  hand control to whoever takes them with no open offer and no word of
  "promoter" in the announcement — CG Power's 817.8 million shares to Tube
  Investments (Murugappa group) in November 2020, about 52% of the company.
  The allotment is sized against today's shares in issue taken back through
  the splits and bonuses since, and the company is put to the reading.
- **The reading sees the company's whole year** (`mgmt.archive_context`):
  every archived announcement that could bear on who owns or runs it — the
  allotment, the acquirer's disclosure, the investment agreement, new
  directors — not only the one line that tripped the detector, so it can
  join them into one event. A company is then put to the reading on one archived announcement that
speaks of an open offer, a reclassification or a promoter's sale. A promoter
exit known only from such a summary, with no holding on file, is listed in
its own table and not counted (`unsized_exit`).

Outputs, in `…/ManagementChangeAnalysis/PromoterChange5Y/`:
`PROMOTER_CHANGE_5Y_REPORT.md`, `PROMOTER_CHANGE_5Y_EVAL.md`,
`_promoter_changes.csv`, `_ownership_timelines.csv`,
`promoter_change_history.json`, and one folder per year
(`year_to_<date>/`) with that year's ordinary outputs and evaluation.

## Outputs — `Analysis/NiftyTotalMarketAnalysis/ManagementChangeAnalysis/`

| File | What |
|---|---|
| `MANAGEMENT_CHANGE_REPORT.md` | Ownership changes, the incoming owners, MD / CEO changes, the new MDs and CEOs |
| `MANAGEMENT_CHANGE_EVAL.md` | The evaluation of that run |
| `companies/<SYMBOL>.md` | One listed company in full: financials, both track records, the owner's reading, the call passages |
| `_seat_changes.csv`, `_ownership_changes.csv` | One row per change read — including CFO changes, promoter stake changes and family transfers the report does not list |
| `_candidates.csv` | Every company put to the judge, and what became of it |
| `_ownership_timelines.csv` | Every dated step of every reported ownership change, with the share price, the move on the day and the move since the previous step |
| `management_change_latest.json`, `_eval.json` | The run and its evaluation |

## Tests and evaluation

`scripts/test_skill.py` — offline: the seat detector (appointment, cessation,
re-appointment, table labels, divisions, deputies, addressees), ownership
language with the company as target, the register / Reg 29 / deals
summaries, the call roster, financials for companies and lenders, tenure
records, name matching, the judge cache and retry, the name-and-quote check,
the window, the document budget, the listed-and-trading rule (price files, a
renamed symbol, a delisting stated in the documents), the final holdings and
the routes of acquisition, the share price beside each timeline step (a shut
market, a changed symbol, a split, a demerger, no price file), an end-to-end
run with
a fake judge.

`scripts/evaluate.py` — twelve checks of a real run against things its own
detector did not decide:

| | Check | Fails hard when |
|---|---|---|
| E1 | Coverage: every management / takeover filing read, or why not | a filing was never attempted |
| E2 | Ownership vs NSE's shareholding register: every five-point move or threshold crossing carries a verdict | one has no verdict |
| E3 | Every open-offer filing is read as a change of control | — (listed for review) |
| E4 | Call rosters: a seat whose listed holder changed is a reported change | — (listed for review) |
| E5 | A headline that names a CEO / MD / CFO coming or going has a reported change or a recorded reason | — (listed for review) |
| E6 | Management filings whose PDF gave no text | — (listed) |
| E7 | A hand-labelled set of filings (`evals/labelled_filings.csv`): recall and precision of the mechanical flag, recall of the final list | — |
| E8 | Names and quotes of every reported change found in the documents | under 90%, or a judge failure |
| E9 | Ownership timelines: each read step by step, and its last stated promoter holding agrees with NSE's register | — (listed) |
| E10 | Listed and trading: every reported company traded in the last sessions; the companies left out; every filing of a company with an ownership change that speaks of delisting, with how it was read | a reported company is not trading |
| E11 | Final holdings and the route: every side's final holding and the route stated; the arriving and staying promoters together against NSE's register; a route of "open offer" against the open-offer filings | — (listed for review) |
| E12 | Share prices beside the timelines: how many steps carry a price, and the closes against a second source (Yahoo daily bars) | — (listed for review) |

An exception a person has read is recorded in
`evals/reviewed_exceptions.csv` (`check,symbol,note`) and shown with its note.

## How the report is written

Nothing in a table is cut off. Table cells hold short values only — a name,
a number, a percentage, a price, a date — which the questions ask for in
that form and `_shares`, `_hold`, `_amount`, `_moved` reduce to it; anything
longer is a full sentence under the table. Where a line must be shortened
`_fit` ends it at a sentence, never mid-word. The MD / CEO list gives the
seat by its plain name (CEO, Managing Director, MD & CEO, Chairman & MD);
the exact designation is in section 4.

## Limits, stated

- The multi-year report covers today's index members only, and its older
  years rest on a narrower set of filings (above): a small promoter's
  reclassification that moved the register by under a point and was filed
  under a silent headline can be missed there.
- Disclosure is the source: a change a company has not yet told the exchange
  about, or said only in a newspaper, is not here.
- A tenure's start comes from the filing or the annual reports on file (about
  five years back); statements on file start in FY2015.
- An incoming person's record outside the universe is the filing's profile
  only — nothing is added from memory.
- Scanned takeover disclosures are not put through OCR: the same disclosures
  arrive structured in the Reg 29 feed.
- Prices are unadjusted closes.
