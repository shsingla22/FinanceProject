# 10. Peptides in depth

Peptides are the part of the CDMO business where capacity has been scarcest, capital spending fastest, and the argument about the future sharpest. This chapter goes through them from the beginning: what a peptide is, why the weight-loss drugs changed everything, exactly how a peptide is made, where the bottlenecks are, who has capacity, what happens when patents end, and which listed Indian companies do which part.

## 10.1 What a peptide is

Your body builds its working parts from twenty kinds of small molecule called **amino acids**. Joined in a chain, they form:

| Chain length | Called | Example |
|---|---|---|
| 2 to about 50 amino acids | **Peptide** | Semaglutide (31), tirzepatide (39), insulin's relatives |
| More than about 50, folded into a shape | **Protein** | Antibodies (over 1,300) |

**The picture to hold:** a necklace threaded from twenty kinds of bead. The medicine is defined by which bead sits at which position. Change one bead and it is a different molecule.

Peptides sit between the two older families of medicine. They are precise like biologics — they fit their target the way a key fits a lock — but small enough to be built by chemistry, like ordinary drugs. About 100 peptide medicines are on the market worldwide. One regulatory line matters a great deal: in the United States, a peptide of **40 amino acids or fewer is treated as an ordinary drug**, so copies can be approved as generics rather than through the harder biosimilar route. Semaglutide (31) and tirzepatide (39) both fall under that line.

**Main uses:** diabetes and obesity (by far the largest), some cancers (leuprolide, octreotide), osteoporosis (teriparatide).

## 10.2 The two problems every peptide drug must solve

**Problem 1: the gut digests them.** A peptide is, chemically, a scrap of protein — food. Swallowed, it is broken down. So almost all peptides are injected.

**Problem 2: the body clears them in minutes.** The natural hormone GLP-1 lasts about **two minutes** in the blood before an enzyme chops it and the kidneys remove it.

The engineering answers are what make these molecules hard to manufacture:

| Trick | What is done | Result |
|---|---|---|
| **A fatty tail** (lipidation) | A fatty-acid chain is attached to one bead. It makes the peptide cling to albumin, the commonest blood protein, which hides it from the enzyme and the kidneys | Liraglutide (16-carbon tail): about 13 hours, a daily injection. Semaglutide (18-carbon tail, stronger grip): about a week |
| **An unnatural bead** | One natural amino acid is swapped for a man-made one, called Aib, exactly where the enzyme cuts | The enzyme can no longer cut there. Semaglutide has one Aib; tirzepatide has two |
| **A pill version** | Semaglutide is combined with an absorption helper (SNAC) that lets a little pass through the stomach wall | Works, but absorption is low — the pill uses about 70 times more semaglutide per patient than the weekly injection |

Remember the unnatural bead and the fatty tail. Microbes cannot make either, which is why these drugs need chemistry, and why the building blocks for them are a business.

## 10.3 Why GLP-1 changed the industry

**What the hormone does.** GLP-1 is released by the gut after a meal. It tells the pancreas to release insulin (only when blood sugar is high), slows the emptying of the stomach, and tells the brain you are full. A drug that imitates it lowers blood sugar and appetite.

**The family of hormones** the newer drugs imitate: GLP-1, GIP, glucagon and amylin. Each new generation combines more of them.

| Drug (brands) | Company | What it imitates | Length | Dosing | Average weight loss in trials* |
|---|---|---|---|---|---|
| Liraglutide (Victoza, Saxenda) | Novo Nordisk | GLP-1 | 31 | Daily | Lower |
| Semaglutide (Ozempic, Wegovy) | Novo Nordisk | GLP-1 | 31 | Weekly | About 15% |
| Tirzepatide (Mounjaro, Zepbound) | Eli Lilly | GLP-1 + GIP | 39 | Weekly | About 20–21% |
| Retatrutide | Eli Lilly | GLP-1 + GIP + glucagon | — | Weekly | 28.3% at 80 weeks (Phase 3, May 2026) |
| CagriSema | Novo Nordisk | GLP-1 + amylin (two peptides in one pen) | — | Weekly | 23.0% (head-to-head trial) |

\*Different trials and durations; not directly comparable.

