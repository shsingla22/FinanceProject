# 4. Stakeholders, and how the money flows

## The map

```
   STANDARDS (NIST, ISO, MITRE)        REGULATORS (CERT-In, RBI, SEBI, IRDAI, DoT, Data Protection Board)
              │ write the rulebooks                 │ make them compulsory
              ▼                                     ▼
 ┌──────────────────────────── THE BUYER ────────────────────────────┐
 │  Board → CISO → security team / SOC analysts ← IT team            │
 └───────▲──────────────▲───────────────▲────────────────▲───────────┘
         │ products     │ installs      │ runs it        │ checks it
   PRODUCT VENDOR → DISTRIBUTOR → INTEGRATOR     MANAGED SOC      AUDITOR / TESTER
   (CrowdStrike,    (Redington,   (Black Box,    (Sattrix, TechD,  (AAA Tech, TAC,
    Quick Heal)      iValue)       Orient, TCS)   Tata Comm)        Kratikal)

   INSURERS price the risk and demand controls        ATTACKERS create the demand
```

## Inside the buyer

| Who | What they do | What they care about |
|---|---|---|
| **Board / risk committee** | Decides how much risk is acceptable; answers to the regulator | Not being in the news; regulatory penalties |
| **CISO** (chief information security officer) | Sets the plan, holds the budget, reports incidents. IRDAI's 2026 guidelines say the CISO may not report to the IT head — independence is now a rule | Fewer vendors, provable compliance |
| **SOC analysts** | Watch alerts in shifts: tier 1 sorts, tier 2 investigates, tier 3 hunts | Fewer false alarms |
| **IT team** | Runs patching, identities, backups | Uptime — which often conflicts with security |
| **Every employee** | The most-attacked layer | Getting work done |

## The sellers, and what each earns

The same phrase — "we are in cyber security" — covers businesses with completely different economics. This table is the most useful one in the folder for reading the category report.

| Type | What they do | How they charge | Typical margin | Listed examples in this category |
|---|---|---|---|---|
| **Product vendor** | Writes the software | Yearly subscription per user, device or volume of data | Gross margin about 75–80% at scale; heavy R&D and sales cost below that | **Quick Heal**, **eMudhra**, **TAC Infosec**, **Odyssey**, **Subex**; partly **Kratikal**, **Blue Cloud Softech**, **Tanla**, **Route Mobile**, **Valiant** |
| **Distributor** | Imports global products, gives credit and training to thousands of resellers | A cut of each sale | Net margin 1–3% (Redington: 1.3% in FY26) | **Redington**, **iValue** (cyber is 40–45% of its sales) |
| **System integrator / reseller** | Designs and installs multi-vendor set-ups | Project fee plus resale margin, then annual maintenance | Low; working capital heavy | **Meta Infotech**, **Black Box**, **Orient**, **Dynacons**, **Rox Hi-Tech**, **DC Infotech**, **Allied Digital**, **Takyon** |
| **Managed security provider (MSSP / MDR)** | Runs the 24x7 control room | Monthly fee per device or log volume, multi-year contracts | Gross margin perhaps 55–70% *(third-party estimates)*; scales with people | **TechD**, **Sattrix**, **Globesecure**, **Tata Communications**, **Airtel**, **ESDS**, **ITI**, **RailTel** |
| **IT-services security practice** | All of the above for global clients, as one line of a larger firm | Time and material, or managed-service contracts | Similar to the firm's overall margin; rarely disclosed separately | **TCS**, **Infosys**, **Wipro**, **HCLTech**, **Tech Mahindra**, **LTM**, **Persistent**, **Coforge**, **Mphasis**, **Happiest Minds** |
| **Auditor / tester** | VAPT, compliance audits, certification | Fee per engagement | Good on small revenue; little operating leverage; 231 empanelled competitors | **AAA Technologies**, **TAC**, **Kratikal**, **Accedere** |
| **Trust service provider** | Issues certificates and signatures under licence | Per certificate / per signature, plus software licences | High; regulated entry | **eMudhra**, **Protean** |
| **Carrier** | Sells security bundled with the connectivity it already provides | Add-on to the network bill | Not disclosed | **Tata Communications**, **Bharti Airtel**, **Vodafone Idea**, **TTML** |

