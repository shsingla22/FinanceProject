# Cyber security explained 2 - Layers one to five — the narration

*22 scenes, 17.5 minutes. Spoken by a text-to-speech voice running on this machine; the pictures are built from `storyboard_2.json`.*

## 0:00 — The layers of defence: one to five

Welcome to part two. In part one, we saw why defences are stacked in layers. Now we go through the layers one at a time. For each layer, we will ask four things. What question does it answer? How does it actually work? What happened in real life when it was missing? And who sells it, around the world and in India? This video covers the first five layers. Identity. Digital trust. The endpoint. The network. And email, software and data.

## 0:38 — Identity: why it comes first

Layer one is identity, and it comes first for a reason. Most attackers today do not break in. They log in. Think of our housing society. The strongest gate is useless if the guard lets in anyone who says, I live in flat forty two. Identity is the system that keeps the list of every person, and every piece of software, that is allowed in, and decides what each one may open. It does three jobs. It checks who you are when you arrive. It decides which doors your card opens. And it removes your access the day you leave. That last job is forgotten surprisingly often.

## 1:24 — Identity: proving who you are

Layer one. Identity. Think of an A T M. To take out money you need two things. Your card, which is something you have. And your P I N, which is something you know. A thief with only one of them gets nothing. Computer logins work the same way. A password alone is one proof. Multi factor authentication adds a second proof, usually a code or a prompt on your phone. This one step would have stopped several of the biggest attacks of recent years. The attack on Change Healthcare in America, which cost over eight hundred million dollars in a single quarter, came through one login that had no second proof.

## 2:11 — Passkeys, single sign-on and the vault for master keys

Three more ideas in identity. First, the passkey. A code sent by text message can still be stolen, because a fake website can ask you to type it. A passkey fixes this. Your phone holds a secret that it will only show to the genuine website. There is nothing for you to type, so nothing to steal. Second, single sign on. You log in once, and that opens all your work applications. Like one identity card for the whole society. Third, the vault. Administrator passwords are master keys. They are locked in a cabinet, signed out for a few minutes, and changed after every use. This vault business is so valuable that its leader, CyberArk, was bought for twenty five billion dollars in 2026.

## 3:05 — Identity in real life: four attacks that began with a login

Here are four real cases. Snowflake's customers, in 2024. Passwords stolen from staff computers, and no second proof. A hundred and sixty five companies were robbed. Change Healthcare, 2024. One remote login without a second proof. Hospitals across America could not be paid for weeks. A software company called Klue, in 2026. One forgotten account from 2022, never switched off, led to about two hundred customer companies being exposed. And Binance, in October 2026. An engineer's login was stolen, and about six billion dollars in crypto currency was taken. Four different industries, and the same weak layer.

## 4:01 — The next problem: identities for machines and AI

There is a newer problem in identity. Not every login belongs to a person. When one computer program talks to another, it also uses a kind of password, called a key. These machine identities now far outnumber human ones. And they are often badly kept. Written into files, never changed, never switched off. Now add A I assistants, which are being given permission to read email, book payments and change settings. Each one needs an identity, and limits. Think of giving a new temporary worker a master key on the first day. This is the fastest growing worry in the layer, and a growing budget.

## 4:48 — Encryption: scrambling, at rest and on the move

Layer two starts with encryption. Encryption means scrambling information so that only someone with the right key can read it. You use it every day. When you see the small padlock in your web browser, the traffic between you and the bank is scrambled. That is encryption on the move. When your phone is locked, the files on it are scrambled. That is encryption at rest. If a thief steals a scrambled laptop, he gets a useless brick. But encryption is only as safe as the key. So companies keep their most important keys inside sealed, tamper proof boxes, called hardware security modules. Think of them as a safe for keys.

## 5:34 — Digital trust: a lock anyone can close, and only you can open

