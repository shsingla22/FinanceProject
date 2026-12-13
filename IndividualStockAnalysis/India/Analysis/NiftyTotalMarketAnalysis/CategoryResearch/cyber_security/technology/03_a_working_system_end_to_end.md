# 3. A working system, end to end

The layers make sense once you see them running together. This chapter builds one realistic organisation, shows what it has bought and from what kind of supplier, and then follows one attack through it minute by minute.

**The organisation is invented** — "Sahyadri Bank", a mid-sized Indian private bank — but nothing in it is: every control is one a bank of this size is required or expected to have, every attacker move is taken from the public incident reports of 2024–26, and every supplier type is one of the listed companies in this category.

## Part A — What the bank looks like

- 4,000 staff, 300 branches, a head office in Pune, a data centre in Navi Mumbai and a backup site in Hyderabad.
- Core banking runs in its own data centre. The mobile app and internet banking run on a public cloud. Email and office software are a Microsoft subscription.
- About 5,500 laptops and desktops, 900 servers, 700 ATMs.
- A help desk outsourced to an IT-services company.

## Part B — What it has bought, layer by layer

| Layer | What is installed | Who typically supplies it in India |
|---|---|---|
| Identity and access | One staff directory; single sign-on; MFA by phone app (passkeys for administrators); a vault for administrator passwords | Global products (Microsoft, Okta, CyberArk), installed by an integrator |
| Digital trust | Certificates on every server and for signing payment files; keys in hardware security modules; eSign for customer onboarding | A licensed certifying authority such as **eMudhra**; **Protean** for eSign |
| Endpoint | An EDR agent on every laptop and server | **Quick Heal's Seqrite**, or a global brand bought through **Redington** / **iValue** |
| Network | Firewalls at the data centre and branches; zero-trust access for remote staff; DDoS scrubbing on the internet links | Global brands, installed by **Black Box**, **Orient Technologies**, **Dynacons**; scrubbing from **Tata Communications** or **Airtel** |
| Application, email, data | Mail filter; web application firewall in front of internet banking; code scanning; DLP; offline, unchangeable backups | Mixed global products; testing by **TAC Infosec** / **Kratikal** |
| Cloud | Posture scanner on the cloud account | Global CNAPP product |
| Security operations | A SIEM holding 180 days of logs; a 24x7 SOC run by a managed provider, with two of the bank's own staff overseeing it | **Sattrix**, **TechD**, **Tata Communications**, or a large IT-services firm |
| Testing and audit | Quarterly VAPT, yearly audit by a CERT-In empanelled auditor, an annual red-team exercise | **AAA Technologies**, **TAC Infosec**, **Kratikal** |

Above all this sits a **chief information security officer (CISO)** who reports to the board's risk committee, an incident plan that has been rehearsed, a cyber-insurance policy, and four clocks set by regulators: report to RBI within 6 hours, to CERT-In within 6 hours, keep logs 180 days, and (from May 2027) tell the Data Protection Board and affected customers if personal data is breached.

The security bill for a bank like this is typically several per cent of its technology budget, and most of it recurs every year: subscriptions for the products, a monthly fee for the SOC, fees per audit.

## Part C — An ordinary Tuesday

Before the attack, notice what the system does on a normal day, because this is what the bank is paying for:

- The mail filter stops a few thousand junk and phishing mails.
- The firewalls drop millions of automated probes from the internet.
- The EDR agents send a few hundred million small event records to the cloud.
- The SIEM takes in logs from about 9,000 sources and raises perhaps 400 alerts. Automation closes 350. Analysts look at 50. Two or three deserve a phone call. On most days, none is an intruder.

That funnel — billions of events, hundreds of alerts, a handful of investigations — is the daily work of security. The quality of a SOC is how well it keeps real attacks from being lost in it.

## Part D — The attack, minute by minute

The attackers are a ransomware affiliate. Their plan is the standard one: get in, become administrator, copy the customer database, then lock every server and demand money twice — once for the key, once not to publish.

### Day 1, 09:10 — Stage 1: the phone call

A help-desk agent at the outsourced provider takes a call. The caller says he is a regional manager who has a new phone and cannot log in; he knows the manager's name, employee number and boss (all from LinkedIn and an old leaked spreadsheet). He asks for his MFA to be reset.

*Layer tested: identity — and the human in front of it.* This is exactly how Marks & Spencer was entered in 2025, through a third-party help desk. Voice calls now get 40% more success than email lures.

**Outcome: the defence fails.** The agent resets the MFA. The procedure said to call the manager back on his registered number; it was skipped because the queue was long. The attacker now has a working login for a real manager.

### Day 1, 09:25 — Stage 2: logging in

The attacker signs in through the zero-trust access service. It checks the user (valid) and the device — and the device is not a bank laptop.

*Layer tested: network access.* **Outcome: partly holds.** The policy blocks unknown devices from core banking but allows web mail and the intranet from any browser. The attacker is in the mailbox and the intranet, nothing more. Under an old VPN he would now be inside the whole network.

A log line is written: *new device, new location, MFA reset 15 minutes earlier.* The SIEM scores it "medium". It joins the queue.

### Day 1, 10:40 — Stage 3: turning one account into a foothold

From the manager's real mailbox the attacker sends a colleague in the IT team a spreadsheet "for review". It is internal mail from a known sender, so the mail filter treats it gently. The colleague opens it on a bank laptop and enables the content. A small program starts and calls out to the attacker's server.

