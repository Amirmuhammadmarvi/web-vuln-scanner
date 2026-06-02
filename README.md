<div align="center">

# 🔍 Web Vulnerability Scanner

**A modular, CLI-based Python tool for detecting XSS and SQL Injection vulnerabilities**

[![Python](https://img.shields.io/badge/Python-3.8+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![License](https://img.shields.io/badge/License-MIT-E8FF47?style=for-the-badge)](LICENSE)
[![Security](https://img.shields.io/badge/Purpose-Security%20Research-red?style=for-the-badge)]()
[![Status](https://img.shields.io/badge/Status-Complete-brightgreen?style=for-the-badge)]()

</div>

---

## 📋 Overview

A lightweight, modular security tool that detects common web vulnerabilities by injecting payloads into URL parameters and analyzing server responses. Built to demonstrate practical security tooling and real-world attack simulation.

**Supports detection of:**
- ⚡ **XSS** (Cross-Site Scripting) — via payload reflection analysis
- 💉 **SQL Injection** — via database error signature matching across MySQL, PostgreSQL, MSSQL, SQLite, and Oracle

---

## ✨ Features

- 🧩 **Modular architecture** — 4 independent components, easy to extend
- 📦 **External payload files** — 30+ real-world XSS and SQLi strings, fully customizable
- 🗄 **JSON report generation** — timestamped audit trails saved automatically
- 🖥 **Clean CLI interface** — built with `argparse`, intuitive flags
- 🔍 **Multi-database SQLi detection** — error signatures for MySQL, PostgreSQL, MSSQL, SQLite, Oracle
- ✅ **Burp Suite validated** — findings confirmed manually via Repeater to reduce false positives

---

## 🗂 Project Structure

```
web-vuln-scanner/
├── cli.py            # Entry point — argument parsing and orchestration
├── scanner.py        # Core scanning logic (XSS + SQLi detection)
├── reporter.py       # Terminal output and JSON report generation
├── utils.py          # HTTP requests and payload loading utilities
├── payloads/
│   ├── xss.txt       # XSS payload list (30+ strings)
│   └── sqli.txt      # SQL Injection payload list (30+ strings)
├── requirements.txt
└── README.md
```

---

## 🚀 Getting Started

### Prerequisites

- Python 3.8+
- pip

### Installation

```bash
git clone https://github.com/Amirmuhammadmarvi/web-vuln-scanner.git
cd web-vuln-scanner
pip install -r requirements.txt
```

---

## 💻 Usage

**Basic scan:**
```bash
python3 cli.py --url "http://testsite.com/page?id=1"
```

**Scan and save JSON report:**
```bash
python3 cli.py --url "http://testsite.com/page?id=1" --report
```

**Custom payload files:**
```bash
python3 cli.py --url "http://testsite.com/page?id=1" \
  --xss-payloads payloads/xss.txt \
  --sqli-payloads payloads/sqli.txt \
  --report
```

---

## 📊 Example Output

```
╔══════════════════════════════════════╗
║       Web Vulnerability Scanner      ║
║       For Educational Use Only       ║
╚══════════════════════════════════════╝

[*] Target: http://testsite.com/page?id=1

[*] Starting XSS scan...
[+] Loaded 30 payloads from payloads/xss.txt
  [VULNERABLE] XSS detected → <script>alert('XSS')</script>
  [safe]       Payload not reflected → <img src=x onerror=alert(1)>

[*] Starting SQLi scan...
[+] Loaded 30 payloads from payloads/sqli.txt
  [VULNERABLE] SQLi detected | signature: "you have an error in your sql syntax"
  [safe]       No error signature found → ' OR 1=1 --

══════════════════════════════════════════════
  SCAN REPORT
══════════════════════════════════════════════
  Target : http://testsite.com/page?id=1
  Time   : 2025-05-04 17:00:00
  Total  : 2 vulnerability(s) found
══════════════════════════════════════════════

[+] Report saved → reports/scan_20250504_170000.json
```

---

## ⚙️ How It Works

```
URL Input
    │
    ▼
Parse Parameters ──► For each parameter:
                          │
                    ┌─────┴──────┐
                    ▼            ▼
               XSS Check    SQLi Check
               (reflection  (error sig
                analysis)    matching)
                    │            │
                    └─────┬──────┘
                          ▼
                   JSON Report Output
```

1. **Parse** — Extract all query parameters from the target URL
2. **Inject** — Replace each parameter value with payloads from the payload files
3. **XSS Check** — If the payload appears reflected in the response body → flag as vulnerable
4. **SQLi Check** — Scan response for known DB error strings (MySQL, PostgreSQL, MSSQL, SQLite, Oracle)
5. **Report** — Print results to terminal; save as timestamped JSON if `--report` flag used

---

## 🛡 Validated With

This tool's findings were manually validated using **Burp Suite Repeater** to confirm vulnerability behavior and eliminate false positives before reporting.

---

## ⚠️ Legal Disclaimer

This tool is intended for **educational purposes and authorized security testing only**.
Do not use against systems you do not own or have **explicit written permission** to test.
Unauthorized use is illegal and unethical. The author assumes no liability for misuse.

---

<div align="center">

**Author: [Amir Mohammad Marwi](https://amirmohammadmarwi.vercel.app)**

[![Portfolio](https://img.shields.io/badge/Portfolio-amirmohammadmarwi.vercel.app-E8FF47?style=flat-square)](https://amirmohammadmarwi.vercel.app)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-amir--mohammad--marwi-0A66C2?style=flat-square&logo=linkedin)](https://linkedin.com/in/amir-mohammad-marwi)
[![GitHub](https://img.shields.io/badge/GitHub-Amirmuhammadmarvi-181717?style=flat-square&logo=github)](https://github.com/Amirmuhammadmarvi)

</div>
