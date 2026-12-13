# 8. Glossary

Every term in plain words, grouped by layer, then the business terms. The ones the listed companies use most in their own documents are counted in `concepts_in_company_documents.md`.

## General

| Term | Plain meaning |
|---|---|
| **Attack surface** | Everything an attacker could reach |
| **Breach** | An incident in which data was actually taken or exposed |
| **CIA triad** | Confidentiality, integrity, availability — the three promises |
| **Control** | Any safeguard: a product, a setting or a procedure |
| **Defence in depth** | Stacking layers so that one failure is not fatal |
| **Exploit** | The trick that uses a weakness |
| **Kill chain / MITRE ATT&CK** | Standard descriptions of the steps an attacker takes |
| **Lateral movement** | Moving from the first machine broken into, to others |
| **Malware** | Harmful software of any kind |
| **Phishing** | A fake message that tricks someone into giving access; by voice it is "vishing" |
| **Ransomware** | Malware that locks files for payment, usually after copying them |
| **Social engineering** | Tricking a person rather than a machine |
| **Vulnerability** | A weakness; public ones get a **CVE** number and a **CVSS** score from 0 to 10 |
| **Zero-day** | A flaw attackers use before the maker knows of it |
| **Zero trust** | Check every request — who, what device, for what — and never trust by location |

## Identity and access

| Term | Plain meaning |
|---|---|
| **Identity and access management (IAM)** | The systems that decide who is who and what each may open |
| **Multi-factor authentication (MFA)** | Logging in with a password plus a second proof (phone, key, fingerprint) |
| **Passkey** | A password replacement held on your device that only answers the real website |
| **Privileged access management (PAM)** | A vault and recorder for administrator accounts |
| **Single sign-on (SSO)** | One login that opens every application |
| **Machine identity** | The login a program, device or AI agent uses |

## Digital trust and cryptography

| Term | Plain meaning |
|---|---|
| **Encryption and key management** | Scrambling data so only a key-holder can read it, and looking after the keys |
| **Public key infrastructure (PKI)** | The system of certificate authorities and certificates that proves a key belongs to whom it claims |
| **Certificate authority (CA)** | The trusted body that issues certificates; in India licensed by the CCA |
| **Digital signatures and eSign** | A mathematical seal proving who signed and that nothing changed; eSign is India's Aadhaar-based online version |
| **Digital signature certificate (DSC)** | The token-based signature Indian directors and taxpayers use for filings |
| **Hardware security module (HSM)** | A tamper-proof box that holds private keys |
| **Post-quantum cryptography (PQC)** | New methods that a quantum computer cannot break; old ones go after 2030–35 |

## Endpoint security

| Term | Plain meaning |
|---|---|
| **Endpoint** | Any laptop, phone or server |
| **Agent** | The small security program installed on each endpoint |
| **Antivirus and endpoint protection** | Blocks known bad files; the older generation |
| **Endpoint detection and response (EDR / XDR)** | Watches behaviour on each device, and can kill a program or isolate the device; XDR adds email, identity, network and cloud signals |
| **Mobile and device management (MDM / UEM)** | Enforces settings on phones and laptops; can wipe a lost one |

## Network security

| Term | Plain meaning |
|---|---|
| **Firewalls** | Gatekeepers between networks applying a rulebook; "next-generation" ones also inspect the content |
| **UTM** | A small-office box combining firewall and other protections |
| **Intrusion detection and DDoS protection (IDS / IPS)** | Spotting attack patterns in traffic; absorbing floods meant to knock a site offline |
| **VPN** | An encrypted tunnel into the whole office network — the older way |
| **Zero trust and secure access (ZTNA / SASE)** | Connecting a user only to the one application allowed, checked every time; SASE/SSE is this delivered from the vendor's cloud with web filtering |
| **Micro-segmentation** | Dividing the inside of a network into rooms |
| **Telecom signalling and messaging firewalls** | Filters inside mobile networks that block fraudulent SMS and signalling abuse |

## Application, email and data security

