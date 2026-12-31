<a href="https://github.com/Sujay2004-real?tab=repositories">
  <picture>
    <source media="(max-width: 600px)" srcset="assets/hero-mobile.svg">
    <img src="assets/hero.svg" width="100%" alt="Sujay G, security and AI engineering student. Hold it up to the light. A UV lamp sweeps over a dark document, and its hidden rosette, words and check digits start to glow.">
  </picture>
</a>

I'm a computer science student in Bengaluru, working where security meets AI. Passports and banknotes carry marks you only see under ultraviolet light. I build tools that work the same way: they hold a link, a prompt, a QR code or an AI agent up to the light and show what's hidden in it.

**[LinkedIn](https://linkedin.com/in/sujay-g-b8b677211)** &nbsp;·&nbsp; **[Email](mailto:sujayg.2004.sep1@gmail.com)**

<details>
<summary><b>One field on the document above is forged. Can you prove which?</b></summary>
<br>

The bottom line has four fields of ten characters, each followed by a check digit. They use the same sum as a real passport (ICAO 9303): `A` is 10 up to `Z` is 35, `<` is 0, multiply by 7, 3, 1 repeating, add up, and keep the last digit.

| Field | Printed | Correct | |
| :--- | :---: | :---: | :--- |
| `RED<TEAM<<` | 1 | 1 | genuine |
| `DETECTION<` | 6 | 6 | genuine |
| `TRUST<ME<<` | 7 | 3 | **forged** |
| `AI<TESTING` | 9 | 9 | genuine |

Under the lamp, the forged digit glows red. The rosettes are fingerprints too: each one is grown from the SHA-256 hash of its repository's name.

</details>

## Testing AI

### [guardgap](https://github.com/Sujay2004-real/guardgap)

<a href="https://github.com/Sujay2004-real/guardgap"><img src="assets/guardgap.svg" width="100%" alt="Ten rules under a lamp. The demo&#39;s tests notice 1 of 10 being removed. guardgap writes the other nine."></a>

An AI agent's permission rules are only as safe as the tests that would notice one missing. guardgap removes each rule, runs the existing tests, and when nothing fails it writes a test that does, then proves it. On five agent setups from public repositories it found two untested rules, and [two false alarms](https://github.com/Sujay2004-real/guardgap/blob/main/RESULTS.md) I traced and wrote up.

`Python` `OpenAI Agents SDK` `pytest` `GitHub Actions`

### [PromptOps](https://github.com/Sujay2004-real/promptops)

<a href="https://github.com/Sujay2004-real/promptops"><img src="assets/promptops.svg" width="100%" alt="The accepted prompt passes 30 of 30 test cases. The candidate passes 28, failing on a medical claim and an unapproved promise, so the change is rejected."></a>

Version control and regression tests for prompts. Change the wording, run the same 30 business cases, and see exactly what broke before it ships. The picture is the bundled demo, which breaks two answers on purpose to prove the gate catches them.

`Python` `YAML` `GitHub Actions`

## Offensive security

### [Red Team Control Center](https://github.com/Sujay2004-real/red-teaming-framework)

<a href="https://github.com/Sujay2004-real/red-teaming-framework"><img src="assets/red-team.svg" width="100%" alt="An in-scope nmap command is stamped in scope, then approved, then runs. An out-of-scope command is stamped out of scope and never runs."></a>

A workspace for authorized security assessments. It reads the engagement letter, drafts a plan with or without an AI provider, and holds every scanner command until a person approves it. Out-of-scope commands are refused by policy. What comes out is an evidence-backed HTML report.

`Python` `FastAPI` `React` `Docker`

## Detection and defence

### [qr-trust](https://github.com/Sujay2004-real/qr-trust)

<a href="https://github.com/Sujay2004-real/qr-trust"><img src="assets/qr-trust.svg" width="100%" alt="A QR code that says HDFC Bank and Receive refund. It pays refund.desk@example, and scanning can only send money. Stamped dangerous."></a>

Checks a QR code for common scams before you open or pay it, fully offline, with UPI support. The code in the picture is real and harmless: scan it with qr-trust and you get this verdict.

`Rust` `GitHub Actions`

### [CyberGuard URL Scanner](https://github.com/Sujay2004-real/cyberguard-url-scanner)

<a href="https://github.com/Sujay2004-real/cyberguard-url-scanner"><img src="assets/cyberguard.svg" width="100%" alt="A fake PayPal address with three parts marked: login in host, plus 25; posing as PayPal, plus 58; bait word, plus 18. Score 100, likely malicious."></a>

Judges a link without opening it. CyberGuard scores the address itself, checks it against a blocklist, and shows which parts gave it away. The score above is its real output. Built for Hackverse 2026. **[Try it live](https://cyberguard-api-grx6.onrender.com)**

`Python` `Flask` `JavaScript`

### [Network Anomaly Detection](https://github.com/Sujay2004-real/network-anomaly-detection)

<a href="https://github.com/Sujay2004-real/network-anomaly-detection"><img src="assets/anomaly.svg" width="100%" alt="A scatter of points cut by random lines. The red outlier is alone after 4 cuts; a normal point takes 13."></a>

Slice data at random and the odd one out is alone first. That is an Isolation Forest. Here it learns what normal traffic looks like from the CIC-IDS2017 dataset, then flags port scans and DDoS floods in replayed traffic, with no labelled attacks in its training.

`Python` `scikit-learn` `Flask`

### [Internship tools](https://github.com/Sujay2004-real/Cybersecurity-Internship)

<a href="https://github.com/Sujay2004-real/Cybersecurity-Internship"><img src="assets/internship.svg" width="100%" alt="Four tools: a file integrity checker comparing hashes, a web scanner checking headers, a port scanner radar, and AES-256 encryption."></a>

A file integrity checker, web app scanner, port scanner and encryption workstation, made at Codtech IT Solutions.

`Python` `Tkinter` `cryptography`

## Off duty

### [Chess Line Interface](https://github.com/Sujay2004-real/chess-line-interface)

<a href="https://github.com/Sujay2004-real/chess-line-interface"><img src="assets/chess.svg" width="100%" alt="The last three moves of the 1858 Opera Game, typed into a terminal: queen b8 check, knight takes b8, rook d8 mate."></a>

Chess in the terminal with real piece graphics, tournament clocks, Chess960 and an optional Stockfish opponent. The picture plays the finish of Morphy's Opera Game, which ships with it.

`Python` `Rust`

### [Cricket Squad Architect](https://github.com/Sujay2004-real/cricket-squad-architect)

<a href="https://github.com/Sujay2004-real/cricket-squad-architect"><img src="assets/cricket.svg" width="100%" alt="Two teams bid in turn for a gold-slab player until Team A wins."></a>

A live multiplayer cricket auction, invented by a friend and built by me with React, Socket.IO and PostgreSQL.

`TypeScript` `React` `Socket.IO` `PostgreSQL`

### [Programming for Placements](https://github.com/Sujay2004-real/Programming-for-Placements)

<a href="https://github.com/Sujay2004-real/Programming-for-Placements"><img src="assets/placements.svg" width="100%" alt="A guessing game from 0 to 10. 4 and 8 are wrong, 6 is correct on the third try."></a>

Small practice programs. So far, a guessing game with three tries.

`Python`

## What I work with

| Area | Tools and topics |
| :--- | :--- |
| **Security** | Red teaming, network troubleshooting, routing and subnetting, Linux hardening, Cisco Packet Tracer |
| **AI and ML** | Agentic systems, RAG, anomaly detection, scikit-learn, prompt evaluation |
| **Building** | Python, FastAPI, Flask, TypeScript, React, Docker, GitHub Actions |
| **Cloud** | Azure fundamentals (AZ-900), cloud security, Linux administration |

## Background

**BE, Computer Science** (IoT, Cybersecurity and Blockchain Technology), East Point College of Engineering and Technology

- Cisco Networking Academy: Introduction to Cybersecurity
- Infosys Springboard: Computer Network and Internet Security; Data Structures and Algorithms
- Student Coordinator at EPCET, and Student of the Year at KGES
