# Cyber security explained — the narration

*21 scenes, 11.4 minutes. Spoken by a text-to-speech voice running on this machine; the pictures are built from `storyboard.json`.*

## 0:00 — Cyber security, explained

Welcome. In the next twelve minutes we will go from zero to a working picture of cyber security. What it protects, how the defences are stacked in layers, what happens during a real attack, who makes money from it, and what is changing right now. No engineering background is needed.

## 0:17 — Three promises to keep

Think of a bank branch. The cash must not be stolen, the ledger must not be altered, and the doors must open every morning. Cyber security keeps the same three promises for information. Confidentiality means only the right people can see it. Integrity means nobody changed it without permission. Availability means it works when you need it. Every product you will hear about protects one of these three.

## 0:41 — Who attacks, and why

There are four kinds of attacker. Criminal gangs want money, and their main tool is ransomware: software that locks your files and demands payment. It showed up in almost half of all breaches studied this year. States want secrets, or the ability to sabotage. Insiders misuse access they already have. And opportunists scan the whole internet automatically, looking for any unlocked door.

## 1:04 — Only three doors in

For all the jargon, almost every break-in starts in one of three ways. First, a flaw in software that faces the internet. This became the most common door in 2026. Second, tricking a person, with a fake email or, more and more, a phone call. Third, simply typing in a stolen password. And nearly half of all breaches now come through a supplier. Once inside, attackers hand over to the next gang in about twenty two seconds, while defenders take a median of fourteen days to notice. That gap is the whole problem.

## 1:36 — No wall is enough, so defences are stacked

The old idea was a castle: a strong wall around a trusted inside. But staff now work from home and applications live in the cloud, so there is no inside any more. Today's rule is called zero trust. Never trust a request because of where it comes from. Check who is asking, from which device, and for what, every single time. And because every defence fails sometimes, you stack them in layers. The real question is never, is it secure. It is, how many things must fail before the attacker wins.

## 2:06 — The layers: one to five

Here are the layers, each answering one question. Identity asks, who are you, and what may you touch? This is where most attacks begin, with a stolen login. Digital trust uses cryptography to prove a document is genuine. This is the world of certificates and digital signatures, where eMudhra works. Endpoint security puts a small program on every laptop and server to watch for bad behaviour. This is Quick Heal's layer. Network security decides what may travel between machines. Think firewalls, and now zero trust access. And application, email and data security protects the software, the inbox, and the data itself.

## 2:46 — The layers: six to ten

Cloud security checks that what you rent from Amazon, Microsoft or Google is set up safely, because most cloud breaches are the customer's own mistake. Security operations is the control room, staffed around the clock, that watches every other layer. Most Indian listed companies in this field sell this. Testing and audit asks, do the defences really work, and can we prove it to the regulator? Industrial systems covers factories, power grids and vehicles, machines never designed to be connected. And finally, artificial intelligence, which is now used by both attackers and defenders, and needs protecting itself.

## 3:24 — Identity: the new front door

Let us go one level deeper on four layers. First, identity. A password is something you know. Multi factor authentication adds something you have, like your phone. But a code sent by text message can be typed into a fake website. A passkey fixes that. Your phone holds a secret key that only answers the real website, so there is nothing to steal. Administrator passwords are kept in a vault and change after every use. This layer matters so much that Palo Alto Networks paid twenty five billion dollars this year for the leader in it.

## 3:57 — Digital trust: how a signature works

Second, digital trust. Everyone gets two linked keys. A private key you keep secret, and a public key anyone can see. When you sign a document with your private key, anyone can check it with your public key. That proves it came from you, and was not changed. But how do they know the public key is really yours? A licensed certificate authority checks your identity and issues a certificate saying so. In India, the government licenses about twenty of these. One more thing: quantum computers will break today's keys, so every certificate must be replaced by twenty thirty five. That is a ten year job.

## 4:34 — Endpoint: from lists to behaviour

Third, the endpoint. Old antivirus compared each file with a list of known bad files. It is blind to anything new. The modern approach is called E D R. A small agent on every device records what each program does, and sends that to the cloud. There, software looks for the patterns of an attack. For example, a spreadsheet starting a command window, or thousands of files being rewritten in a minute. On a match, it kills the program and cuts the device off the network in seconds. The catch: this agent is so powerful that one faulty update in 2024 crashed eight and a half million computers.

## 5:10 — The control room: where layers become a system

Fourth, security operations, the control room. Every system keeps a diary, called a log. A system called a SIEM collects all the logs in one place and raises alerts. On a normal day at a mid sized bank, billions of events become about four hundred alerts. Automation closes most of them. Analysts look at perhaps fifty. Two or three deserve a phone call. The skill is not losing the one real attack in that funnel. Most companies cannot staff three shifts of analysts, so they rent the control room from a managed security provider. That rental is the business of many listed Indian companies.