**The money.** Lilly's two tirzepatide brands sold about US$36.5 billion in 2025. Novo's Ozempic and Wegovy together sold roughly US$31 billion *(single-source split)*. Forecasts for the whole class range from about US$95 billion (Goldman Sachs) to over US$100 billion by 2030 (J.P. Morgan). No class of medicine has ever needed so many kilograms of peptide, so quickly.

## 10.4 How a peptide is made — step by step

### Step 1 — The beads: protected amino acids

Each amino acid has two reactive ends and often a reactive side. Left alone, they would join in every wrong order. So each is supplied with temporary **caps** ("protecting groups") on everything except the one end that should react. The standard cap for the end is called **Fmoc**; you will see "Fmoc amino acids" in company presentations. These, the resin, the joining chemicals ("coupling reagents") and the fatty-tail piece are the **building blocks**. China is said to supply the majority of them; over 90% of India's peptide API volume is imported *(secondary)*.

### Step 2 — Solid-phase synthesis (SPPS): threading the necklace

Invented by Bruce Merrifield, who won the 1984 Nobel Prize for it.

1. The **first bead is anchored** to tiny plastic granules — the **resin** — sitting in a vessel. The chain will grow while tied to the granule.
2. **Uncap** the free end of the chain.
3. **Add the next bead**, in excess, with a coupling reagent. It joins.
4. **Wash.** Because the chain is tied to a solid granule, everything unwanted is simply rinsed away through a filter. This is the whole genius of the method.
5. Repeat steps 2–4 for every bead: 31 cycles for semaglutide's chain, 39 for tirzepatide.
6. **Attach the fatty tail** at the chosen position.
7. **Cleave**: strong acid (TFA) cuts the finished chain off the resin and removes the remaining caps.

**Why length is the enemy.** No step is perfect. If each of 38 joins is 99% successful, only about 68% of the chains are fully correct at the end; at 98%, about 46%. The failures are not rubbish that is easy to remove — they are chains with *one bead missing* or *one bead flipped to its mirror image*, almost identical to the product. This is the root of everything difficult about peptides.

**Why it is so wasteful.** Every wash uses solvent. Making one kilogram of peptide can consume one to three **tonnes** of material, almost all of it solvent (one 2026 study: 3,206 kg per kg, cut to 1,137 with solvent recovery). The main solvents, DMF and NMP, are restricted in Europe as harmful to reproduction, which is pushing European makers to change their processes.

**How capacity is measured.** In litres of SPPS vessel. A 3,000-litre unit is large. The world's biggest operator has more than 100,000 litres in total.

### Step 3 — The alternatives to pure SPPS

| Method | What it is | Used for |
|---|---|---|
| **Liquid-phase synthesis (LPPS)** | Classical chemistry in solution, no resin. Slower to develop, but scales like ordinary chemistry and uses less excess material | Short peptides and fragments |
| **Hybrid / fragment approach** | Make three or four short pieces separately (by either method), purify each, then join them | Long peptides: each piece is easier to get pure |
| **Recombinant + chemistry** | A microbe (yeast) makes the natural part of the chain by fermentation; chemistry then adds the unnatural bead and the fatty tail | Reported to be how Novo Nordisk makes semaglutide *(not fully disclosed)* |
| **Fully synthetic** | All chemistry | How tirzepatide is made — its two unnatural beads make the microbe route impractical |
| **Tag-assisted liquid phase** | A soluble "tag" replaces the resin: the chain stays dissolved for the reaction, then is made to drop out for washing | Newer; promises less solvent. Bachem and Ajinomoto each have a version |

This is why "SPPS and LPPS" appear together in every Indian peptide presentation: a serious maker needs both.

### Step 4 — Purification: the real bottleneck

The crude product is a mixture of the right chain and its near-twins. They are separated by **preparative HPLC** (high-performance liquid chromatography):

- A steel column, sometimes a metre across, is packed with fine particles.
- The mixture is pushed through with a slowly changing blend of water and a solvent (acetonitrile).
- Each kind of chain sticks to the packing slightly differently, so they emerge at slightly different times. The right fraction is collected.

Because the impurities are so similar, the run must be slow, each column handles little at a time, and material is thrown away to reach purity. **This step, not synthesis, usually sets a plant's real output.** When a company tells you how many "DAC columns" it has (Neuland: three), this is what it is describing. A newer continuous method (MCSGP) recycles the in-between fractions to waste less.

