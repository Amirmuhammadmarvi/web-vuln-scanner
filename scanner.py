import utils
from urllib.parse import urlparse, parse_qs, urlencode, urlunparse

def inject_payload(url: str, payload: str) -> str:
    """Inject a payload into every query parameter of the URL."""
    parsed = urlparse(url)
    params = parse_qs(parsed.query)

    if not params:
        return url  # No parameters to inject into

    injected_params = {key: payload for key in params}
    new_query = urlencode(injected_params)
    new_parsed = parsed._replace(query=new_query)
    return urlunparse(new_parsed)


def check_xss(url: str, payloads: list[str]) -> list[dict]:
    """Test URL for XSS vulnerabilities."""
    findings = []

    for payload in payloads:
        injected_url = inject_payload(url, payload)
        response = utils.send_request(injected_url)

        if response is None:
            continue

        if payload in response.text:
            finding = {
                "type": "XSS",
                "url": injected_url,
                "payload": payload,
                "status_code": response.status_code
            }
            findings.append(finding)
            print(f"  [VULNERABLE] XSS detected with payload: {payload}")
        else:
            print(f"  [safe] XSS payload not reflected: {payload[:40]}")

    return findings


def check_sqli(url: str, payloads: list[str]) -> list[dict]:
    """Test URL for SQL Injection vulnerabilities."""
    findings = []

    error_signatures = [
        "you have an error in your sql syntax",
        "warning: mysql",
        "unclosed quotation mark",
        "quoted string not properly terminated",
        "syntax error",
        "pg_query",
        "sqlite3",
        "odbc_exec",
        "microsoft ole db provider for sql server",
        "ora-01756",
    ]

    for payload in payloads:
        injected_url = inject_payload(url, payload)
        response = utils.send_request(injected_url)

        if response is None:
            continue

        body_lower = response.text.lower()
        matched_signature = next(
            (sig for sig in error_signatures if sig in body_lower), None
        )

        if matched_signature:
            finding = {
                "type": "SQLi",
                "url": injected_url,
                "payload": payload,
                "status_code": response.status_code,
                "signature": matched_signature
            }
            findings.append(finding)
            print(f"  [VULNERABLE] SQLi detected | signature: '{matched_signature}' | payload: {payload}")
        else:
            print(f"  [safe] No SQLi signature found for: {payload[:40]}")

    return findings


def run_scan(url: str, xss_payloads_file: str, sqli_payloads_file: str) -> list[dict]:
    """Run full vulnerability scan on the target URL."""
    all_findings = []

    print(f"\n[*] Target: {url}")

    print(f"\n[*] Starting XSS scan...")
    xss_payloads = utils.load_payloads(xss_payloads_file)
    xss_findings = check_xss(url, xss_payloads)
    all_findings.extend(xss_findings)

    print(f"\n[*] Starting SQLi scan...")
    sqli_payloads = utils.load_payloads(sqli_payloads_file)
    sqli_findings = check_sqli(url, sqli_payloads)
    all_findings.extend(sqli_findings)

    return all_findings
