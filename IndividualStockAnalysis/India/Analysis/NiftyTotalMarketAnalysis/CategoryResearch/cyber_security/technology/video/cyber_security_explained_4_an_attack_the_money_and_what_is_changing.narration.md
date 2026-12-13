# Cyber security explained 4 - An attack, the money and what is changing — the narration

*17 scenes, 13.2 minutes. Spoken by a text-to-speech voice running on this machine; the pictures are built from `storyboard_4.json`.*

## 0:00 — One attack, the money, and what is changing

Welcome to the final part. We have now met all ten layers. In this video, we do three things. First, we watch the layers work together, during one attack on a bank, minute by minute. Second, we follow the money. Who sells what, what margin each kind of company earns, and why India's rules matter so much. And third, we look at what is changing, the risks and the opportunities, and the questions to ask of any company in this sector.

## 0:33 — Now watch it all work together: meet Sahyadri Bank

Let us watch all the layers working together. Sahyadri Bank is an invented, mid sized Indian bank. But everything inside it is real. Four thousand staff. Three hundred branches. Its help desk is run by an outside I T company. The bank has bought every layer. Staff log in with two proofs. Every laptop has an E D R agent. Master passwords are in a vault. A rented control room watches all day and all night. And the regulators have set the clocks. Any incident must be reported to the Reserve Bank and to CERT-In within six hours.

## 1:17 — First, an ordinary Tuesday

Before the attack, look at an ordinary day, because this is what the bank is paying for. The mail filter stops a few thousand junk and fake messages. The firewalls turn away millions of automatic probes from the internet. The agents on the laptops send in hundreds of millions of small records. The control room raises about four hundred alerts. Automation closes three hundred and fifty. Analysts study fifty. Two or three need a phone call. And on most days, none is a real intruder. It is quiet, repetitive work. Like a night guard, the value is not in the thousand quiet nights. It is in the one night that is not quiet.

## 2:05 — 9:10 in the morning — a phone call

It is ten past nine in the morning. The help desk gets a call. The caller says, I am the regional manager. I have a new phone, and I cannot log in. Please reset my second proof. He knows the manager's name, staff number and boss, all found on the internet. The rule says, call the manager back on his registered number. But the queue is long, and the agent skips it. The reset is done. The first layer, identity, has failed. Not because the technology was weak, but because a person was persuaded. At twenty five past nine, the attacker logs in as the manager.

## 2:51 — 9:25 to 10:41 — one layer holds, one fails, one catches him

Now the layers begin to matter. The access system notices that this is not a bank laptop. So it allows only web mail, and nothing else. With an old style V P N, he would now be inside the whole bank. Next, from the manager's real mailbox, he sends a spreadsheet to a colleague in the I T team. The mail filter trusts mail from inside the bank. So that layer fails. The colleague opens the file, and a hidden program starts. But the E D R agent sees a spreadsheet running commands. It stops the program within forty seconds. That was just long enough for the attacker to steal one login token.

## 3:36 — 10:44 — the control room joins the dots

Now the control room earns its fee. It has two separate alerts. One, an unusual login just after a reset. Two, a harmful file sent from that very same account. Each alone looks minor, and might have waited for hours. But the system links them, marks the case as critical, and calls the analyst on duty. Meanwhile, the attacker uses the stolen token to search for master passwords. He finds none, because they are in the vault. He starts copying files out. The exit guard, the data loss tool, blocks him after two hundred megabytes.

## 4:19 — 11:05 — locked out, and the regulators' clock

At five past eleven, the analyst acts. She switches off both accounts. She cuts the engineer's laptop off from the network. She blocks the attacker's address at the gate. Then she searches six months of logs, to see whether any other computer ever contacted that address. From the first phone call to this moment, one hour and fifty five minutes. Remember, the typical company takes fourteen days just to notice. By five in the evening, reports have gone to the Reserve Bank and to CERT-In, inside the six hour limit. Over the next days, the affected computers are rebuilt, and an approved auditor tests everything again.

## 5:04 — Three defences failed. The bank survived.

Now look at the two columns. With the layers, three defences failed or half failed, and the bank still lost only a few old files. Now imagine the same morning at a company with just antivirus and a firewall. By evening, the attacker is an administrator. Within a week, he has copied the databases. On Saturday night, every server is locked, and the backups too. That is roughly what happened at AIIMS, at Change Healthcare and at Jaguar Land Rover. So remember this. The industry does not sell perfect safety. It sells a much smaller bad day. And the gap between these two columns is the market.

## 5:51 — Six kinds of seller — think of the car business

