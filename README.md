<a href="https://github.com/Sujay2004-real?tab=repositories">
  <picture>
    <source media="(max-width: 600px)" srcset="assets/hero-mobile.svg">
    <img src="assets/hero.svg" width="100%" alt="Sujay G, security and AI engineering student. Every network is a board. Beside the text, a chessboard made of hex bytes: a red knight hops across it reading bytes until a rook catches it.">
  </picture>
</a>

I'm a computer science student in Bengaluru, working where security meets AI. I write tools that test systems with permission, and tools that notice when someone is testing them without it. Chess is my hobby, which explains the board.

**[LinkedIn](https://linkedin.com/in/sujay-g-b8b677211)** &nbsp;·&nbsp; **[Email](mailto:sujayg.2004.sep1@gmail.com)**

<details>
<summary><b>The board above is a hex dump. Can you read it?</b></summary>
<br>

Its 64 squares are 64 bytes of ASCII, read left to right from the top:

```text
00  49 20 42 52 45 41 4B 20  I BREAK
08  49 4E 20 57 49 54 48 20  IN WITH
10  43 4F 4E 53 45 4E 54 20  CONSENT
18  41 4E 44 20 44 45 46 45  AND DEFE
20  4E 44 20 57 49 54 48 20  ND WITH
28  45 56 49 44 45 4E 43 45  EVIDENCE
30  2E 20 54 52 55 53 54 20  . TRUST
38  4E 4F 54 48 49 4E 47 2E  NOTHING.
```

The knight is an intruder. It only makes legal knight moves, and the bytes it lands on spell **INSIDER**. The rook is the detector: the last hop is the first one to cross its line.

</details>

## <img src="assets/knight.svg" width="28" align="center" alt=""> Offensive security

### [Red Team Control Center](https://github.com/Sujay2004-real/red-teaming-framework)

<a href="https://github.com/Sujay2004-real/red-teaming-framework"><img src="assets/red-team.svg" width="100%" alt="An in-scope nmap command passes the scope policy, waits for approval, then runs. An out-of-scope command is stopped at the policy."></a>

A workspace for authorized security assessments. It reads the engagement letter, drafts a plan with or without an AI provider, and holds every scanner command until a person approves it. Out-of-scope commands are refused by policy. What comes out is an evidence-backed HTML report.

`Python` `FastAPI` `React` `Docker`

## <img src="assets/rook.svg" width="28" align="center" alt=""> Detection and defence

### [Network Anomaly Detection](https://github.com/Sujay2004-real/network-anomaly-detection)

<a href="https://github.com/Sujay2004-real/network-anomaly-detection"><img src="assets/anomaly.svg" width="100%" alt="A scatter of points cut by random lines. The red outlier is alone after 4 cuts; a normal point takes 13."></a>

Slice data at random and the odd one out is alone first. That is an Isolation Forest. Here it learns what normal traffic looks like from the CIC-IDS2017 dataset, then flags port scans and DDoS floods in replayed traffic, with no labelled attacks in its training.

`Python` `scikit-learn` `Flask`

### [CyberGuard URL Scanner](https://github.com/Sujay2004-real/cyberguard-url-scanner)

<a href="https://github.com/Sujay2004-real/cyberguard-url-scanner"><img src="assets/cyberguard.svg" width="100%" alt="A fake PayPal address with three parts marked: login in host, plus 25; posing as PayPal, plus 58; bait word, plus 18. Score 100, likely malicious."></a>

Judges a link without opening it. CyberGuard scores the address itself, checks it against a blocklist, and shows which parts gave it away. The score above is its real output. Built for Hackverse 2026. **[Try it live](https://cyberguard-api-grx6.onrender.com)**

`Python` `Flask` `JavaScript`

## Testing AI

### [guardgap](https://github.com/Sujay2004-real/guardgap)

<a href="https://github.com/Sujay2004-real/guardgap"><img src="assets/guardgap.svg" width="100%" alt="Ten rules drawn as pawns, each lifted off the board in turn. The demo's tests notice 1 of 10. guardgap writes the other nine."></a>

An AI agent's permission rules are only as safe as the tests that would notice one missing. guardgap removes each rule, runs the existing tests, and when nothing fails it writes a test that does, then proves it. On five agent setups from public repositories it found two untested rules, and [two false alarms](https://github.com/Sujay2004-real/guardgap/blob/main/RESULTS.md) I traced and wrote up.

`Python` `OpenAI Agents SDK` `pytest` `GitHub Actions`

### [PromptOps](https://github.com/Sujay2004-real/promptops)

<a href="https://github.com/Sujay2004-real/promptops"><img src="assets/promptops.svg" width="100%" alt="The accepted prompt passes 30 of 30 test cases. The candidate passes 28, failing on a medical claim and an unapproved promise, so the change is rejected."></a>

Version control and regression tests for prompts. Change the wording, run the same 30 business cases, and see exactly what broke before it ships. The picture is the bundled demo, which breaks two answers on purpose to prove the gate catches them.

`Python` `YAML` `GitHub Actions`

## More projects

- **[Chess Line Interface](https://github.com/Sujay2004-real/chess-line-interface)**: chess in the terminal with real piece graphics, tournament clocks, Chess960 and an optional Stockfish opponent.
- **[Cricket Squad Architect](https://github.com/Sujay2004-real/cricket-squad-architect)**: a live multiplayer cricket auction, invented by a friend and built by me with React, Socket.IO and PostgreSQL.
- **[Internship tools](https://github.com/Sujay2004-real/Cybersecurity-Internship)**: a file integrity checker, web app scanner, port scanner and encryption workstation, made at Codtech IT Solutions.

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
