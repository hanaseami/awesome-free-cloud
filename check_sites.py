#!/usr/bin/env python3
"""Check whether the free-cloud sites in README.md are still reachable.

Usage: python3 check_sites.py
No dependencies. Prints OK/FAIL per site and exits non-zero if any fail.
"""
import sys
import urllib.error
import urllib.request

SITES = [
    ("DartNode Open Source", "https://dartnode.com/open-source"),
    ("Simafri", "https://www.simafri.com"),
    ("Oracle Cloud Free Tier", "https://www.oracle.com/cloud/free/"),
    ("Google Cloud Free Tier", "https://cloud.google.com/free"),
    ("AWS Free Tier", "https://aws.amazon.com/free/"),
    ("Azure for Students", "https://azure.microsoft.com/en-us/free/students/"),
    ("GitHub Codespaces", "https://github.com/features/codespaces"),
    ("CodeSandbox", "https://codesandbox.io"),
    ("Google Colab", "https://colab.research.google.com"),
    ("Hugging Face", "https://huggingface.co"),
    ("Cloudflare Workers", "https://workers.cloudflare.com"),
]


def check(name, url):
    req = urllib.request.Request(url, method="HEAD", headers={"User-Agent": "awesome-free-cloud-checker"})
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            return resp.status < 400
    except urllib.error.HTTPError as e:
        return e.code in (401, 403, 405)  # reachable, bot protection or HEAD not allowed
    except Exception:
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "awesome-free-cloud-checker"})
            with urllib.request.urlopen(req, timeout=15) as resp:
                return resp.status < 400
        except Exception:
            return False


def main():
    failed = 0
    for name, url in SITES:
        ok = check(name, url)
        print(f"{'OK  ' if ok else 'FAIL'}  {name:<28} {url}")
        failed += 0 if ok else 1
    print(f"\n{len(SITES) - failed}/{len(SITES)} reachable")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