| Term | Plain meaning |
|---|---|
| **Email and phishing protection** | Filtering mail for forged senders, bad links and attachments |
| **Application security and secure coding (SAST / DAST / DevSecOps)** | Finding flaws in software while it is written and when it runs |
| **SBOM** | The list of components inside a piece of software |
| **WAF** | A shield in front of a website |
| **Data loss prevention and data privacy (DLP)** | Recognising sensitive data and stopping it leaving; privacy tools find personal data and record consent |
| **Immutable backup** | A copy that cannot be changed or deleted, even by an administrator |

## Cloud security

| Term | Plain meaning |
|---|---|
| **Shared responsibility** | The cloud provider secures the cloud; the customer secures what they put in it |
| **Cloud security posture and workload protection (CSPM / CWPP / CNAPP)** | Continuously checking cloud settings for mistakes, and guarding what runs there; CNAPP is the combined product |
| **Sovereign and secure cloud** | Cloud kept under Indian control and law for government and regulated data |

## Security operations — detect and respond

| Term | Plain meaning |
|---|---|
| **Security operations centre (SOC)** | The 24x7 control room and its people |
| **Log** | The diary each system keeps of what happened |
| **SIEM and SOAR** | SIEM gathers all logs and raises alerts; SOAR runs the automatic response playbook |
| **Managed security services (MSSP / MDR)** | Renting the control room; MDR also acts on the customer's machines |
| **Threat intelligence and threat hunting** | Knowing what attackers are doing; actively searching for ones already inside |
| **Incident response and digital forensics (DFIR)** | Containing a confirmed break-in and working out what happened |
| **Dwell time** | How long an intruder is inside before being noticed (median 14 days in 2025) |

## Testing, audit and compliance

| Term | Plain meaning |
|---|---|
| **Vulnerability assessment and penetration testing (VAPT)** | A scan for known flaws, plus an authorised attempt to break in |
| **Red team** | A longer, stealthy exercise against the whole organisation |
| **Exposure management** | Continuous scanning plus ranking by real danger |
| **Security audit and compliance (GRC)** | Checking against a written standard and keeping the evidence; GRC is governance, risk and compliance |
| **ISO 27001 / SOC 2 / PCI DSS** | The common standards: general, service providers, card data |
| **CERT-In empanelled auditor** | One of the 231 firms approved to audit government and regulated bodies |
| **Regulation that creates demand** | CERT-In Directions, RBI and SEBI frameworks, IRDAI guidelines, the DPDP Act |

## Industrial, telecom and vehicle systems

| Term | Plain meaning |
|---|---|
| **OT / ICS / IoT security** | Protecting factory and utility control systems (OT, ICS, SCADA) and connected devices (IoT) |
| **Automotive and product cyber security** | Building security into vehicles and devices over their life |
| **Defence and government cyber systems** | Encryption equipment, secure networks and cyber training for the state |
| **NCIIPC** | The agency for India's critical information infrastructure |

## AI and what comes next

| Term | Plain meaning |
|---|---|
| **AI in security operations** | AI "agents" sorting alerts and writing investigations |
| **Securing AI itself** | Protecting AI systems; the main flaw is **prompt injection** — hidden text that hijacks the model |
| **Shadow AI** | Staff using AI tools the company has not approved |
| **Deepfakes and AI-enabled fraud** | Cloned voices and faces used to trick staff or customers |

## Business and regulatory terms

| Term | Plain meaning |
|---|---|
| **ARR** | Annual recurring revenue — the yearly value of live subscriptions |
| **RPO** | Contracted revenue not yet billed |
| **Net retention** | What last year's customers spend this year, as a percentage |
| **Platformisation** | One vendor covering many layers, discounting to displace specialists |
| **OEM** | The original product maker (in India, usually a global vendor) |
| **VAD** | Value-added distributor |
| **SI** | System integrator — designs and installs |
| **CISO** | Chief information security officer |
| **CERT-In** | India's national computer emergency response team |
| **CCA** | Controller of Certifying Authorities — licenses digital-signature issuers |
| **DPDP** | Digital Personal Data Protection Act 2023; main duties from about May 2027 |
| **CSCRF** | SEBI's Cybersecurity and Cyber Resilience Framework |
| **DSCI** | Data Security Council of India — the industry body |
