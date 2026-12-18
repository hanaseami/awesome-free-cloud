#!/usr/bin/env python3
"""Check whether the free-cloud sites in README.md are still reachable.

Usage: python3 check_sites.py

No dependencies. Prints OK/FAIL and the HTTP status (or error) per site,
then exits non-zero if any site is unreachable. A reachable site only
proves the page loads; it does not prove the offer is unchanged.
"""

import sys
import urllib.error
import urllib.request

TIMEOUT = 15
USER_AGENT = "awesome-free-cloud-checker"

SITES = [
    ("DartNode Open Source", "https://dartnode.com/open-source"),
    ("Simafri", "https://www.simafri.com"),
    ("Oracle Cloud Free Tier", "https://www.oracle.com/cloud/free/"),
    ("Google Cloud Free Tier", "https://cloud.google.com/free"),
    ("AWS Free Tier", "https://aws.amazon.com/free/"),
    ("Azure for Students", "https://azure.microsoft.com/en-us/free/students/"),
    ("Kamatera", "https://www.kamatera.com/free-trial"),
    ("AccuWebHosting", "https://www.accuwebhosting.com/vps-hosting/windows/free-vps"),
    ("FreeVPS.org", "https://freevps.org"),
    ("EUserv", "https://www.euserv.com/en"),
    ("GitHub Codespaces", "https://github.com/features/codespaces"),
    ("CodeSandbox", "https://codesandbox.io"),
    ("Google Colab", "https://colab.research.google.com"),
    ("Hugging Face", "https://huggingface.co"),
    ("Free-Hosting.org", "https://free-hosting.org"),
    ("Cloudflare Workers", "https://workers.cloudflare.com"),
]


def check(url):
    """Return (reachable, detail) for one URL, trying HEAD then GET."""
    detail = "no response"
    for method in ("HEAD", "GET"):
        request = urllib.request.Request(
            url, method=method, headers={"User-Agent": USER_AGENT}
        )
        try:
            with urllib.request.urlopen(request, timeout=TIMEOUT) as response:
                return response.status < 400, str(response.status)
        except urllib.error.HTTPError as error:
            detail = str(error.code)
            # 401/403/405 still prove the site is up: authentication,
            # bot protection, or HEAD not being allowed.
            if error.code in (401, 403, 405):
                return True, detail
        except Exception as error:  # DNS, TLS, timeout, connection errors
            detail = f"{type(error).__name__}: {error}"
    return False, detail


def main():
    failed = 0
    for name, url in SITES:
        ok, detail = check(url)
        status = "OK" if ok else "FAIL"
        print(f"{status:<6}{name:<28}{url} ({detail})")
        failed += 0 if ok else 1
    print(f"\n{len(SITES) - failed}/{len(SITES)} sites reachable")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