*Layer tested: email, then endpoint.* **Outcome: the first real catch.** The EDR agent sees a spreadsheet program start a command window that downloads a file — a classic pattern. It kills the process, and raises a "high" alert. But the attacker's program had already run for about 40 seconds, long enough to copy the login token of the IT engineer from the laptop's memory.

### Day 1, 10:44 — Stage 4: the control room connects the dots

Two alerts now sit in the SIEM about linked people within 90 minutes: an odd login after an MFA reset, and blocked malware sent *from that same account*. A correlation rule joins them into one incident and raises it to "critical". The SOAR playbook runs by itself: it gathers both users' recent logins, pulls the email, and pages the analyst on duty at the managed SOC.

*Layer tested: security operations.* This is the moment the system pays for itself. Either alert alone might have waited hours.

### Day 1, 10:52 — Stage 5: the attacker moves sideways

Meanwhile the attacker uses the stolen engineer token to connect to a file server, looking for administrator passwords saved in scripts — a favourite find.

*Layers tested: privileged access, network segmentation.* **Outcome: holds.** Administrator passwords are not in files; they are in the vault and change after every use. The file server is in a network segment that cannot reach core banking. He finds old documents, not keys. He begins copying 2 GB of files to a file-sharing site.

**Outcome: caught again.** The DLP tool notices account numbers in an upload to an unapproved site and blocks it — after about 200 MB has gone.

### Day 1, 11:05 — Stage 6: containment

The analyst has the picture. With one phone call to the bank's security lead for approval, she:

1. disables both accounts and cancels all their active sessions;
2. cuts the engineer's laptop off the network through the EDR console;
3. blocks the attacker's server address on the firewalls;
4. searches 180 days of logs for any other machine that ever contacted that address. One did — a test server, last week. It is isolated too.

From phone call to containment: 1 hour 55 minutes. The industry median for noticing an intruder at all is 14 days.

### Day 1, 11:30 to 17:00 — Stage 7: the clocks

The bank's incident plan now runs on the regulators' clocks.

- **Within 6 hours:** reports filed to RBI and to CERT-In.
- The insurer is notified; its panel forensic firm is engaged to confirm how far the attacker got.
- The board's risk committee chair is briefed.
- Because 200 MB including some customer account numbers left the building, the legal team prepares customer notices. Once the DPDP rules apply in full (May 2027), the Data Protection Board must be told as well, and failing to do so can cost up to ₹200 crore.

### Day 2 to Day 10 — Stage 8: clean-up and proof

- Forensics confirms nothing was encrypted and core banking was never reached.
- The two laptops and the test server are rebuilt from clean images; every password the engineer could have touched is changed.
- A CERT-In empanelled auditor re-tests the affected systems.
- Backups are test-restored anyway, to prove they would have worked.

### Day 30 — Stage 9: learning

The review produces three changes: the help desk may no longer reset MFA without a call-back and a second approver; web mail from unmanaged devices is switched off; staff administrators move from phone-app MFA to passkeys, which cannot be reset over the phone. Each becomes an item the next audit will check.

## Part E — The scorecard

| Stage | Layer | Result |
|---|---|---|
| Help-desk call | Identity (people and process) | **Failed** |
| Login from unknown device | Zero-trust access | Half held |
| Malicious internal email | Email filter | **Failed** |
| Malware on laptop | Endpoint (EDR) | **Caught**, 40 seconds late |
| Linking the two events | SOC, SIEM, SOAR | **Caught** |
| Hunt for admin passwords | Privileged access vault, segmentation | **Held** |
| Copying data out | DLP | **Caught**, after 200 MB |
| Containment | Managed SOC + EDR + firewall | Done in under 2 hours |

Three of eight controls failed or half-failed, and the bank still lost 200 MB of old files instead of its customer database and a week of operations. **That is what "defence in depth" means in practice, and it is the honest picture of what the industry sells: not prevention, but a much smaller bad day.**

## Part F — The same day without the layers

Run it again at an organisation with only antivirus and a firewall — which describes much of Indian mid-market industry:

- 09:25 the attacker is on the full network by VPN.
- 10:40 the malware runs; signature antivirus does not know it.
- By evening he is administrator, because passwords were in a script.
- Over a week he copies the databases. Nobody is watching the logs.
- On Saturday night every server is encrypted, backups included, because they were on the same network.

This is, in outline, what happened at AIIMS in 2022, at Change Healthcare in 2024 (cost: over US$870 million in one quarter) and at Jaguar Land Rover in 2025 (estimated £1.9 billion to the UK economy). The difference between the two versions of the day is the market this category sells into.

## What to take from the walk-through as an investor

1. **The products are sticky because they are woven together.** Replacing the EDR means re-installing 6,400 agents and rewriting the SOC's rules. This is why CrowdStrike kept 97% of customers after causing a global outage.
2. **The SOC is where the layers become one system** — and it is the layer most Indian listed companies sell. Its economics depend on how many customers one analyst can cover, which is what AI is now changing.
3. **Regulation sets the floor.** The six-hour clocks, 180-day logs and yearly audits are bought whether or not the bank feels at risk.
4. **Most of the product money leaves India.** In the table in Part B, the software is largely foreign; Indian companies distribute it, install it, operate it and audit it. The exceptions — Quick Heal, eMudhra, TAC Infosec, Odyssey, Subex — are the ones building products.

Sources for this chapter: Verizon DBIR 2026 and Mandiant M-Trends 2026 (attack patterns and timings); public reporting on M&S, Change Healthcare, AIIMS and JLR; RBI Directions of 31 July 2026; CERT-In Directions of 28 April 2022; DPDP Rules 2025; NIST SP 800-61r3 (incident response). Links are in `09_sources.md`.