## How a rupee travels

Take a bank paying ₹100 for an endpoint product from a global vendor:

1. The **integrator** who won the tender keeps roughly ₹8–15.
2. The **distributor** who imported it and gave the integrator 60–90 days' credit keeps ₹2–5.
3. The **vendor** receives the rest. Of that, about 20% is the cost of delivering the service, and at a fast-growing vendor 35–45% goes on sales and marketing.

*(The splits are indicative industry ranges, not from a single source.)* Over 90% of security spending worldwide passes through such partners (Canalys). This is why India's listed cyber companies are mostly distributors, integrators and operators: the product margin is earned abroad.

Then every year after, the bank pays again — the subscription renews, the SOC bills monthly, the auditor returns. Investors in the global leaders watch three numbers for this reason: **ARR** (annual recurring revenue — the yearly value of live subscriptions), **RPO** (contracted revenue not yet billed) and **net retention** (how much last year's customers spend this year; above 110% is strong).

## How big the pool is

| Pool | Size | Source |
|---|---|---|
| World, end-user spending 2026 | US$240 billion, +12.5% | Gartner (July 2025 forecast) |
| World, wider definition | US$308 billion | IDC (March 2026) |
| — of which software / services / network equipment | about US$121 bn / 93 bn / 26 bn | Gartner |
| **India, end-user spending 2026** | **US$3.44 billion, +11.7%** | Gartner (March 2026) |
| Indian security *product* companies' revenue 2025 | US$4.46 billion (400+ companies; more than half earned abroad) | DSCI |
| Indian security *services* revenue FY26 | about US$21 billion (mostly exports by IT-services firms) | DSCI *(secondary)* |

Read the last three lines together: **the Indian home market is about US$3.4 billion — small.** The larger "Indian industry" numbers are export work. A company selling only at home is fishing in a small, crowded pond; the ones growing fast (eMudhra, TAC) are doing it abroad.

## The rule-makers in India

| Body | Rule | What it forces a company to buy |
|---|---|---|
| **CERT-In** (national response team) | Directions of April 2022: report incidents in 6 hours; keep logs 180 days in India. Keeps the panel of 231 auditors | Log management / SIEM; audits |
| **RBI** | Directions of 31 July 2026 for banks: 24x7 cyber SOC, 6-hour reporting, independent audit function | SOC, audit |
| **SEBI** | Cybersecurity and Cyber Resilience Framework (August 2024) for brokers, funds, exchanges: SOC coverage, periodic VAPT and audits | SOC (a shared "market SOC" for small firms), VAPT |
| **IRDAI** | Guidelines 2023, revised April 2026, for insurers | Audit, governance, forensics on call |
| **DoT** | Trusted-source rules (2021) and Telecom Cyber Security Rules (2024) | Approved equipment; reporting |
| **Data Protection Board** | DPDP Act 2023 and Rules 2025; main duties from about May 2027; penalties up to ₹250 crore | Data discovery, DLP, consent and privacy tools, breach response |
| **Controller of Certifying Authorities** | Licenses who may issue digital signatures | — (creates the trust-services market) |
| **NCIIPC** | Declares "protected systems" in power, banking, telecom, transport | Higher-grade controls and audits |

## The other side: insurers and attackers

**Cyber insurers** collected nearly US$15 billion in premium worldwide in 2025 (Munich Re). They matter less for the money than for the checklist: no multi-factor login, no endpoint monitoring, no offline backup — no quote. They are an unofficial regulator.

**Attackers are an industry too.** Ransomware is franchised: developers rent the software to affiliates for a share; access brokers sell the way in. Victims paid about US$820 million in 2025 (Chainalysis) — down 8% even as attacks rose about 50%, because more victims refuse (69% did not pay, per Verizon). The gangs have answered with volume and with pure destruction. Their productivity is what sets the defenders' budget.

Sources for this chapter: Gartner, IDC, DSCI, Canalys, Munich Re, Chainalysis, Verizon; RBI, CERT-In, SEBI, IRDAI, DoT and PIB documents; Redington, iValue, eMudhra, Quick Heal and TAC filings. Links are in `09_sources.md`.