### Step 5 — Isolation: freeze-drying

The purified peptide is in a large volume of liquid. It is **lyophilised** — frozen, then put under vacuum so the ice turns straight to vapour — leaving a stable dry powder. Slow, and the equipment is expensive. That powder is the peptide API.

### Step 6 — Testing

Every batch is tested for missing-bead chains, mirror-image errors and clumps. Impurities matter more here than in ordinary drugs because the immune system may react to them. For a generic copy, the US regulator requires that any new peptide-related impurity be no more than **0.5%** of the drug substance, and be characterised. That bar is a barrier to entry — and a risk of rejection.

### Step 7 — Drug product: cartridge and pen

The API is dissolved, sterile-filtered and filled aseptically into glass **cartridges**, which are assembled into injector **pens**. Most must be kept cold from factory to patient. For Novo Nordisk, this filling step — not the API — was the hard limit on supply in 2023–24, which is why it bought three filling plants for US$11 billion.

### The whole chain, and who earns where

```
 Building blocks → SPPS / LPPS synthesis → Purification → Freeze-drying → Fill into cartridges → Pen assembly
   (Divi's, Lupin,     (Laurus, Neuland, Anthem,    (same makers)     (same makers)     (OneSource, Gland,      (OneSource,
    Blue Jet,           Piramal, Shilpa, Aurobindo,                                       Dr. Reddy's, Eris)       Gland)
    Acutaas)            Granules, Divi's fragments)
```

## 10.5 Who has the capacity

| Company | Country | What is known |
|---|---|---|
| **WuXi TIDES** | China | Over 100,000 litres of SPPS at end-2025 (32,000 in January 2024), heading to 130,000 in 2026. Revenue +96% in 2025 — but only +6% in the first quarter of 2026 |
| **Bachem** | Switzerland | The specialist leader. New "Building K" opened April 2026; a further site of over CHF 500 million from 2030. Guiding 35–40% sales growth for 2026 |
| **CordenPharma** | Switzerland (private) | Over €1 billion programme; Colorado plant to exceed 42,000 litres by 2028; bought AmbioPharm in 2026 |
| **PolyPeptide** | Switzerland | Revenue +42% in the first half of 2026; GLP-1 work is 57% of sales. **Being bought by Samsung Biologics** for about CHF 1.46 billion — the biggest biologics CDMO buying its way into peptides |
| **Asymchem** | China | Grew from a few hundred to over 10,000 litres |
| **Novo Nordisk, Eli Lilly** | — | Building their own: Lilly has pledged at least US$27 billion for new US plants |

Two things to notice. Everybody is building at once, for 2027–2030. And the two customers that matter most are also building in-house.

## 10.6 When the patent ends: India, 2026

Semaglutide's main patent expired in India on **20 March 2026** — years before the US and Europe (about 2031–32). India became the live experiment in what happens next.

- **Day one:** more than a dozen brands launched; about 50 were expected within weeks.
- **Prices:** Novo's Ozempic had cost about ₹8,800 a month. Generics launched at ₹1,290 (Natco, vial) to ₹4,200 (Dr. Reddy's, pen). Discounts of up to 90%.
- **Novo's response:** price cuts of up to 37% before expiry and up to 48% after.
- **Market size:** India's GLP-1 market was ₹1,736 crore in the year to April 2026 (tirzepatide, still patented, was about 78% of injectables). CareEdge expects ₹4,500–5,000 crore by 2030.
- **Exports:** Canada approved Dr. Reddy's generic on 28 April 2026 — the first in a G7 country. By September, generic makers there were struggling to keep stock; Dr. Reddy's was held back by an API issue. *Supply, not demand, was the constraint.*
- **Other markets opening in 2026:** China, Brazil, and several others.

The lessons: prices collapse fast once many suppliers exist; volumes rise sharply; and the scarce things are a reliable API, a filled pen, and a regulatory approval — not a brand.

## 10.7 The listed Indian companies, by what they actually do

*From each company's own documents; the full table with quotations is in the "In focus — Peptides" section of the category report.*

