# How the NewSkill works

The document *New* is short, and what it asks for cannot be found by matching words: whether a company has something
genuinely new, and how much that can matter to its business. So a reading model reads each company's own documents
and sets out what is new; code then holds every statement to the documents, sizes it against the company's figures,
and builds a rating. This page goes through each step.

- [The document](#the-document)
- [Why a reading model](#why-a-reading-model)
- [The data](#the-data)
- [What the model is given: the pack](#what-the-model-is-given-the-pack)
- [What the model is asked](#what-the-model-is-asked)
- [Holding the model to the documents](#holding-the-model-to-the-documents)
- [Sizing: orders against sales and the order book](#sizing-orders-against-sales-and-the-order-book)
- [Themes across companies](#themes-across-companies)
- [New management](#new-management)
- [A newer company; a new high off a proper base](#a-newer-company-a-new-high-off-a-proper-base)
- [The rating](#the-rating)
- [What the skill cannot do](#what-the-skill-cannot-do)
- [How it is tested](#how-it-is-tested)
- [Worked example](#worked-example)

## The document

> **New = Newer companies, new products, new management. New Highs Off properly formed chart bases.**
>
> - It takes something new to produce a startling advance in the price of a stock.
>   - Can be a new product that sells rapidly
>   - Can be a new management that brings new vigor, ideas.
>   - New industry conditions such as supply shortages, price increases, introduction of a revolutionary technology.
>   - More than 95% of successful growth stocks in America fell into the above 3 categories
> - Some examples of new products that helped skyrocket the stock: Northern Pacific (the first transcontinental
>   railroad), RCA (commercial radio), Rexall's Tupperware division, Thiokol (rocket fuel), Syntex (the oral
>   contraceptive pill), McDonald's (low-priced fast-food franchise).
> - If a mammoth older company creates a new product it might not help the stock as the new product's contribution to
>   the overall sales might be less.

It gives no figures. Every number the skill uses is its own, kept in `scripts/config.py` with a note on each.

## Why a reading model

The first version of this skill counted sentences that matched patterns ("new product", "launched …", "price
increase"). It was right about three sentences in four, and it missed the point. Sona BLW's calls spoke of robotics 37
times in one quarter; the patterns kept five of those sentences and never said that Sona is entering robotics. Parag
Milk Foods' calls named Avvatar and Pride of Cows 18 times a call; the patterns counted them and never said that a
new business had reached 12% of sales. Forty-five companies' calls dwell on peptides. Order wins, joint ventures and
partnerships were not read at all.

Counting words cannot tell a new business from a mention, or size it. Reading can. So the skill now has a model read
the documents the way an analyst would — all of them, end to end — and everything the model says is then checked.

## The data

| What | Where from | Covers |
|---|---|---|
| Every filing with the exchange, with NSE's subject for it | `ExchangeFilings/fetch_filings.py`: NSE's corporate-announcements feed for the whole exchange, kept for the universe's companies | two years |
| Call transcripts | every filing whose headline says it is a transcript; the PDF from NSE's archive, reduced to text | all filed |
| Investor presentations | filings under *Investor Presentation* | the latest 4 of a company |
| Annual reports | NSE's annual-reports list | the latest 2 |
| The opening of letters on new business | filings under orders, agreements, MoUs, joint ventures, acquisitions, new subsidiaries, product launches, new lines of business, commercial production, capacity, licences, press releases, monthly business updates, updates and general updates | the last 400 days |
| Sales, margin, industry | the EarningsGrowth skill's scan and the quarterly results on file | the last eight quarters |
| Management changes | the ManagementChange skill's last run | its own window (a year) and universe (the Nifty Total Market) |
| Bases, pivots, highs, market-value rank | the ChartPattern skill's scan | to the last day of prices |
| Listing dates and first days of trading | the price store | every company |

PDFs are reduced to text with `pdftotext` and not kept. A scanned PDF has no text and is not read.

## What the model is given: the pack

`pack.py` builds one text per company. **Nothing in it is chosen by a search for words.**

- **T1, T2 …** — every earnings-call transcript of the last 400 days, the newest first, whole (up to 5; each up to
  140,000 characters).
- **P1, P2** — the two latest investor presentations.
- **R1** — only for a company with no call and no presentation on file: the opening 220,000 characters of its latest
  annual report (the business review and management's discussion come before the financial statements).
- **F001 …** — every filing of the year that is not housekeeping (trading windows, share certificates, newspaper
  notices, dividends, meeting notices and the like are left out), oldest first: the date, NSE's subject, the headline.
  For filings on new business the opening of the letter itself follows — from its subject line, without the address
  block and the signature, up to 1,400 characters — the most telling subjects first (orders, new lines of business,
  launches, agreements, joint ventures, acquisitions … then press releases and updates) until 90,000 characters of
  letters are in.
- **Figures** from the company's reported results: sales of the last four quarters and of the four before, the
  latest quarter and its growth, the operating margin. They let the model, and the code, set a size against sales.

Only length is cut, the newest kept first, and the pack says what it left out. A pack is typically 60,000–120,000
tokens. With each reading the list of documents it was given is stored, so that the same pack can be rebuilt later to
check the quotes.

## What the model is asked

One question per company (`reader.py`; the full text is `QUESTION` there). In short:

- Read **all** the documents and say what the company does today.
- Find **every** genuinely new thing: a business line, segment or end-market it is entering or building; a product,
  brand or platform launched in about the last two years — or older but only now becoming a meaningful, fast-growing
  part of the business; a new geography or kind of customer; an order that is large for the company or opens a
  segment; a joint venture, partnership, tie-up, licence or acquisition that opens something it did not have; new
  capacity that lets it make something it could not; a new condition in its industry.
- **Not** new: a routine refresh of a product; ordinary orders; more stores or branches of the same kind; plans with
  no step taken; changes of directors (another skill covers management).
- For each new thing: what it is; **how new** (new to the company · adjacent · more of the same); **how far along**
  (announced · developing · first orders · launched · scaling · significant); the **figures the documents give** —
  revenue, share of sales, growth, order book, order value, capital spending, management's target, the market —
  with *null* where they give none and never an estimate; **how large it can become** as a share of the company's
  total sales in about three years (under 2% · 2–5% · 5–10% · 10–25% · over 25% · unclear), with the arithmetic or
  statement that rests on; what it does to **earnings**; what is **unproven**; and one to three sentences **quoted
  word for word**, each with the id of its document.
- Separately: the year's large **orders** with value and customer; the **order book**; **partnerships** and what each
  opens; **industry conditions** with their effect on this company and their strength; and a summary.
- Rules: only these documents, no outside knowledge; a quote must be findable exactly as given or the item is left
  out; "most companies have little that is truly new" — an empty answer is allowed and expected.

The model is run through the `claude` command with **no tools** and its own short system prompt: it can read what it
is handed and answer, nothing else. The documents are told to it as data, not instructions. It is asked once more if
its answer is not the JSON asked for. A refusal for a usage limit stops the run.

**Two models in one run.** In the run of 16–17 December 2026 claude-fable-5-2 read 289 companies before the plan's
Fable limit stopped it; claude-opus-5-5 read the other 961 with the same pack and the same question. Each reading is
stored with the model that made it, and a reading is kept when the model is changed (its cache stamp is checked
against the model that made it), so only the unread companies were asked again. The quote checks hold both models
to the documents in the same way; the graded judgements of two models can differ at the margin, and each page names
the model that read it.

## Holding the model to the documents

`check.py` goes over every reading before anything is printed or scored.

- **Every quote is looked for in the document named.** Letters and digits are compared; spacing, case and punctuation
  are not (a PDF's line breaks and quote marks do not survive copying). A quote found so is *exact*. A quote of which
  nearly every run of five words is in the document, in one stretch of it, is *close* (a dropped word). A quote
  found word for word in another of the company's documents is marked *elsewhere*. Otherwise it is *missing*.
- **An item with no quote found is dropped** — from the page, the tables and the score — and the page says how many
  were. A quote of fewer than four words proves nothing and does not count.
- **A graded value outside its list** is set to the cautious end (unclear, announced, more of the same) and counted.
- **Figures.** An order book or an order value must be a figure its quote or its document states, in some unit — "251
  billion" is ₹25,100 crore, "₹13 billion" ₹1,300 crore, "900 cr" ₹900 crore. An order value that cannot be matched
  is left out of the sums and the page says so.
- The evaluation (`evaluate.py`, N3) does the quote check again, from the stored reading and the store, for every
  quote in the results.

What this does and does not prove: that the company said these words in these documents, and that the figures are
ones it gave. It does not prove that the model's *judgement* — how large a thing can become — is right. That is why
the reasoning for each judgement is printed beside it.

## Sizing: orders against sales and the order book

The arithmetic is the code's, not the model's (`rules.orders`): each order's value over the sales of the last four
quarters, and over the stated order book; the order book over sales; the sum of the year's valued orders over sales.
An order of 5% or more of a year's sales is marked large. Orders are shown, not scored — an order that opens a new
segment is among the new things and scores there.

## Themes across companies

Once every company is read, the list of every new thing — company, industry, what it is, stage — is put to the model
once more (`themes.py`): group these into themes, the same new market or technology that three or more companies are
entering. It is given only the list and may add nothing. Each id it returns is checked against the list; a thing
belongs to one theme at most; a theme with fewer than three companies is not kept. This is how the report can say
which companies are in the peptide and GLP-1 chain, in data centres, in defence electronics.

When a company is added to the universe later (Bajaj Healthcare, on 20 Dec 2026) and nothing else has changed, the
themes are not drawn again: the model is shown the themes already drawn and only the added company's new things, and
says which of them fit which theme. The addition shows as an addition; the themes of every other company stay as they
were. They are drawn afresh only when some company's new things themselves change (a new reading).

## New management

> "Can be a new management that brings new vigor, ideas."

The repository already has a skill for this, and this one uses its findings rather than its own: the
**ManagementChange skill** reads every management and takeover filing in full, has a model decide each candidate over
the complete documents, and checks every name and quote. From its last run:

| Found | Score |
|---|---:|
| A new controlling owner (its "change of control") | 100 |
| A new chief executive from outside — another company, the group, a government posting | 100 |
| A new chief executive from inside the company or the promoter family | 80 |
| A new co-promoter beside one who stays | 70 |
| A hand-over inside the promoter family | 60 |
| A promoter leaving with nobody arriving | 50 |
| A new chief financial officer | 25 |

A stake change with no change of control, and the same owner moving its holding between its own vehicles, are shown
and not counted. That skill follows the Nifty Total Market (about 750 companies) over one year. For the other
companies this skill reads the filings' own words by patterns (`seats.py`): an appointment to the chief's seat after
someone else left it 100, an open offer 70, an appointment with nobody seen leaving 50, a new chairman 40, a new CFO
25 — and the page says this reading is less sure.

"New vigor, ideas" is not measured; only that the management is new, and from where.

## A newer company; a new high off a proper base

**Newer**: years since the shares first traded — 2 or less → 100, 8 → 60, 15 or more → 0. NSE's listing date is used
unless prices are on file from before it (a company long on BSE that came to NSE later): then the first day of
prices; and where prices start at the very beginning of the history on file (January 2020), the shares are an older
listing of a date not on file, and score 0 (Nestlé India is "listed" on NSE from August 2023).

**New high off a proper base**: the ChartPattern skill's bases and rules. A breakout of the last 40 sessions from a
base that passes every core rule, holding, within 5% of the 52-week high → 100 (70 when further from the high); such
a base still forming within 10% of its pivot → 70; a recent breakout from a flawed base → 60 × (share of rules
passed)²; an older breakout still above its pivot at a new high → 45 × the same; a flawed base forming → 35 × the
same; a new high with no base → 25.

## The rating

The rating comes second, and is arithmetic on the findings.

**1a. New business and products.** Each new thing scores

> the share of sales it can reach (over 25% → 100, 10–25% → 80, 5–10% → 55, 2–5% → 35, under 2% → 15, unclear → 25)
> × how far along it is (significant or scaling 1.00, launched 0.85, first orders 0.80, developing 0.65, announced 0.50)
> × how new it is to the company (new 1.00, adjacent 0.90, more of the same 0.50).

The company's best thing counts in full, its second at 0.30, its third at 0.15, capped at 100. Size is judged against
the company's **own** sales — the document's caution about the mammoth older company: a launch that cannot move a
large company's sales scores little, however new. "Sells rapidly" is the stage: a thing growing fast and visible in
the numbers counts in full; a plan counts half.

**1c. New industry conditions.** The strongest condition working for the company — strong 100, moderate 60, weak 30 —
counted at 60% when a condition at least as strong works against it; then 60% that and 40% the breadth: the share of
the industry's other read companies with a tailwind that is at least moderate (0% → 0, 25% → 50, 50% → 100; read from
at least three others).

**1. Something new** = the best of 1a, 1b, 1c × 60% + the second × 25% + the third × 15%. "More than 95% of
successful growth stocks … fell into the above 3 categories": one is enough.

**Rating** = 55% something new + 30% a new high off a proper base + 15% a newer company. Grades: A+ 85, A 75, B+ 65,
B 55, C 40, D 25, E below.

## Three top-50 lists

`TOP_50.md` ranks by the whole rating. Two more rank by one part each, whatever the rest of the rating:
`TOP_50_NEW_BUSINESS.md` by new business and products (1a) and `TOP_50_NEW_MANAGEMENT.md` by a new management (1b).
Both parts top out at 100, and more than fifty companies reach it in each (259 and 124 on 15 Dec 2026), so the order
among equals is stated in each list: for new business, the score before the cap (a second and third large new thing),
then the share of today's sales a new thing already has (proven rather than promised), then the rating; for new
management, a change the ManagementChange skill confirmed before one read from filings by patterns, then a new
controlling owner before a new chief, then what is new in the business, then the rating. Each list comes with a file
of its companies' full pages in its order. The evaluation (N12) reads the lists back and checks that each holds the 50
highest of its part, with the record's own score, in falling order, and that its pages file follows the same order.

## What the skill cannot do

- **Be surer than the documents.** It reads what the company said. Management's targets are management's, and a
  company that says little is read as having little.
- **Guarantee the model's judgement.** The quotes are checked; the judgement of size and stage is reasoned and
  printed, not proven. Two readings of the same pack can differ in a band or a stage.
- **Read what was not filed with NSE as text**: a call not filed, a scanned PDF, news that never reached the exchange.
- **See beyond the pack's length.** A very active company's oldest filings of the year, and letters beyond the first
  90,000 characters, are listed by headline only; the page says what was left out.
- **Follow management changes outside the Nifty Total Market as well as inside it** (see above).
- **Judge vigor, ideas, or whether a technology is revolutionary.**

## How it is tested

- **`test_skill.py`**: the quote finder (exact, close, elsewhere, missing; a quote pieced together from far apart is
  not close); figures in every unit; the verifier dropping what no quote supports; the pack (which calls, which
  filings, housekeeping left out, the most telling letters first, rebuilt identically from its index); the reader
  (the answer kept, not asked twice, asked once more on a malformed answer, stopped by a usage limit, an error is not
  an answer); every table of the rating at its values; orders against sales and the order book; the ManagementChange
  mapping, case by case; conditions; themes held to the list; the page's order — findings first, rating last; the
  evaluation's own arithmetic; and the fall-back reading of top seats.
- **`evals/mutate.py`**: each setting and each rule's logic is changed in turn in a copy of the scripts; the tests
  must fail.
- **`evaluate.py`, on every scan**: N1 every company is in the results · N2 each rating is the stated arithmetic ·
  N3 **every quote in the results is in the documents the reading was given, and nothing is in the results that the
  reading did not say** · N4 graded values · N5 management is the ManagementChange skill's files read again · N6
  listing dates · N7 chart facts · N8 the scans are of one day · N9 who was read · N10 the reading against its own
  figures · N11 the cases the skill was rebuilt for: robotics at Sona BLW, the new brands at Parag Milk Foods, and how
  many of the companies whose calls dwell on peptides have a peptide thing among their new things.

## Worked example

**Sona BLW Precision Forgings (SONACOMS), judged on 15 December 2026.** Given to the model: 4 call transcripts, 2
presentations and 36 filings of the year, 26 with the letter opened — about 116,000 tokens. Sales of the last four
quarters: ₹5,295 crore.

*What the model set out* — seven new things, each with quotes; 37 of its 38 quotes were found word for word:

| What | How new | Stage | Size today | Can become |
|---|---|---|---|---|
| EV suspension motors (sold into China) | new to the company | growing fast | 7% of sales | 10–25% of sales |
| Railway business (acquired in FY26) and its new products | new to the company | already significant | order book ₹1,300 cr | 10–25% |
| EV traction motors for electric two- and three-wheelers | next to what it does | already significant | 14% of sales | 10–25% |
| **Robotics and Physical AI vertical** | new to the company | first orders | order book ₹900 cr | 2–5% |
| Radar sensors | next to what it does | first orders | orders ₹100 cr | cannot be sized |
| DENSO joint ventures for electric and hybrid powertrains | new to the company | announced | — | cannot be sized |
| New driveline products for ICE cars | next to what it does | first orders | orders ₹540 cr | under 2% |

On robotics the model's reasoning reads: "The ₹900 crore order book is about 4% of the ₹25,100 crore net order book
and compares with ₹5,295 crore of trailing sales. Management says the three orders start production between Q1 FY27
and about 15 months later, but gives no revenue figure or target." — new to the company, real orders, small against
its sales today. The keyword version had kept five sentences containing "robot" and said nothing.

*Orders.* The order book is ₹25,100 crore (the filing of 26 October 2026: "…propel net order book to 2nd highest ever
at Rs 251bn"; 251 billion = ₹25,100 crore, matched): 4.7 times a year's sales. The three robotics orders of July
2026, ₹600 crore, are 11.3% of a year's sales — marked large — and 2.4% of the order book, in a segment new to the
company. Orders whose value the model read from a slide's table, where no figure in words could be matched, are shown
with an asterisk and left out of the sums.

*Partnerships.* A joint venture with DENSO (high-voltage EV and hybrid powertrains), the railway acquisition, and an
MoU with Neura Robotics.

*Management.* The ManagementChange skill finds no change of owner, chief executive or CFO in its window: 0.

*The rating, last.*
- 1a. New business: the three best things score 80 (10–25% × growing fast × new), 80 and 72 (10–25% × significant ×
  adjacent 0.9): 1 × 80 + 0.30 × 80 + 0.15 × 72 = 114.8, capped at **100**.
- 1b. Management **0**. 1c. Industry conditions **100** (a strong tailwind: EV demand accelerating in India and
  Europe; its industry's breadth is high).
- Something new = 0.60 × 100 + 0.25 × 100 + 0.15 × 0 = **85**.
- Newer company: first traded 5.5 years ago → **77**. New high off a proper base: a recent breakout from a base that
  passes every core rule, at a new high → **100**.
- Rating = 0.55 × 85 + 0.30 × 100 + 0.15 × 77 = 46.75 + 30 + 11.5 = **88 — A+**.

What the page does not settle: whether robotics turns from orders into sales, and when; the model's "2–5% of sales"
is a reading of a ₹900 crore order book spread over years, and the page says so.
