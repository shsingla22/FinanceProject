# 2. The layers, and how each one works

Security is bought and sold in layers. Each answers one question. For every layer below: the question it answers, how it works inside, the words you will meet, who leads it worldwide, and which listed Indian companies in this category sell it. (For the company-by-company view built from their own documents, see `where_each_company_sits.md`.)

```
                    ┌───────────────────────────────────────────────┐
   WATCHES ALL  →   │ 7. Security operations — detect and respond   │
                    └───────────────────────────────────────────────┘
   1. Identity and access            who are you, what may you touch?
   2. Digital trust and cryptography can this be proved and kept secret?
   3. Endpoint security              is this device behaving?
   4. Network security               what may travel between machines?
   5. Application, email and data    is the software and the data safe?
   6. Cloud security                 is what we rent set up safely?
   8. Testing, audit and compliance  does it really work — and can we prove it?
   9. Industrial, telecom and vehicle systems   the same, for machines
  10. AI and what comes next         the new tools on both sides
```

---

## Layer 1 — Identity and access

**The question:** who are you, and what are you allowed to touch?

**How it works.** Every person, and every piece of software, gets an identity in a central directory. Logging in is *authentication* (proving who you are); what you can then open is *authorisation*. Three ideas do most of the work:

- **Multi-factor authentication (MFA).** A password is something you *know*. MFA adds something you *have* (a phone, a hardware key) or *are* (fingerprint). One-time codes by SMS are the weak form, because a fake website can ask for the code and replay it. **Passkeys** are the strong form: your phone holds a secret key that only answers the real website, so there is nothing to type into a fake one. The FIDO Alliance counted about 5 billion passkeys in use by May 2026.
- **Single sign-on (SSO).** Log in once to a central service, which then vouches for you to every application. Convenient, and it means one place to switch a leaver off — but also one place to attack.
- **Privileged access management (PAM).** Administrator accounts can do anything, so their passwords are locked in a vault, checked out for minutes at a time, and every session is recorded.

Software has identities too — "service accounts", API keys, and now AI agents. These "machine identities" outnumber people many times over and are the fastest-growing worry.

**Why it matters most.** Snowflake's customers (2024), Change Healthcare (2024) and Binance (2026) were all entered with a real, stolen login. That is why Palo Alto Networks paid about US$25 billion for CyberArk, the PAM leader, in February 2026.

**Global leaders:** Microsoft (Entra), Okta, CyberArk (now Palo Alto), SailPoint, Ping.
**Listed in India:** **eMudhra** (identity and authentication products alongside its certificate business), **Odyssey Technologies** (530175; authentication and signing software), and the IT-services firms that implement the global products — **Hexaware**, **Happiest Minds**, **TCS**, **Infosys**, **Wipro**, **HCLTech**.

---

## Layer 2 — Digital trust and cryptography

**The question:** can we prove a message or document is genuine, and keep it secret in transit?

**How it works.** Modern cryptography gives each party a pair of mathematically linked keys: a *private* key kept secret and a *public* key anyone may see. What one locks, only the other unlocks. Two uses follow:

- **Encryption:** lock a message with someone's public key; only their private key opens it.
- **Digital signature:** "lock" a fingerprint of a document with your private key; anyone can check it with your public key, proving it came from you and has not been changed.

But how do you know a public key really belongs to your bank? A trusted third party — a **certificate authority (CA)** — checks the owner's identity and issues a **digital certificate** saying so. The whole arrangement of CAs, certificates and the rules for issuing and cancelling them is **public key infrastructure (PKI)**. The padlock in your browser is PKI at work. Private keys that must never leak are kept inside tamper-proof boxes called **hardware security modules (HSMs)**.

**The Indian twist.** Under the IT Act, a government office — the Controller of Certifying Authorities — licenses about 20 CAs. Only they can issue legally valid digital signature certificates (the USB token a company director uses to file with the MCA or GST portals). **eSign** is the online version: your identity is confirmed through Aadhaar, and a one-time signature is created for you. It is a licensed, regulated activity — a moat of sorts.

