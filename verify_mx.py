#!/usr/bin/env python3
"""Lightweight live DNS MX verifier & mail provider tagger (Google Workspace / M365 / Proofpoint)."""
import csv
import sys
import dns.resolver


def check_mx(domain: str) -> tuple[bool, str]:
    domain = domain.strip().lower().replace("https://", "").replace("http://", "").split("/")[0]
    if not domain:
        return False, "Invalid"
    try:
        answers = dns.resolver.resolve(domain, "MX", lifetime=4.0)
        hosts = [str(r.exchange).lower() for r in answers]
        joined = " ".join(hosts)
        if "google" in joined or "gmail" in joined or "aspmx" in joined:
            return True, "Google Workspace"
        if "outlook" in joined or "protection.outlook" in joined or "microsoft" in joined:
            return True, "Microsoft 365"
        if "pphosted" in joined or "proofpoint" in joined:
            return True, "Proofpoint"
        if "mimecast" in joined:
            return True, "Mimecast"
        if "zoho" in joined:
            return True, "Zoho Mail"
        return True, "Custom MX"
    except Exception:
        return False, "No MX"


def main() -> None:
    if len(sys.argv) < 2:
        print("Usage: python3 verify_mx.py <csv_file_or_domain>")
        sys.exit(1)

    target = sys.argv[1]
    if target.endswith(".csv"):
        with open(target, "r", encoding="utf-8-sig") as f:
            reader = csv.DictReader(f)
            for i, row in enumerate(reader):
                dom = row.get("Domain") or row.get("domain") or ""
                ok, provider = check_mx(dom)
                print(f"{dom:24s} | MX={str(ok):5s} | {provider}")
                if i >= 24:
                    break
    else:
        ok, provider = check_mx(target)
        print(f"{target:24s} | MX={str(ok):5s} | {provider}")


if __name__ == "__main__":
    main()
