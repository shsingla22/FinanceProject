---
name: category-research
description: >
  Research one investment category end to end. Given a category name —
  "Cyber security", "Defence electronics", "Quick commerce" — it looks
  for leads among EVERY listed company (NSE main board, NSE Emerge, BSE),
  fetches into the stores any lead that has nothing on file, sweeps
  every stored document of every company (conference calls, investor
  presentations, annual reports, exchange filings, the business
  descriptions), identifies every company that SELLS in that
  category and how central it is to them (pure play, a named business
  line, part of a broader offering), then runs every other skill in the
  skills folder on those companies — the AnalystSkill's combined rating
  (34-check quality framework, 11 multibagger patterns, 8 risk channels,
  performance against the Nifty 50), the one-year view and the
  then-against-now comparison, the Darvas reading of the tape, management
  and ownership changes, spin-offs and restructurings — and composes one
  report: who is in the category and why, the members side by side on
  every skill, a page per company, and everything that was read and set
  aside. Use when asked to research a category, theme or sector, to find
  all the companies in one, or to compare the companies of one.
license: internal
---

# CategoryResearchSkill — one category, every company in it, every skill

## What it does

You give it a category name. It answers three questions, in order.

1. **Which companies are in it?** Not by industry tag — the exchange's
   tags are too coarse ("Information Technology") and half the universe
   has none — but from what the companies themselves say they sell.
2. **How good is each of them?** By running every sibling skill.
3. **What does the category look like as a whole?** Side by side.

## Where it looks — every listed company, not only the stores

The stores were built for the NiftyTotalMarket constituents and the
1,250 largest companies. A category's specialists are often smaller: the
SME boards, BSE-only names. A sweep of the stores alone would never see
them — the first Cyber security run found no pure play at all, because
Quick Heal, TAC Infosec and Sattrix were not in the stores. So before
the sweep (`scripts/discover.py`):

1. **Leads** are sought among every listed company —
   `ListedUniverse/listed_universe.csv`, about 5,000 names built from
   NSE's main-board and Emerge lists and BSE's daily bhavcopy — by three
   routes: the company's own name carries the category ("TechD
   Cybersecurity"); the reading model, shown the whole list, names the
   companies it knows to sell in it; and names **put forward** for the
   category in `reference/nominated/<category>.csv` (symbol, name,
   source, note) — a chart, an article, a hunch. Add a row there to make
   sure a company is looked at.
2. **A lead with nothing on file is onboarded**:
   `ListedUniverse/onboard_companies.py` fetches its statements, price
   history, conference calls, annual reports, presentations, management
   history and exchange filings — from the exchanges and screener.in,
   with each store's OWN fetcher — and writes them where every skill
   already looks (`ProfitStatement/NiftyTotalMarket/{SYMBOL}.csv` and its
   rows in `_all_profit_loss_long.csv`, and so on). What was found is
   recorded in `ListedUniverse/onboarded_companies.csv`. A BSE-only
   company is keyed by its BSE scrip code, the key screener.in uses.
3. **A lead decides nothing.** The onboarded company is then swept, read
   and placed like any other, on its own documents and a quote found in
   them. The report lists every lead from beyond the stores, what could
   be fetched for it and where it was placed; a put-forward name that is
   on no exchange list is named as such.

`--no-onboard` finds the leads and fetches nothing; `--only SYM,…`
confines a run to those companies and skips the search.

## How the members are identified

Three readings, each kept beside the others so the list can be checked.

1. **The definition** (`scripts/category.py`). A category is a set of
   *strong* terms that name it, *supporting* terms that belong to it but
   also occur elsewhere, the rule a member must meet, and the phrases of
   a company that only BUYS or SUFFERS the category. Curated definitions
   are in `reference/categories.yaml`. A category that is not there is
   defined once by the reading model, saved under
   `reference/learned/<category>.yaml`, and read from that file from then
   on — open it, edit it, the next run uses it. With no model on hand
   the category's own name is its one defining term, and the report says
   so.
2. **The sweep** (`scripts/corpus.py`) — mechanical and complete. Every
   stored document of every company in the stores (the constituents file
   and the onboarded companies): the business description, three
   years of calls, presentations, annual reports, and every exchange
   filing with the first pages of its attachment. Per company it keeps
   the counts by store and the PASSAGES — the text around each strong
   term, with the document, the page, and a first mechanical reading of
   whose voice it is: a seller's ("our cyber security practice won…") or
   the company's own use ("the risk committee reviewed cyber risk").
