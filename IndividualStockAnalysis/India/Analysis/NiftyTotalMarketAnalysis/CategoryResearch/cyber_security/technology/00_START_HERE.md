# Cyber security — understanding the technology

*Written for an investor, not an engineer. Research as of 13 December 2026.*

This folder explains what cyber security actually is, how it works inside a real company, who sells which part of it, and what is changing. It sits beside the category report so that when a company says "we run a 24x7 SOC with SIEM, SOAR and XDR", you know what was just said and whether it matters.

## The one-paragraph version

Every organisation now runs on computers that are connected to everyone else's. Cyber security is the set of people, software and routines that keep three promises about those computers: secrets stay secret, records are not tampered with, and the systems stay up. No single product does this. Defences are stacked in layers — who you are, the device you use, the network between devices, the applications and data, the cloud, and a control room that watches all of it — because every layer is expected to fail sometimes. The business is large (roughly US$240–310 billion a year worldwide depending on who counts) and it grows 11–13% a year because attacks keep getting faster and regulators keep adding rules.

## How to read this folder

| If you have | Read |
|---|---|
| 16 minutes | Watch the film [`video/film/invisible_break_in.mp4`](video/film/invisible_break_in.mp4): the ten layers, one attack, the eleven pure plays and who keeps the money. Its script is [`invisible_break_in.talk_track.md`](video/film/invisible_break_in.talk_track.md) |
| About an hour, at an easy pace | Watch the four videos in `video/`, in order (each has its script beside it as `….narration.md` and subtitles as `….srt`) |
| 30 minutes | `01_the_basics.md`, then `03_a_working_system_end_to_end.md` |
| An hour or two | All chapters in order |
| A company's concall open in front of you | `08_glossary.md` and `where_each_company_sits.md` |

| File | What it answers |
|---|---|
| `01_the_basics.md` | What is being protected, from whom, and why it is hard |
| `02_the_layers_and_how_each_works.md` | The ten layers, how each one works inside, who leads it globally, which listed Indian companies sell it |
| `03_a_working_system_end_to_end.md` | One Indian bank, one real-style attack, followed minute by minute through every layer |
| `04_stakeholders_and_how_the_money_flows.md` | Buyers, vendors, distributors, integrators, operators, auditors, regulators, insurers, attackers — and who earns what margin |
| `05_recent_developments.md` | What changed from 2024 to December 2026 |
| `06_risks.md` | What can go wrong for the companies that sell security |
| `07_opportunities.md` | Where demand is growing, and which listed companies are placed for it |
| `08_glossary.md` | Every term in plain words |
| `09_sources.md` | Where each fact came from, and how sure it is |
| `concepts_in_company_documents.md` | Made by the engine: which concepts the 81 listed companies talk about most in their own calls, presentations and filings |
| `where_each_company_sits.md` | Made by the engine: each company against the ten layers |

## The four videos

Spoken slowly, with one everyday comparison used throughout (a gated housing society) and real examples for every layer.

| Video | What it covers |
|---|---|
| 1 — The basics | The three promises, who attacks, ransomware, the three ways in, zero trust, why defences are layered |
| 2 — Layers one to five | Identity · digital trust · endpoint · network · email, software and data — each with how it works, a real example and who sells it |
| 3 — Layers six to ten | Cloud · the control room · testing and audit · factories and vehicles · artificial intelligence |
| 4 — An attack, the money and what is changing | A bank attacked minute by minute · the six kinds of seller · India's rules · risks, opportunities, three companies through this lens |

## Five ideas to hold on to

1. **Layers, because each one leaks.** The question is never "is it secure?" but "how many things must fail before the attacker wins?"
2. **Identity is the new front door.** Most break-ins use a real login that was stolen or tricked out of someone, not clever code.
3. **Speed decides.** Criminals now hand a break-in to the next gang in a median of 22 seconds; defenders take a median of 14 days to notice an intruder. Closing that gap is what the control room (the SOC) is for.
4. **In India, rules create the demand.** Six-hour incident reporting, 180 days of logs, yearly audits, a 24x7 SOC for banks, and the data-protection law due in May 2027 are why companies buy.
5. **Know which kind of seller you are looking at.** Product makers (high margin, need scale), distributors (1–3% margin), integrators and operators (people-heavy), auditors (crowded). The same word "cyber security" covers all four.

## How sure the facts are

Each chapter links its sources. Where a number came only from a secondary report it is marked *(secondary)*; where it could not be confirmed it is marked *(unverified)* or left out. Company-specific points come from the companies' own documents in this repository and from their exchange filings.
