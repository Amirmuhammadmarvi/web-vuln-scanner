# Web Vulnerability Scanner

A lightweight, modular Python-based tool for detecting common web vulnerabilities — specifically XSS (Cross-Site Scripting) and SQL Injection — by injecting payloads into URL parameters and analyzing HTTP responses.

Built as part of a cybersecurity portfolio to demonstrate practical security tooling, clean code design, and real-world attack simulation.

---

## Features

- Detects **XSS** via payload reflection analysis
- Detects **SQL Injection** via database error signature matching
- Loads payloads from external `.txt` files (easily extensible)
- Saves structured **JSON reports** with timestamps
- Clean CLI interface with `argparse`
- Modular codebase — easy to extend with new vulnerability types

---

## Project Structure

```
web-vuln-scanner/
├── cli.py            # Entry point — argument parsing and orchestration
├── scanner.py        # Core scanning logic (XSS + SQLi detection)
├── reporter.py       # Terminal output and JSON report generation
├── utils.py          # HTTP requests and payload loading utilities
├── payloads/
│   ├── xss.txt       # XSS payload list
│   └── sqli.txt      # SQL Injection payload list
├── reports/          # Auto-generated scan reports (gitignored)
├── requirements.txt
└── README.md
```

---

## Installation

```bash
git clone https://github.com/amirmuhammadmarvi/web-vuln-scanner.git
cd web-vuln-scanner
pip install -r requirements.txt
```

---

## Usage

Basic scan:

```bash
python3 cli.py --url "http://example.com/page?id=1"
```

Save report to file:

```bash
python3 cli.py --url "http://example.com/page?id=1" --report
```

Custom payload files:

```bash
python3 cli.py --url "http://example.com/page?id=1" \
  --xss-payloads payloads/xss.txt \
  --sqli-payloads payloads/sqli.txt \
  --report
```

---

## How It Works

1. **Payload Injection** — Each query parameter in the target URL is replaced with a payload
2. **XSS Detection** — If the payload is reflected in the response body, the parameter is flagged as vulnerable
3. **SQLi Detection** — The response body is checked against known database error signatures (MySQL, PostgreSQL, SQLite, MSSQL, Oracle)
4. **Reporting** — Results are printed to the terminal and optionally saved as a timestamped JSON file

---

## Example Output

```
╔══════════════════════════════════════╗
║       Web Vulnerability Scanner      ║
║       For Educational Use Only       ║
╚══════════════════════════════════════╝

[*] Target: http://example.com/page?id=1

[*] Starting XSS scan...
[+] Loaded 8 payloads from payloads/xss.txt
  [VULNERABLE] XSS detected with payload: <script>alert('XSS')</script>
  [safe] XSS payload not reflected: <img src=x onerror=alert('XSS')>

[*] Starting SQLi scan...
[+] Loaded 22 payloads from payloads/sqli.txt
  [VULNERABLE] SQLi detected | signature: 'you have an error in your sql syntax'

============================================================
  SCAN REPORT
============================================================
  Target : http://example.com/page?id=1
  Time   : 2026-05-04 17:00:00
  Total  : 2 vulnerability(s) found
============================================================
```

---

## Legal Disclaimer

This tool is intended for **educational purposes and authorized testing only**.  
Do not use it against systems you do not own or have explicit permission to test.  
Unauthorized use is illegal and unethical.

---

## Author

**Amir Mohammad Marwi**  
Network and Security Engineer | [GitHub](https://github.com/amirmuhammadmarvi) | [LinkedIn](https://linkedin.com/in/amir-mohammad-marwi)