Now, who makes money? The words cyber security cover six very different businesses. Think of the car business. There is the manufacturer who designs the car. The distributor who imports it. The dealer who sells it and fits it. The driver you hire by the month. And the pollution check centre that certifies it. Security is the same. Product makers write the software. Distributors import it. Integrators install it. Managed providers run the control room for a monthly fee. And auditors test and certify. Their profit margins are completely different. So the first question for any company is, which of these is it?

## 6:41 — How a hundred rupees travels — and why it repeats

Follow the money. Suppose a bank pays one hundred rupees for a security product from a global company. The integrator who installed it keeps roughly eight to fifteen rupees. The distributor who imported it keeps two to five. The rest, about eighty rupees, goes abroad to the company that wrote the software. That is why most listed Indian companies in this field are distributors, installers and operators. The big product margin is earned overseas. But notice one more thing. Security is sold like a mobile plan. The bank pays again every year. That repeating income is what investors value most.

## 7:27 — How big is the market — and why India's rules matter

How big is it? The world spends about two hundred and forty billion dollars a year, growing about twelve percent. India's home market is about three and a half billion dollars. That is small. So the Indian companies growing fastest, like eMudhra, earn most of their money abroad. Inside India, demand is created by rules. CERT-In says, report within six hours and keep logs for a hundred and eighty days. The Reserve Bank now requires every bank to have a control room running all day and night. And the data protection law takes full effect around May 2027, with penalties of up to two hundred and fifty crore rupees.

## 8:13 — Change one and two: faster attacks, and AI

Now, what is changing. First, attacks are getting faster, while repairs are getting slower. The hand over between criminal groups now takes twenty two seconds. The typical repair of a dangerous flaw takes forty three days. Second, artificial intelligence. It can now find flaws far faster than people can fix them. So the valuable work is shifting, from finding problems to fixing them. This worries investors in companies that only do scanning. In the spring of 2026, security shares around the world fell on exactly this fear. For service companies that charge by the number of people, A I is both a threat and a chance to earn more per person.

## 9:03 — Change three: a few giants are buying everything

Third, the industry is consolidating. Customers are tired of managing fifty different security products. So the big vendors are buying their way into every layer. Cisco bought Splunk, which makes the control room software. Palo Alto Networks bought CyberArk, the vault company. Google bought Wiz, the cloud security leader. And in November 2026, CrowdStrike agreed to buy Zscaler for about forty four billion dollars. That deal is not yet complete. For Indian distributors and installers, this matters. When there are fewer and bigger suppliers, those suppliers have more power to set the terms.

## 9:50 — Six things that can go wrong

Now the risks for an investor. One. Older products, such as antivirus and firewall boxes, are becoming ordinary and cheap. Two. Microsoft includes security in its office software package at almost no extra cost. It is hard to compete with free. Three. A I may do work that testers and junior analysts are paid for today. Four. India's home market is small and crowded. Five. Government customers place large, irregular orders and pay slowly. Quick Heal, for example, was owed a hundred and thirty eight crore rupees in overdue payments, against yearly sales of two hundred and sixty one crore. Six. Many companies use the cyber label while earning only a small part of their revenue from it.

## 10:46 — Six places where demand is growing

And the opportunities. One. Rules with a date. Above all, the data protection law in 2027. Two. The rented control room, which is the fastest growing line in India. Three. Identity and certificates, with the ten year quantum replacement ahead. Four. Factories, power plants and vehicles. Five. Tools and services that fix problems, not just find them. Six. The government's preference for products made in India. The strongest companies have three things together. A product of their own. Income that repeats every year. And a reason the global giants cannot simply give the same thing away.

## 11:39 — Three listed companies, seen through this lens

Let us apply this to three listed companies. Quick Heal builds its own product in the endpoint layer. That is the high margin kind of business. But its sales fell in the last financial year, it made a loss, and it leans on government orders. eMudhra works in digital trust, a licensed activity, and about sixty two percent of its revenue now comes from outside India, partly through acquisitions. TAC Infosec sells its own testing software. Its revenue almost doubled, with unusually high margins, from a small base of fifty seven crore rupees. Three companies, three layers, three very different stories. The category report beside this video rates all eighty one.

## 12:29 — Seven questions to ask of any company in this sector

To finish, here are seven questions to ask whenever a company says it is in cyber security. Which layer is it in? Does it make the product, resell it, operate it, or audit it? How much of its revenue is really from security? How much of that revenue repeats every year? How long does it take to get paid? Is its layer growing, or is it being given away free by the giants? And what happens to its prices if A I does half the work? The written chapters beside this video go deeper on every point, and list every source. Thank you for watching.
