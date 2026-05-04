import argparse
import sys
import scanner
import reporter


def parse_args():
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(
        prog="WebVulnScanner",
        description="A lightweight web vulnerability scanner for XSS and SQL Injection.",
        epilog="Example: python3 cli.py --url 'http://testphp.vulnweb.com/listproducts.php?cat=1' --report"
    )

    parser.add_argument(
        "--url",
        required=True,
        help="Target URL with query parameters (e.g. http://example.com/page?id=1)"
    )
    parser.add_argument(
        "--xss-payloads",
        default="payloads/xss.txt",
        help="Path to XSS payloads file (default: payloads/xss.txt)"
    )
    parser.add_argument(
        "--sqli-payloads",
        default="payloads/sqli.txt",
        help="Path to SQLi payloads file (default: payloads/sqli.txt)"
    )
    parser.add_argument(
        "--report",
        action="store_true",
        help="Save results to a JSON report file in the reports/ directory"
    )

    return parser.parse_args()


def main():
    args = parse_args()

    print("\n╔══════════════════════════════════════╗")
    print("║       Web Vulnerability Scanner      ║")
    print("║       For Educational Use Only       ║")
    print("╚══════════════════════════════════════╝")

    findings = scanner.run_scan(
        url=args.url,
        xss_payloads_file=args.xss_payloads,
        sqli_payloads_file=args.sqli_payloads
    )

    reporter.print_summary(findings, args.url)

    if args.report:
        reporter.save_report(findings, args.url)


if __name__ == "__main__":
    main()
