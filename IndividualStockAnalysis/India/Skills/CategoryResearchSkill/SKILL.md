---
name: category-research
description: >
  Research one investment category end to end. Given a category name —
  "Cyber security", "Defence electronics", "Quick commerce" — it sweeps
  every stored document of every company in the universe (conference
  calls, investor presentations, annual reports, exchange filings, the
  business descriptions), identifies every company that SELLS in that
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
   stored document of every company in the universe (NiftyTotalMarket ∪
   the 1,250 largest by market cap): the business description, three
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
   asked which companies of the universe it knows to sell in the
   category. A company it names is read like any other, so a member
   whose documents use other words is not lost. Its knowledge is never
   evidence: where documents are on file, the documents decide; where a
   company has no business document on file at all, it is listed apart
   as *known, unconfirmed*.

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
| DarvasSkill | its own engine functions on each member's daily bars, fetched fresh for the members (`scripts/darvas_probe.py`); plus the member's place in the skill's latest universe run — ledger, ladder watch, trade trace |
| ManagementChangeSkill · SpinOffSkill | the member's rows in the skill's latest universe run; `--fresh-scans` re-runs the skill's own CLI for the members into the category's folder |
| a future skill | joins by shipping `category_interface.py` with `run(symbols) -> {"name", "status", "companies": {symbol: {"summary", "section_md"}}}` — no change here; a broken one is reported, never fatal |

Each sibling runs in its own process, and none of their own files is
written: a test hashes their caches, ledgers and stored runs before and
after a category run.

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

Options: `--include-peripheral` analyses the edge companies too ·
`--no-fetch` reads the tape from the stored price archive ·
`--fresh-scans` re-runs the two universe scanners for the members ·
`--only SYM,SYM` sweeps a few companies · `--resweep` ignores the saved
sweep · `--workers N` parallel questions to the model · `--out DIR`.

The reading model is `CATEGORY_JUDGE_MODEL` (else `ANALYST_MODEL`, else
`claude-opus-5`), through the `claude` CLI. The first sweep of a category
reads about a gigabyte of text (four to five minutes); it is saved and
reused until the definition or the stores change. Every answer of the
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
| `_evidence.csv` | every passage of every company that was read: document, page, role, text |
| `category_latest.json`, `category_run.json.gz` | the run, machine-readable; the second re-renders the report |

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

## Tests — `scripts/test_skill.py`, `evals/`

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

`evals/cyber_security_labelled.csv` is a hand-labelled set: members,
companies the model must read and reject (banks protecting themselves, a
company that suffered an incident), and companies that mention the
category only in annual-report risk sections. Three tests hold the sweep
and the stored run to it: every labelled member reaches the model on the
documents alone; no labelled bystander is shortlisted; the stored run
lists every labelled member and no labelled non-member.

## Limits, stated

- **The universe is the stores.** A company with no call, presentation,
  annual report or business description on file can be found only by its
  name, its filings, or the model's memory — and is then listed as
  unconfirmed. Section 5 names every such company. A company outside the
  universe altogether (below the market-cap cut) cannot be found.
- **The category's share of a company's business** is given only where
  the company states it; most do not.
- **Ratings describe the whole company.** For a member for whom the
  category is one line among many, the rating is mostly about the rest.
- ManagementChangeSkill and SpinOffSkill are read from their latest
  universe run by default, so they are as fresh as that run; its date is
  printed on each table.
- Research tooling — not investment advice.