**Building blocks and fragments (sell to whoever builds the peptide)**
- **Divi's Laboratories** — protected amino acids and peptide fragments for innovators only ("we do not make generic peptides right now"); installing several 3,000-litre SPPS lines; fragments in validation.
- **Lupin** (its manufacturing arm), **Blue Jet Healthcare**, **Acutaas** (coupling reagents) — earlier stage.

**Peptide API for customers (the CDMO proper)**
- **Laurus Labs** — building end to end, from resins to fill-finish; first commercial peptide plant at Vizag with over 16,000 litres of SPPS.
- **Neuland Laboratories** — 16–18 years of peptide R&D; first of four modules of a new plant running (750 litres SPPS, 6,250 litres LPPS, three purification columns, two freeze-dryers).
- **Anthem Biosciences** — about 16 kL of peptide capacity; supplies GLP-1 peptides to generic customers expected to launch in the second half of FY27.
- **Piramal Pharma** — peptide API sites at Turbhe and Thane.
- **Shilpa Medicare** — US$50 million expansion at Raichur, up to a tonne a year.
- **Granules** — bought a Swiss peptide CDMO; peptide revenue ₹159 crore in FY26, more than doubling.
- **Sai Life Sciences**, **Syngene**, **Aarti Pharmalabs**, **Cohance** — building development capability.

**Filling, cartridges and pens**
- **OneSource Specialty Pharma** — the one company in the category whose centre is peptides: fills and assembles semaglutide, liraglutide and tirzepatide pens for more than twenty customers. FY26 was hurt by delayed Canadian approvals; the second quarter of FY27 rebounded (revenue +37%, margin about 32%).
- **Gland Pharma** — pen and cartridge capacity of 140 million units a year; eight GLP-1 contracts.

**For their own brands, not as a service** — **Dr. Reddy's**, **Biocon**, **Cipla**, **Aurobindo**, **Zydus**, **Sun** and others make or source GLP-1 generics to sell themselves. That is a generics business, with generics economics.

## 10.8 The argument about the future

**The case for:** each new generation (retatrutide, CagriSema, amycretin) is a longer or more complex peptide in higher volume; the pill form of semaglutide needs about 70 times more API per patient; patents are falling country by country; and Western buyers want non-Chinese suppliers.

**The case against:**

1. **The pill that is not a peptide.** Lilly's orforglipron (brand Foundayo), approved in the US in April 2026, does the same job as a GLP-1 peptide but is an ordinary small molecule — made by ordinary chemistry, pressed into ordinary tablets, no cold chain, no pen. It produces less weight loss than the best injections, but it is the single largest threat to peptide volumes. (It is also an opportunity for the chemistry plants in Layer 3.)
2. **Everyone is building at once.** WuXi, Bachem, CordenPharma, PolyPeptide, Asymchem, Lilly, Novo — and a dozen Indian companies. The first warning signs are there: WuXi's peptide growth slowed from 96% to 6%; Novo's injectable sales are shrinking; Lilly's realised prices fell 15%.
3. **Price collapse travels down the chain.** A 90% price cut at the pharmacy reaches the API supplier.
4. **The two biggest buyers are bringing production in-house.**
5. **Quality risk.** The 0.5% impurity rule and the supply stumble in Canada show how easily a launch slips.

**What to ask of a peptide story:** Which step does the company do? For innovators (sticky, dated contracts) or for generics (price-driven)? Is the capacity commissioned and validated, or announced? Does it have purification and freeze-drying to match its synthesis litres? And is any of it under a take-or-pay contract?

Sources for this chapter: reviews of approved peptides (Pharmaceuticals, 2025); Knudsen & Lau, Frontiers in Endocrinology (2019); Chemistry World (2023); FDA guidance on synthetic peptide generics (2021); Sigma-Aldrich and Merck Millipore technical notes on Fmoc synthesis; J. Org. Chem. (2024) and RSC Green Chemistry (2022, 2026) on solvent use; Bachem, PolyPeptide, CordenPharma, WuXi AppTec, Samsung Biologics, Lilly and Novo Nordisk releases; IQVIA, ThePrint, Business Today, CareEdge and Health Canada on the 2026 patent expiry; the listed companies' own calls and presentations. Links are in `09_sources.md`.
