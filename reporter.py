import json
import os
from datetime import datetime


def print_summary(findings: list[dict], target: str) -> None:
    """Print a clean summary of findings to the terminal."""
    print("\n" + "=" * 60)
    print("  SCAN REPORT")
    print("=" * 60)
    print(f"  Target : {target}")
    print(f"  Time   : {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"  Total  : {len(findings)} vulnerability(s) found")
    print("=" * 60)

    if not findings:
        print("\n  [✓] No vulnerabilities detected.")
    else:
        for i, finding in enumerate(findings, 1):
            print(f"\n  [{i}] Type       : {finding['type']}")
            print(f"      URL        : {finding['url']}")
            print(f"      Payload    : {finding['payload']}")
            print(f"      Status     : {finding['status_code']}")
            if "signature" in finding:
                print(f"      Signature  : {finding['signature']}")

    print("\n" + "=" * 60)


def save_report(findings: list[dict], target: str, output_dir: str = "reports") -> None:
    """Save findings to a JSON report file in the reports directory."""
    os.makedirs(output_dir, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = os.path.join(output_dir, f"scan_{timestamp}.json")

    report = {
        "target": target,
        "scan_time": datetime.now().isoformat(),
        "total_findings": len(findings),
        "findings": findings
    }

    with open(filename, "w") as f:
        json.dump(report, f, indent=4)

    print(f"\n  [+] Report saved to: {filename}")