3. **The reading** (`scripts/identify.py`). A company goes to the
   reading model when its name or business description carries the
   category, or it speaks of it as a seller in its calls, presentations
   or filings. Annual reports alone never shortlist a company — every
   annual report discusses the company's own risks. The model reads the
   company's passages and places it:

   | Place | Meaning |
   |---|---|
   | pure play | the category is the company's main business |
   | core segment | a named, separately run business line |
   | offering | sold as one part of a broader offering |
   | peripheral | touches the category only at the edge |
   | not a member | a buyer, a user, a victim — or no real connection |

   The first three are members and are analysed. **Every member's
   placement must carry a verbatim quote that is found in the passages
   the model was given**; a member whose quotes cannot be found is not
   listed — it is set aside, named, with the reason.

   **The second route.** Independently of the documents, the model is
   asked which listed companies it knows to sell in the category (the
   knowledge lead above). A company it names is read like any other, so a member
   whose documents use other words is not lost. Its knowledge is never
   evidence: where documents are on file, the documents decide; where a
   company has no business document on file at all, it is listed apart
   as *known, unconfirmed*.

## Highlights — a theme inside the category

A definition may name sub-themes to single out among the members
(`highlights:` in `reference/categories.yaml` — CDMO carries
`peptides`). For each one the sweep gathers its own passages; every
member that mentions it is read for how much of a focus it is — **core**,
**significant** (commercial revenue, dedicated capacity, named
customers), **emerging** (being built) or none — and whether it is made
for customers or for the company's own products, again only on a quote
found in its documents. The report gets an "In focus" section with the
focused members first, a column in the one-line table, a line on each
company's page, and `focus_<name>` columns in `_members.csv`. Adding a
highlight does not change who is in the category, so placements stay
cached; only the sweep is repeated.

## How every other skill is used

`scripts/bridge.py` DISCOVERS the skills folder — every folder with a
`SKILL.md` — and accounts for each one. A test fails if a skill folder
has no route.

| Skill | How it is used |
|---|---|
| AnalystSkill | executed, its own CLI, per company |
| BusinessAnalysis · MultibaggerPattern · QualityRisks | executed inside that run |
| StockToIndexPriceEarningsRatio | executed inside that run, through the AnalystSkill's extension contract |
| ComparisonSkill | executed, its own CLI, per company |
| RecentAnalystSkill | executed inside the ComparisonSkill run (the one-year lens) |
| DarvasSkill | its own engine functions on each member's daily bars, fetched fresh for the members (`scripts/darvas_probe.py`; a BSE-only company under its BSE ticker); plus the member's place in the skill's latest universe run — ledger, ladder watch, trade trace |
| ManagementChangeSkill · SpinOffSkill | the member's rows in the skill's latest universe run; `--fresh-scans` re-runs the skill's own CLI for the members into the category's folder |
| a future skill | joins by shipping `category_interface.py` with `run(symbols) -> {"name", "status", "companies": {symbol: {"summary", "section_md"}}}` — no change here; a broken one is reported, never fatal |

Each sibling runs in its own process. For a company the siblings have
analysed before, none of their own files is written: a test hashes their
caches, ledgers and stored runs before and after a category run. A
company NEW to the stores is analysed by the siblings for the first time
— their judges read its calls, and the answers land in their own caches,
as for any company — and its three stored reports
(`QualityAnalysis/{SYMBOL}_analysis.md`, `_comparison.md`,
`_stock_to_index.md`) are written by the siblings' own `report` commands
where none exists (`--no-reports` to skip).

The DarvasSkill screens for THIS week's volume surges; a category wants
the same reading for its members whether or not they surged. So the
report shows each member's three gates, its box, the buy-above price and
the stop — and calls it a Darvas signal only when all three gates pass.

## Run it

```bash
cd IndividualStockAnalysis/India/Skills/CategoryResearchSkill
python3 scripts/analyze.py run "Cyber security"            # sweep, identify, every skill, report
python3 scripts/analyze.py run "Cyber security" --quick    # no reading model: mechanical placement, numbers-only skills
python3 scripts/analyze.py identify "Cyber security"       # the members only
python3 scripts/analyze.py render "Cyber security"         # re-render from the saved run
python3 scripts/analyze.py list                            # the categories with a definition on file
python3 -m pytest scripts/test_skill.py -q                 # the tests, offline
```

Options: `--no-onboard` fetches nothing into the stores ·
`--max-onboard N` caps the companies fetched in one run (60) ·
`--include-peripheral` analyses the edge companies too ·
`--no-fetch` reads the tape from the stored price archive ·
`--fresh-scans` re-runs the two universe scanners for the members ·
`--only SYM,SYM` sweeps a few companies · `--resweep` ignores the saved
sweep · `--workers N` parallel questions to the model · `--out DIR`.

The reading model is `CATEGORY_JUDGE_MODEL` (else `ANALYST_MODEL`, else
`claude-opus-5`), through the `claude` CLI. The first sweep of a category
reads about a gigabyte of text (four to five minutes); it is saved and
reused company by company — a later run re-reads only a company whose
documents changed or that is new to the stores. Onboarding takes one to
two minutes a company, and the siblings' first analysis of a company
with calls on file several minutes more. Every answer of the
model is cached per company and passage set in `.judge_cache.json`, so a
re-run asks only what changed. The sibling skills answer from their own
caches — about nine seconds a company.