**What is changing: post-quantum cryptography.** A large enough quantum computer would break today's public-key methods (RSA and elliptic curves). Attackers can copy encrypted data now and decrypt it later. NIST published replacement standards in August 2024 and, in October 2026, set the timetable: the old methods deprecated after 2030 and disallowed after 2035. Every certificate, HSM and piece of network equipment must be inventoried and migrated — a decade of work for this layer.

**Global leaders:** DigiCert, Entrust, Thales (HSMs), Let's Encrypt (free web certificates).
**Listed in India:** **eMudhra** (calls itself India's largest certifying authority; about 62% of FY26 revenue now from outside India), **Protean eGov** (eSign and identity services), **Odyssey Technologies**, **BEL** and **ITI** (encryption equipment for defence and government).

---

## Layer 3 — Endpoint security

**The question:** is this laptop, phone or server behaving as it should?

**How it works.** An "endpoint" is any device where work happens. A small program called an **agent** is installed on each.

- **Antivirus** (first generation) compares every file with a list of known bad files ("signatures"). Cheap, and blind to anything new.
- **EDR — endpoint detection and response** (current generation) does not look at files but at *behaviour*. The agent records what every program does — which other programs it starts, which files it touches, where it connects — and sends that stream to the cloud. There, rules and machine-learning models look for attack patterns: Word starting a command window, a program reading the memory where passwords sit, thousands of files being rewritten in a minute. On a match the agent can kill the program and cut the device off the network in seconds.
- **XDR** extends the same idea across email, identity, network and cloud signals so one console sees the whole story.
- **Mobile device management (MDM)** enforces settings on phones and laptops and can wipe a lost one.

The catch: an agent sees everything and runs with the highest privileges, so a faulty update can crash the machine. On 19 July 2024 one bad CrowdStrike update stopped about 8.5 million Windows computers worldwide.

**Global leaders:** CrowdStrike (annual recurring revenue US$6.26 billion, +27%), Microsoft Defender, SentinelOne, Palo Alto (Cortex).
**Listed in India:** **Quick Heal** — consumer antivirus under its own name and the enterprise line **Seqrite** (endpoint protection, EDR/XDR, device management, zero trust). It is the only listed Indian company that builds this layer itself; enterprise is now more than half its revenue. Distributors **Redington** and **iValue** and integrators such as **Meta Infotech** (544441) sell the global brands.

---

## Layer 4 — Network security

**The question:** what is allowed to travel between machines, and from where?

**How it works.**

- A **firewall** sits where networks meet and applies a rulebook: this traffic may pass, that may not. A "next-generation" firewall also opens the traffic, recognises the application inside it and looks for attacks.
- **IDS/IPS** (intrusion detection / prevention) watches traffic for known attack patterns and raises an alarm or blocks.
- **DDoS protection** absorbs floods of junk traffic meant to knock a website over; it needs a very large network, so it is sold by telecom carriers and specialists like Cloudflare.
- **VPN** (older) gives a remote worker an encrypted tunnel *into the whole office network* — and so gives the same to a thief with that worker's password.
- **ZTNA — zero-trust network access** (newer) connects the worker only to the one application they are entitled to, after checking identity and device, every time. Bundled with a cloud web filter and other controls and delivered from the vendor's own worldwide network, this is called **SASE** or **SSE**. Appliances are flat; this cloud-delivered part grows about 20% a year.
- **Micro-segmentation** divides the inside of a network into small rooms so that an intruder in one cannot walk into the rest.

There is also a telecom-specific corner: **signalling and SMS firewalls** that sit inside mobile operators' networks and block fraudulent messages and calls.

**Global leaders:** Palo Alto Networks, Fortinet (designs its own chips, so lowest cost), Check Point, Cisco, Zscaler (being bought by CrowdStrike for about US$43.9 billion), Cloudflare, Netskope.
**Listed in India:** carriers that sell it as a managed service — **Tata Communications**, **Bharti Airtel** ("Airtel Secure"), **Vodafone Idea** ("Vi Secure"), **Tata Teleservices (Maharashtra)**, **RailTel**; integrators that install the global brands — **Black Box**, **Orient Technologies**, **Dynacons**, **Rox Hi-Tech**, **DC Infotech**, **Takyon** (544471), **Allied Digital**; **D-Link India** (small-office gateways); **Valiant Communications** (526775; equipment for power utilities); **Route Mobile** and **Tanla** (telecom messaging firewalls and anti-phishing).

---

## Layer 5 — Application, email and data security

**The question:** is the software we write safe, is the mail genuine, and is the data itself guarded?

**How it works.**

- **Email security** filters incoming mail: it checks whether the sender's domain is forged, opens attachments in a sealed test machine (a "sandbox") to see what they do, and rewrites links so they are checked at the moment of clicking.
- **Application security** finds flaws in software before attackers do. Tools read the source code for mistakes (SAST), attack the running application (DAST), and list the open-source components inside it so that when one is found faulty you know where it is used (the list is a "software bill of materials", SBOM). Doing all this inside the developers' pipeline is called **DevSecOps**. A **web application firewall (WAF)** shields a live website from common attacks.
- **Data security** follows the data rather than the device. **Data loss prevention (DLP)** recognises card numbers, Aadhaar numbers or source code and blocks them from being emailed out or pasted into a chatbot. **Encryption and key management** make stolen files unreadable. **Backup** kept offline or made unchangeable ("immutable") is what lets a company refuse to pay a ransom.
- **Data privacy** tools find where personal data lives, record consent and handle people's requests — the work India's DPDP law requires.

**Global leaders:** Proofpoint (email), Snyk and Checkmarx (code), Varonis (data), Rubrik (backup and recovery).
**Listed in India:** **Quick Heal/Seqrite** (data privacy and DLP modules, pitched at the DPDP deadline), **TAC Infosec** and **Kratikal** (544811) (application testing platforms and phishing-simulation tools), **Tanla** (anti-phishing on messaging), **Expleo Solutions** and the IT-services firms (secure-coding and testing services).

---

## Layer 6 — Cloud security

**The question:** is what we rent from Amazon, Microsoft or Google set up safely?

**How it works.** The starting point is **shared responsibility**: the cloud provider secures the buildings, hardware and core software; the customer is responsible for how they configure it, who has access and what data they put there. Almost all cloud breaches are on the customer's side of that line — a storage bucket left public, an administrator account without MFA.

- **CSPM (posture management)** continually reads the cloud's settings through its programming interface and flags dangerous ones.
- **CWPP (workload protection)** guards the virtual machines and containers that run there.
- **CNAPP** is the combination, plus a map that joins a misconfiguration, a software flaw and an over-powerful identity into one "attack path", so teams fix the few combinations that actually lead to the crown jewels. Wiz pioneered this without needing agents; Google paid US$32 billion for it in March 2026.

**Sovereign cloud** is the Indian angle: government and regulated data kept in India, on Indian-controlled infrastructure, with the security controls and certifications that implies.

**Global leaders:** Wiz (Google), Palo Alto (Cortex Cloud), CrowdStrike, Microsoft.
**Listed in India:** **ESDS Software Solution** (cloud with its own security products and managed security), **SecureKloud**, **Protean** ("Cloud & Infosec"), **Tata Communications**, **RailTel**, and the large IT-services firms.

---

## Layer 7 — Security operations — detect and respond

**The question:** if someone got past all of the above, would we notice — and how fast could we stop them?

**How it works.** This is the control room, the **security operations centre (SOC)**: people in shifts, 24x7, in front of two main systems.

- **SIEM** (security information and event management) collects the logs — the diaries every system keeps — from every layer into one searchable place, and runs rules across them: "the same account logged in from Mumbai and Moscow within an hour". India's CERT-In rule that logs be kept 180 days is, in effect, a rule to own something like a SIEM.
- **SOAR** (orchestration and automated response) is the playbook: when alert X fires, automatically gather these facts, disable that account, open a ticket.
- **Analysts** work in tiers: tier 1 sorts real alarms from false ones, tier 2 investigates, tier 3 hunts for intruders nobody has alerted on (**threat hunting**), guided by **threat intelligence** — knowledge of what particular gangs are doing this month.
- **Incident response and forensics** is the fire brigade and the detective work after a confirmed break-in.

Most companies cannot hire three shifts of analysts, so they rent the control room: an **MSSP** (managed security service provider) runs it for them; **MDR** (managed detection and response) is the version that also acts on the customer's machines. It is recurring revenue, but people-heavy — gross margins roughly 58–68% *(third-party estimate)* against about 80% for software.

**What is changing.** AI "agents" now do much of tier 1 — reading an alert, pulling the evidence, writing the summary. IBM found firms using AI and automation in the SOC had breach costs about US$2 million lower. This threatens labour-priced services and helps whoever adopts it first.

**Global leaders:** Splunk (Cisco), Microsoft Sentinel, Palo Alto XSIAM, Google SecOps with Mandiant, CrowdStrike; Arctic Wolf and the big IT-services firms for the managed service.
**Listed in India:** pure plays **TechD Cybersecurity**, **Sattrix** (544189), **Globesecure** (GSTL); **Quick Heal** (Seqrite XDR/MDR); carriers **Tata Communications** and **Airtel** (which won the Indian Railways SOC covering 190,000+ assets); **ITI** and **RailTel** (SOC-as-a-service for government); **ESDS**, **Allied Digital**, **Trident Techlabs**, **Esconet**, **3i Infotech**; and the security practices of **TCS**, **Infosys**, **Wipro**, **HCLTech**, **Tech Mahindra**, **LTM**, **Mphasis**, **Coforge**, **Persistent**, **Happiest Minds**.

---

## Layer 8 — Testing, audit and compliance

**The question:** do the defences really work — and can we prove it to a regulator?

**How it works.**

- **Vulnerability assessment (VA)** is a scan: software checks every system against the public catalogue of known flaws (each has a "CVE" number and a 0–10 severity score, CVSS) and lists what is unpatched.
- **Penetration testing (PT)** is a hired, authorised break-in: a tester tries to actually get in and shows how far they got. Together: **VAPT**. A **red team** is a longer, stealthier exercise against the whole organisation.
- **Exposure management** is the modern product form: continuous scanning plus ranking by what is actually being attacked and what it leads to.
- **Audit and certification** checks the organisation against a written standard — ISO 27001 (general), PCI DSS (card data), SOC 2 (service providers) — and issues a report. **GRC** (governance, risk and compliance) software keeps the paperwork.

**The Indian engine.** CERT-In keeps a panel of approved auditors — 231 firms as of December 2025. Government bodies, banks, insurers and market intermediaries must use one for their periodic audits. The panel creates demand but not pricing power: with 231 firms it is crowded and bid on price. The rule-makers are listed in chapter 4.

**Global leaders:** Tenable, Qualys, Rapid7 (scanners — mature and slow-growing), the Big Four (audit).
**Listed in India:** **AAA Technologies** (audit pure play), **TAC Infosec** (its own vulnerability-management platform, sold as software), **Kratikal** (544811), **TechD Cybersecurity**, **Sattrix**, **Accedere** (531533; compliance audits), **Esconet**, **Silver Touch**.

---

## Layer 9 — Industrial, telecom and vehicle systems

**The question:** how do you protect machines that were never designed to be connected?

**How it works.** Factories, power grids, pipelines and railways run on **operational technology (OT)** — controllers and sensors (ICS, SCADA) built to run untouched for 20 years. You cannot install an agent on them or restart them for a patch, and a mistake can injure people. So the priorities flip: safety and availability first, confidentiality last. The method is different too: draw up an inventory by *passively listening* to the plant's network traffic, separate the plant network from the office network, and watch for commands that are out of pattern. **IoT security** applies the same thinking to cameras, meters and sensors; India's rule that CCTV cameras pass government security testing (mandatory from April 2026) is an example of regulation reaching this layer.

**Vehicles and products.** A modern car has a hundred computers. UN regulations now require car makers to manage cyber risk through the vehicle's life, which creates engineering work for the firms that write vehicle software.

**Defence and government.** Encryption devices, secure networks and cyber-range training systems, bought through defence procurement with a preference for domestic suppliers.

**Global leaders:** Claroty, Dragos (Accenture bought a majority in 2026), Nozomi (bought by Mitsubishi Electric), Armis (bought by ServiceNow), plus Siemens, ABB and Honeywell for their own equipment.
**Listed in India:** **Subex** (its Sectrio OT/IoT product), **Valiant Communications** (526775; utilities), **KPIT**, **Tata Elxsi**, **Tata Technologies** and **LTTS** (vehicle and product security engineering), **Siemens**, **ABB India**, **Honeywell Automation** (as part of their automation offers), **BEL**, **Zen Technologies**, **Apollo Micro Systems** and **M&M** (defence and homeland security), **ITI**.

---

## Layer 10 — AI and what comes next

**The question:** what do the new tools change, for attacker and defender?

**How it works — three separate things share the label.**

1. **AI used by attackers.** Mostly it speeds up what they already did: better-written phishing in any language, cloned voices and deepfake video calls, faster hunting for flaws. In November 2025 Anthropic reported the first espionage campaign in which an AI model carried out most of the steps itself.
2. **AI used by defenders.** Sorting alerts and writing investigations in the SOC, and finding software flaws at scale: a restricted Anthropic model found more than 10,000 serious flaws in widely used software in early 2026 — far faster than they could be patched. Finding is no longer the bottleneck; fixing is.
3. **Securing AI itself.** A language model cannot reliably tell instructions from the data it is reading, so text hidden in a web page or email can hijack it — **prompt injection**, ranked first in OWASP's list of AI application risks and still unsolved (a 2025 academic paper broke all 12 published defences it tried). Add staff pasting confidential material into public chatbots ("shadow AI") and AI agents holding real permissions, and a new spending line appears. Gartner sizes "securing AI" at US$4.8 billion by 2027.

**Listed in India:** 23 of the 81 companies speak of securing AI in their own documents (see `concepts_in_company_documents.md`) — it is the fifth most-discussed concept — but nobody yet earns disclosed revenue here. The claims to watch are AI features inside existing products (**Quick Heal/Seqrite**, **TAC Infosec**, **Kratikal**, **Blue Cloud Softech**) and AI-run SOC services from the IT-services firms. Treat them as claims until numbers appear.

---

## Reading a company against the layers

Three questions turn the map into analysis:

1. **Which layers, and does it build or resell?** Building (Quick Heal, eMudhra, TAC, Odyssey, Subex) means software margins and R&D risk; reselling and installing means thin margins and working-capital risk; operating a SOC or auditing means people-based revenue.
2. **Is the layer growing or maturing?** Growing: identity, cloud, SASE, managed detection, OT, AI security. Maturing: antivirus, firewall appliances, basic scanning.
3. **Is it being bundled away?** Microsoft includes endpoint, identity and SIEM tools in its top licence; the global platforms (Palo Alto, CrowdStrike) are buying their way across every layer. A small vendor needs a reason to exist that the bundle does not cover — regulation, sovereignty, price, or a niche.

Sources for this chapter: NIST SP 800-207, FIPS 203–205 and IR 8547; CISA on phishing-resistant MFA; FIDO Alliance; Microsoft and CrowdStrike technical documentation; NIST SP 800-82r3; OWASP; Dell'Oro; company earnings releases; CCA; CERT-In via PIB; the listed companies' own documents. Links are in `09_sources.md`.