Layer two. Digital trust. This rests on one clever idea. Imagine you hand out open padlocks to everyone. Anyone can put a letter in a box and snap your padlock shut. But only you have the key to open it. In computing, the padlock is called your public key, and the key you keep is your private key. Now turn it around. If you lock something with your private key, anyone can check it using your public key. That proves it came from you, and that nobody changed it. That is a digital signature. It is the modern version of a wax seal on an envelope.

## 6:17 — Who vouches for the key? The certificate authority

But there is a gap. How do I know that a public key really belongs to my bank, and not to a fraudster? Somebody trusted must vouch for it. Think of the passport office. It checks who you are, and then issues a passport that everyone accepts. In the digital world, that body is called a certificate authority, and the passport is called a digital certificate. In India, the government licenses about twenty such authorities. Only they can issue the digital signature that a company director uses to file documents with the government. eMudhra is the largest. There is also e Sign, where your identity is confirmed through Aadhaar, and you can sign a loan agreement on your phone.

## 7:06 — The quantum deadline: every lock must be replaced by 2035

One big change is coming in this layer. The locks used today are safe because ordinary computers would need thousands of years to break them. But a new kind of machine, the quantum computer, could one day do it quickly. Attackers know this. Some are already copying scrambled data today, hoping to read it later. Harvest now, decrypt later. So the American standards body has published new, stronger methods, and set a timetable. The old methods are discouraged after 2030, and not allowed after 2035. Every certificate and every security device must be replaced. That is about ten years of steady work for companies in this layer.

## 7:56 — Endpoint: what it is, and why attackers want it

Layer three is the endpoint. That is simply the trade's word for a device where work happens. A laptop, a phone, a server in the data centre, even a cash machine. A mid sized bank has several thousand of them. Why do attackers care? Because the endpoint is where the passwords are typed, where the files sit, and where their harmful program must actually run. In our housing society, it is the individual flat. Even with a guard at the gate, each flat needs its own lock, because sooner or later, someone gets past the gate.

## 8:37 — Endpoint: from a wanted list to a watchful guard

Layer three. The endpoint, meaning each laptop, phone and server. The old protection is antivirus. Think of a guard holding a book of wanted photographs. If a face matches, he stops the person. But a new criminal, whose photo is not in the book, walks straight past. The modern protection is called E D R, endpoint detection and response. This guard does not look at faces. He watches behaviour. Why is this visitor trying every door handle? Why is he carrying files out at midnight? He does not need to have seen this person before. He recognises what a burglary looks like.

## 9:23 — How EDR works — and its one big danger

Here is how it works in practice. A small program, called an agent, sits on every device. It records what each program does and sends that to a central service. Suppose a spreadsheet suddenly starts running hidden commands, or thousands of files are rewritten in one minute. The service recognises an attack, stops the program, and cuts that device off from the network. But there is a danger. This agent is very powerful. In July 2024, one faulty update from the leading vendor, CrowdStrike, crashed about eight and a half million computers worldwide. Airlines and banks stopped. In India, the listed company that builds this layer is Quick Heal, through its business brand Seqrite.

## 10:15 — Beyond the laptop: XDR, phones, and who sells this layer

Two more terms in this layer. X D R takes the same idea as E D R, and adds signals from email, logins and the network, so one screen shows the whole story. And device management lets a company set rules on every phone and laptop, and wipe one that is lost. Who sells this layer? The global leader is CrowdStrike, with over six billion dollars of yearly subscriptions, growing twenty seven percent. Its biggest rival is Microsoft, which includes endpoint protection inside its office package. In India, Quick Heal is the one listed company that builds this itself. More than half its revenue now comes from businesses rather than home users.

## 11:04 — Network: the roads between the buildings

Layer four is the network. If devices are the flats, the network is the roads and corridors that connect them. Everything an attacker does, he does by travelling along these roads. He comes in from the internet. He moves from one computer to another. He sends stolen data out. So network security is about controlling the roads. Where are the gates? Who may pass? Which wings of the building are locked off from each other? And is anyone carrying something out that they should not?