## Outputs — `Analysis/NiftyTotalMarketAnalysis/CategoryResearch/<category>/`

| File | What |
|---|---|
| `CATEGORY_REPORT.md` | 1 the category at a glance, every member on one line, the read across the category · 2 who is in it and why, with each company's own words · 3 the members side by side, one table per skill · 4 a page per company · 5 read and set aside · 6 how it was built |
| `companies/<SYMBOL>.md` | one member in full: every skill's record |
| `_members.csv` | one row per member: place, rating, pillars, last year, patterns, risks, tape, changes |
| `_screen.csv` | every company that mentions the category or was named by the model, listed or not, with its score and the reason |
| `ListedUniverse/onboarded_companies.csv` (shared, not per category) | every company fetched into the stores, and what each store got for it |
| `_evidence.csv` | every passage of every company that was read: document, page, role, text |
| `category_latest.json`, `category_run.json.gz` | the run, machine-readable; the second re-renders the report |

## The technology, explained — `technology/` inside each category folder

A category report says who sells in a category and how good each company
is. It does not say what the thing they sell *is*. `analyze.py explain`
builds and checks a folder that does, for a reader who is an investor and
not an engineer:

| In `CategoryResearch/<category>/technology/` | What it is | Made by |
|---|---|---|
| `00_START_HERE.md` … `09_sources.md` | Ten chapters: the basics · every layer and how it works inside · one working system followed end to end · stakeholders and how the money flows · recent developments · risks · opportunities · glossary · sources | Written, from research |
| `concepts_in_company_documents.md`, `where_each_company_sits.md`, `_concepts.csv` | Which concepts the members speak about in their own calls, presentations, filings and reports; each company against the layers | The engine (counting only) |
| `video/<title>.mp4` with `.srt`, `.narration.md`, `.cover.png`, from `storyboard.json` or a series `storyboard_1.json`, `storyboard_2.json` … | Narrated video(s) covering the basics and the depth | `make_video.py` from the storyboard(s) |

**How one is made for a new category.**

1. Run the category first (`analyze.py run`), so its members are known.
2. Write the concept map `reference/technology/<category>.yaml`: the
   layers of the technology, the concepts in each in plain words, and the
   terms company documents use for them.
3. Research before writing — standards bodies and academic work for how
   the technology works, the technology leaders' own documentation and
   results for the state of the art, industry reports for size and
   direction, regulators for the rules, and the members' documents for
   what is sold here. Keep every source and how sure it is.
4. Write the ten chapters and `video/storyboard.json` (scenes of a title,
   the narration spoken over it, and one visual: `title`, `bullets`,
   `cards`, `layers`, `flow`, `attack`, `table`).
   Write the video for a listener who is new to the subject and must not
   feel rushed: one idea per scene; one everyday comparison carried all
   the way through; for every layer its question, how it works, a real
   example and who sells it; a recap at the end of each part. Split a long
   subject into a series (`storyboard_1.json` …) of 15–20 minutes each,
   and slow the voice with the storyboard's `pace` (about 1.3), `pause`
   and `tail`.
5. `python3 scripts/analyze.py explain "<category>" --video` sweeps the
   members' documents with the map, writes the generated files, renders
   the video, and lists anything the folder still owes.

**The contract `explain` holds the folder to** (`technology.check`): every
chapter present and substantial; the layers chapter names every layer of
the map; the working-system chapter walks through at least five dated or
numbered stages; recent developments are dated; the glossary defines the
fifteen concepts the companies speak of most; the sources chapter lists at
least fifteen links; the storyboard is rendered.

**How the sweep decides a company "speaks of" a concept:** its best passage
on it is in a seller's voice, or the concept appears at least three times
in its business description, calls or presentations. A company that holds
no calls or presentations is read from its annual reports and filings
instead, and asked for more (five mentions). Short capital-letter terms
(SOC, PAM) match only as written.

**The video** is made on this machine: each step of each scene is an HTML
page photographed at 1920×1080 by Playwright's Chromium, the narration is
spoken by Piper (a local text-to-speech engine — nothing is sent anywhere;
`pip install piper-tts`, voice fetched once from the Piper voices
repository, `PIPER_VOICE` / `PIPER_PACE` to change it), and ffmpeg joins
them. `--no-voice` renders captions only.

```
python3 scripts/analyze.py explain "Cyber security"            # sweep + check
python3 scripts/analyze.py explain "Cyber security" --video    # … and render the video
python3 scripts/analyze.py explain "Cyber security" --no-sweep # check only
```

