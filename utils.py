import requests
import sys

HEADERS = {
    "User-Agent": "WebVulnScanner/1.0 (Educational Use Only)"
}

def load_payloads(filepath: str) -> list[str]:
    """Load payloads from a text file, one per line."""
    try:
        with open(filepath, "r") as f:
            payloads = [line.strip() for line in f if line.strip()]
        print(f"[+] Loaded {len(payloads)} payloads from {filepath}")
        return payloads
    except FileNotFoundError:
        print(f"[!] Payload file not found: {filepath}")
        sys.exit(1)

def send_request(url: str, params: dict = None, timeout: int = 10) -> requests.Response | None:
    """Send a GET request and return the response, or None on failure."""
    try:
        response = requests.get(url, params=params, headers=HEADERS, timeout=timeout)
        return response
    except requests.exceptions.ConnectionError:
        print(f"[!] Connection error: could not reach {url}")
        return None
    except requests.exceptions.Timeout:
        print(f"[!] Request timed out: {url}")
        return None
    except requests.exceptions.RequestException as e:
        print(f"[!] Request failed: {e}")
        return None