## 11:40 — Network: the gate, the guard and the escort

Layer four. The network. The basic tool is the firewall. This is the guard at the gate with a rulebook. This vehicle may enter. That one may not. Next, think about staff working from home. The older tool is called a V P N. It is like giving a visitor a key to the entire building. If a thief steals that key, he can go everywhere. The newer approach is called zero trust access. Here the visitor is escorted to one room only, and checked again each time. There is also protection against flooding, where attackers send so much junk traffic that a website collapses. Like a crowd deliberately blocking the gate. Telecom companies such as Tata Communications and Airtel sell that protection.

## 12:34 — A real example: why the VPN is being replaced

Here is why this layer is changing. Many of the worst break ins of the last few years came through the remote access box itself. In the 2026 studies, the most common door was a software flaw, and very often that flaw was in the company's own V P N or firewall, sitting on the edge of the internet. So companies are moving to a service in the cloud that checks each person and connects them to one application only. The trade name is S A S E, pronounced sassy. The leader, Zscaler, is being bought by CrowdStrike for about forty four billion dollars. The old firewall boxes are still sold, but that market is flat. The cloud version grows about twenty percent a year.

## 13:23 — An Indian speciality: stopping fraud inside the phone network

One corner of this layer is especially Indian. You know the fraud messages that say, your electricity will be cut tonight, click here. Mobile operators fight these inside their own networks, with filters called messaging firewalls. They check each message against rules and known fraud patterns, and block the bad ones before they reach your phone. Two listed Indian companies, Tanla and Route Mobile, sell this to mobile operators. Indians reported losses of over twenty two thousand crore rupees to cyber fraud in 2025. So this is a real and growing need, though it is paid for by telecom companies, not by the public.

## 14:08 — Email: checking every parcel at the gate

Layer five has three parts, and we will take them one at a time. First, email. Email is still the easiest way to reach an employee. So every incoming message is checked, like parcels at the society gate. The filter asks three questions. Is the sender who he claims to be, or is the address forged? Does the link lead somewhere dangerous? And what does the attachment do when opened? To answer the last one, it opens the attachment inside a sealed test room, called a sandbox, and watches. The most expensive email fraud needs no harmful file at all. It is simply a convincing message from the boss, asking accounts to pay a new supplier today.

## 15:00 — Software: inspect the building work before moving in

Second, the software a company writes for itself, such as a bank's mobile app. Mistakes in that software become doors. So the code is checked before release, the way building work is inspected before you move in. There is another risk. Modern software is assembled from hundreds of ready made parts written by strangers. If one part is poisoned, everyone who used it is affected. In early 2026, exactly this happened. Several widely used free components were tampered with, and companies including OpenAI were affected. So buyers now ask for an ingredient list for software, just like the label on packaged food. It is called a software bill of materials.

## 15:50 — Data: guard the exit, and keep a spare copy in the locker

Third, the data itself. Two tools matter most. The first is called data loss prevention. Think of a guard at the exit who checks bags. This tool recognises card numbers, Aadhaar numbers or confidential files, and stops them from being emailed out, copied to a pen drive, or pasted into an A I chat window. The second is backup. A spare copy of everything, kept where the attacker cannot reach or change it. Like copies of your property papers in a bank locker. With a good backup, a company can refuse to pay a ransom. And India's data protection law, from 2027, will require companies to know where personal data is kept. Quick Heal is selling tools for exactly this.

## 16:43 — Layers one to five, in one line each

Let us repeat the five layers in one line each. Identity. Prove who you are, with two proofs, and lock away the master keys. Digital trust. Seals and certificates that prove a document is genuine. Endpoint. A watchful guard on every device. Network. A gate, and an escort to one room only. And email, software and data. Check the parcels, inspect the building work, guard the exit, and keep a spare copy in the locker. In the next video, we climb to the cloud, the control room, testing, factories, and artificial intelligence.