Limits: the chapters are written prose and date — the research date is on
the first line of `00_START_HERE.md`; re-research when the category is
re-run after a long gap. The concept counts are counts of words in
documents, not of revenue. The voice is synthetic.

## Explainability

- A member's place stands on a quote, and the quote is checked against
  the stored text by a program, not by the model.
- The mechanical score states its arithmetic ("3 selling passages in the
  conference calls (+6)").
- Every number in sections 3 and 4 is a sibling skill's own record,
  unaltered — the rating's derivation, each pattern's and risk's "why".
- The one AI-written passage, the read across the category, may name
  only member symbols and quote only their ratings; a program checks
  both and drops the passage — saying so in its place — otherwise.
- Section 5 lists every company read and not listed, with its reason,
  and what the second route agreed and disagreed with.

## Tests — `scripts/test_skill.py`, `scripts/test_technology.py`, `evals/`

Offline: wherever the skill would ask the model, a test answers in its
place. Covered: the definition (spellings, aliases, learned and name-only
categories); the sweep (passage cutting, page citation, seller against
own use); the shortlist rule; the grounding gate; every branch of the
placement; the knowledge route (invented symbols dropped, documents
outrank memory); the report (section order, well-formed tables, no code
jargon, unrated shown as unrated, empty category); the synthesis gate;
skill discovery, the extension contract and failure reporting. On the
repository's own data: every sibling run on real companies, a known CEO
succession carried through, sibling state untouched, a whole run end to
end, render reproducing the report byte for byte.

The wider search is tested the same way: name resolution (ambiguous
names refused), the three lead routes, what is fetched and what is left,
the incremental sweep, the report's audit of every lead. The store side
has its own suite, `ListedUniverse/test_listed_universe.py`: the three
exchange lists, a failed source keeping its stored rows, log and long
files changed only by the company's own rows, a store failing without
stopping the others, and the registry checked against the files actually
on disk.

`evals/cyber_security_labelled.csv` is a hand-labelled set: members,
companies the model must read and reject (banks protecting themselves, a
company that suffered an incident), and companies that mention the
category only in annual-report risk sections. Three tests hold the sweep
and the stored run to it: every labelled member reaches the model on the
documents alone; no labelled bystander is shortlisted; the stored run
lists every labelled member and no labelled non-member.

`scripts/test_technology.py` covers the technology explainer: the concept
map (faults named, short capital terms matched only as written), the sweep
and the "speaks of it" rule (including companies with annual reports
only), the generated files, the folder contract (a complete folder owes
nothing; each gap is named when one thing is broken), the storyboard
checks, build-up of a scene step by step, narration made speakable,
subtitle timing, sound padding, and a real render of a small storyboard.
Every committed technology folder is then held to the contract: chapters
complete, video in step with its storyboard, only member companies named
by code, sources given as links.

## Limits, stated

- **A company is found if it is in the stores or a lead points to it.**
  A small listed company whose name does not carry the category, that
  the model does not know and that nobody put forward stays unseen —
  `reference/nominated/` is how to close that for a name you know of.
  Leads over the whole exchange are names, not documents: the sweep
  itself reads only what is in the stores.
- **A company from beyond the constituents is thinner.** SME-board
  companies seldom hold conference calls, so their ratings are often
  numbers-only; a BSE-only company has no filings feed here (NSE's is
  the one this environment reaches); and the ManagementChangeSkill and
  SpinOffSkill read only the constituents' filings, so such a company
  shows as outside those two skills' universe.
- **A lead onboarded and found not to be a member stays in the stores.**
  Its data is real and harmless there; the registry says why it came.
- **The category's share of a company's business** is given only where
  the company states it; most do not.
- **Ratings describe the whole company.** For a member for whom the
  category is one line among many, the rating is mostly about the rest.
- ManagementChangeSkill and SpinOffSkill are read from their latest
  universe run by default, so they are as fresh as that run; its date is
  printed on each table.
- Research tooling — not investment advice.

## A film instead of slides

`make_video.py` makes narrated slides. `make_film.py` makes a documentary-style film: full-screen footage, large type, company tags, captions, a natural voice and music.

```bash
python3 scripts/make_film.py <category>/technology/video/film/<name>.json
```

The film file lists the shots, the lines spoken, the overlay on each shot, the clips with their licences, and the sources of its facts. It writes `<name>.mp4`, `.srt`, `.credits.md` and `.talk_track.md` (the timed script for a person to narrate). Unchanged shots are kept between runs. Run it with `--proof` first: one still per shot and per cut, plus a warning for any clip stretched into slow motion. In a long film give a shot `cuts` (a new clip from the start of a line) so no clip runs longer than its footage, open each part with a `chapter`, and let the `music` change with the parts. Use only free-licence clips: on Mixkit each clip's page states "Free" or "Restricted", and the restricted ones are not used. Footage is illustration and never shown as the company itself. Tests: `scripts/test_film.py`.
