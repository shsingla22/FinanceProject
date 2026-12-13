# 1. The basics

## What is being protected

Think of a bank branch. It protects three things: the cash in the vault must not be stolen, the ledger must not be altered, and the doors must open every morning. Cyber security protects the same three things for information, and the field gives them names:

| Promise | Plain meaning | What breaking it looks like |
|---|---|---|
| **Confidentiality** | Only the right people can see it | 31 million Star Health customers' records sold through Telegram bots (2024) |
| **Integrity** | Nobody changed it without permission | A payment instruction altered so money goes to the wrong account |
| **Availability** | It works when needed | AIIMS Delhi running on paper for days after ransomware (2022) |

Everything else in this folder is a way of keeping one of these three promises. The US standards body NIST adds a useful definition of **risk**: how likely a harmful event is, multiplied by how bad it would be. Security is not about removing risk — that is impossible — but about spending money where likelihood × damage is largest.

## From whom

Four kinds of attacker matter, and they behave differently:

1. **Criminal gangs, for money.** The largest group by far. Their main product is **ransomware**: software that locks (encrypts) a company's files and demands payment for the key, usually after first copying the data so they can also threaten to publish it. Ransomware was present in 48% of breaches studied by Verizon in its 2026 report. It is run like a franchise: one gang writes the software, "affiliates" rent it, and separate "initial access brokers" sell ready-made break-ins.
2. **States, for spying or sabotage.** Patient and well funded. The "Salt Typhoon" intrusions into telecom operators (2024–26) and the attacks on water plants and power grids in 2026 are examples.
3. **Insiders.** Staff or contractors who misuse the access they legitimately have, on purpose or by mistake.
4. **Opportunists.** Automated scanning of the whole internet for unlocked doors. Most of the 29.4 lakh "incidents" CERT-In counted in India in 2025 are this background noise, not successful attacks.

## How they get in — only three doors

For all the jargon, almost every break-in starts one of three ways (figures are the share of breaches in Verizon's 2026 study):

| Door | Share | What it means |
|---|---|---|
| **A flaw in software** ("vulnerability exploitation") | 31% | A bug in an internet-facing system — often a VPN box or firewall itself — lets the attacker run their own commands. Became the top door in 2026 for the first time in 19 years. |
| **Tricking a person** ("phishing", "social engineering") | 16% | A fake email, text or phone call persuades someone to hand over a password or approve a login. A human is involved somewhere in 62% of breaches. |
| **A stolen password** ("credential abuse") | 13% | Passwords harvested by malware on an employee's home PC, or bought on criminal markets, are simply typed in. |

A fourth route is growing fast: **through a supplier**. 48% of breaches now involve a third party — a software vendor, an outsourcer, a help desk.

## What happens after they are in

Getting in is step one of about seven. The standard description is the **kill chain**: look for a target, prepare the tool, deliver it, exploit, install a foothold, establish remote control, then act on the goal. A more detailed public catalogue, **MITRE ATT&CK**, lists the tactics attackers use in order — getting initial access, running code, staying hidden, stealing more passwords, moving sideways to other machines ("lateral movement"), collecting data, sending it out ("exfiltration"), and finally causing the damage. Security products describe what they catch in ATT&CK terms, so you will see it in presentations.

The important point for a non-engineer: **there is time between the break-in and the damage, and there are several places to catch it.** Mandiant measured the median gap before an intruder is noticed at 14 days in 2025. Each layer of defence is a chance to shorten that.

## Why it is hard

- **The defender must close every door; the attacker needs one.** Change Healthcare, a US payments hub, was taken down in 2024 through a single remote-access system that lacked a second login factor.
- **Software always has bugs.** Google counted 90 previously unknown flaws ("zero-days") being used in attacks in 2025. Even known flaws are slow to fix: organisations fully fixed only 26% of the known-exploited critical ones, taking a median 43 days.
- **People can be fooled**, and AI-made voices and video make that easier.
- **Estates are sprawling.** Laptops, phones, branch offices, three clouds, hundreds of software subscriptions, factory machines, suppliers.
- **Skilled people are scarce.** In India 73% of enterprises report a shortage (DSCI–SANS, 2026). This is the main reason companies rent a monitoring team instead of building one.

## How defenders organise the work

Two ideas from the standards bodies frame nearly every product pitch you will read.

**The six jobs (NIST Cybersecurity Framework 2.0).** *Govern* (decide who is responsible and how much risk is acceptable), *Identify* (know what you own), *Protect* (locks), *Detect* (alarms), *Respond* (contain the fire), *Recover* (restore from backup). A company that only buys "protect" products has locks but no alarm; one that only has a SOC has an alarm but no locks.

**Defence in depth and zero trust.** The old model was a castle: a strong wall (the firewall) around a trusted inside. Once staff worked from home and applications moved to the cloud there was no inside any more. **Zero trust** replaces it with one rule: *never trust a request because of where it comes from; check who is asking, from what device, for what, every time.* It is a design principle, not a product, though many products are sold under the name.

## The vocabulary of the trade in one table

| You will read | It means |
|---|---|
| Threat | Someone or something that could cause harm |
| Vulnerability | A weakness that could be used |
| Exploit | The actual trick that uses a weakness |
| Malware | Any harmful software (viruses, trojans, ransomware) |
| Incident | Something bad happened or may have |
| Breach | An incident where data was actually taken or exposed |
| Control | Any safeguard — a product, a setting or a procedure |
| Attack surface | Everything an attacker could touch |

## Why this is a business

Three forces keep budgets rising whatever the economy does. Attacks cost real money — IBM puts the average breach at US$4.99 million globally and ₹25.5 crore in India in 2026. Regulators now require specific controls and fast reporting. And insurers will not quote for cover without basics such as multi-factor login, endpoint monitoring and backups. The result is spending that behaves more like a utility bill than a discretionary project — which is what makes the sector interesting, and why the next chapter goes through what exactly is bought, layer by layer.

Sources for this chapter: Verizon DBIR 2026; Mandiant M-Trends 2026; Google zero-day review 2025; NIST CSF 2.0 and SP 800-207; MITRE ATT&CK; IBM Cost of a Data Breach 2026; CERT-In via PIB (Jan 2026). Links are in `09_sources.md`.