## 5:46 — Meet Sahyadri Bank

Now let us watch it all work together. Sahyadri Bank is invented, but everything in it is real. Four thousand staff, three hundred branches, and a help desk outsourced to an I T company. It has bought every layer. Staff log in with multi factor authentication. Every laptop has an E D R agent. A managed control room watches around the clock. And regulators have set its clocks. Report any incident to the Reserve Bank and to CERT-In within six hours. Keep logs for a hundred and eighty days. Get audited every year.

## 6:18 — Morning: getting in

Nine ten in the morning. A caller tells the help desk he is a regional manager with a new phone, and asks for his login to be reset. He knows the manager's details from the internet. The agent skips the call back, and resets it. The first defence has failed. Nine twenty five. The attacker logs in. Zero trust access notices an unknown device, and allows only web mail. Half held. Ten forty. From the manager's real mailbox, he sends a colleague in I T a spreadsheet. The mail filter trusts internal mail. The colleague opens it. But the endpoint agent sees a spreadsheet starting a command window, and kills it, forty seconds too late to save one login token.

## 6:58 — Late morning: caught and contained

Ten forty four. The control room's system links two alerts: an odd login after a reset, and malware sent from that same account. Together they become critical, and an analyst is paged. Ten fifty two. The attacker hunts for administrator passwords, but they are in the vault, and the network is divided into rooms. He starts copying files out. The data loss tool blocks it after two hundred megabytes. Eleven oh five. The analyst disables both accounts, isolates the laptop, and blocks the attacker's server. Under two hours, start to finish. By five in the evening, the regulators have their reports.

## 7:34 — Three defences failed. The bank survived.

Look at the scorecard. Three of eight defences failed, or half failed. And still the bank lost a few old files, instead of its customer database and a week of business. Run the same morning at a company with only antivirus and a firewall. By evening the attacker is an administrator. Within a week, every server is locked, backups included. That is what happened at AIIMS, at Change Healthcare, and at Jaguar Land Rover, where the bill ran into billions. This industry does not sell prevention. It sells a much smaller bad day.

## 8:05 — Who earns what

Now the money. The words cyber security cover very different businesses. Product makers write the software. Their gross margins are near eighty percent, but they need scale. Distributors import global products. They earn one to three percent. Integrators install it. Managed providers run the control room for a monthly fee. And auditors test and certify. In India, most product money goes to global vendors. Indian listed companies mostly distribute, install, operate and audit. The few that build their own products include Quick Heal, eMudhra, and TAC Infosec.

## 8:41 — In India, rules create the demand

How big is it? The world spends about two hundred and forty billion dollars a year, growing twelve percent. India's home market is about three and a half billion dollars. That is small, which is why the fastest growing Indian companies sell abroad. At home, demand comes from rules. CERT-In requires six hour reporting and a hundred and eighty days of logs. The Reserve Bank now requires banks to run a control room around the clock. The market regulator and the insurance regulator have similar rules. And the data protection law takes full effect around May 2027, with penalties up to two hundred and fifty crore rupees.

## 9:17 — Four shifts since 2024

Four things have changed. One: attacks are faster, and software flaws are now the main way in, while fixing them has become slower. Two: artificial intelligence is on both sides. Attackers use it to write better lures and clone voices. Defenders use it to sort alerts, and one A I model found over ten thousand serious software flaws in two months. Three: the industry is consolidating. Google bought Wiz for thirty two billion dollars. Palo Alto bought CyberArk. CrowdStrike has agreed to buy Zscaler for about forty four billion. Four: the countdown has started on replacing today's cryptography before quantum computers arrive.

## 9:56 — What could go wrong

For someone holding these stocks, the risks are these. Older products like antivirus and firewalls are becoming commodities. Microsoft bundles security into its licences at almost no extra cost. Artificial intelligence may do the work that testing firms and analysts are paid for. India's home market is small and crowded. Government orders are lumpy and slow to pay. And many companies carry the cyber label, with only a small part of their revenue behind it.

## 10:24 — Where demand is growing

And the opportunities. Compliance with a date on it, especially the data protection law in 2027. Renting the control room, the fastest growing line in India. Identity and certificates, with the quantum changeover ahead. Securing factories, utilities and vehicles. Tools that fix flaws, not just find them. And a government preference for products made in India. The strongest position has three things: a product of its own, revenue that repeats every year, and a reason the global giants cannot simply bundle it away.

## 10:57 — Seven questions for any company in this category

So when you next read a company's presentation, ask seven questions. Which layer is it in? Does it build, resell, operate, or audit? What share of its revenue is really security? How much of it repeats every year? How long does it take to get paid? Is its layer growing, or being bundled away? And what happens to its price if A I does half the work? The written chapters beside this video go deeper on every point, with sources. Thank you for watching.
