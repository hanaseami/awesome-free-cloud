# Awesome Free Cloud

> A verified list of free VPS, cloud servers, and dev environments — with the card requirement, limits, and last-checked date for every offer. No "free forever, no signup" traps.

Maintained by [Hana Seami](https://github.com/hanaseami), an engineer in Singapore.

**Offer details last checked:** 2026-12-13

Free offers change, fill up, and disappear. Treat the date above as part of the data: an old entry is a lead to re-check, not a promise.

## Contents

- [How to read this list](#how-to-read-this-list)
- [Quick picks](#quick-picks)
- [Free VPS / cloud servers](#free-vps--cloud-servers)
- [Free compute / dev environments](#free-compute--dev-environments-not-a-247-node)
- [Before you sign up](#before-you-sign-up)
- [Checker](#checker)
- [Contributing](#contributing)
- [Related](#related)
- [License](#license)

## How to read this list

- **Card?** says whether a payment card is needed to get started. `No (application)` means no card, but you must apply and be accepted. `Check` means the requirement was not confirmed at the last check — verify it before you invest time in signup. `Varies` means it depends on the plan or region.
- **Conditions / limits** is where the catch lives: eligibility rules, idle reclamation, tiny egress allowances, trial periods, and similar fine print.
- A **trial** is not a free tier. Trials are labelled as trials in the table and will normally convert to paid plans.
- "Free" here means the offer itself costs nothing while its conditions hold. It does not mean unlimited, permanent, or suitable for production.

## Quick picks

- **No card, and you maintain an open-source project:** [DartNode Open Source](https://dartnode.com/open-source) or [Simafri VPS for Open Source](https://www.simafri.com/en/free-vps-for-open-source-projects/) — both are application-based and conditional, so read the eligibility rules first.
- **No card, and you are a student:** Azure for Students, if you have a university student email.
- **A long-term free server and you have a physical card:** Oracle Cloud Always Free — but expect capacity limits and possible idle reclamation.
- **A dev environment rather than a server:** GitHub Codespaces for coding, Google Colab for short GPU sessions, Hugging Face Spaces for demos.
- **Simple web hosting without a VPS:** [Free-Hosting.org](https://free-hosting.org) or Cloudflare Workers / Pages, within their stated limits.

## Free VPS / cloud servers

| Site | Offer | Card? | Conditions / limits |
| --- | --- | --- | --- |
| [DartNode Open Source](https://dartnode.com/open-source) | Free KVM VPS 1 vCPU / 1 GB / 10 GB, IPv4+IPv6, Houston | No | Public GitHub repo with 1,000+ stars, at least 90 days old; keep their logo/code in your README |
| [Simafri VPS for Open Source](https://www.simafri.com/en/free-vps-for-open-source-projects/) | Managed VPS 2 vCPU / 4 GB / 50 GB, monitoring, updates, nightly backups | No (application) | Recognized open-source license, active project, real server need, named maintainer, no commercial offer on the server; limited stock |
| Oracle Cloud Always Free | ARM A1 up to 2 OCPU / 12 GB + 2 small AMD VMs, 200 GB storage | Yes, physical card | Permanent free tier; idle instances can be reclaimed; capacity often unavailable |
| Google Cloud Free Tier | e2-micro 1 GB, 30 GB disk, 3 US regions | Yes | Only 1 GB/month free egress |
| AWS Free Tier / Free plan | t3.micro 750 hr/month for 12 months, or up to $200 credits / 6 months | Yes | Setup stops at payment method without a card |
| Azure for Students | $100 credit, 12 months | No | University student email required |
| Kamatera | 30-day free trial | Varies | Trial only, then paid |
| AccuWebHosting Windows VPS | 30-day trial | No | Manual ID check |
| FreeVPS.org | 1 core fair-share, 1 GB RAM, 20 GB disk, 250 GB bandwidth | Check | Community offer; verify current rules |
| EUserv | Free IPv6-only VPS | Check | IPv6 only — limited use |

## Free compute / dev environments (not a 24/7 node)

| Site | Offer | Notes |
| --- | --- | --- |
| GitHub Codespaces | 120 core-hours/month + 15 GB storage on free personal accounts | About 60 hours/month on a 2-core machine |
| CodeSandbox | About 40 VM-credit hours/month | VMs hibernate; no dedicated public IP |
| Google Colab | Free T4 GPU, up to ~12 hours per runtime | Disk wiped on recycle |
| Hugging Face | Free models and Spaces | Good for demos |
| [Free-Hosting.org](https://free-hosting.org) | Shared web hosting: 5 GB disk, unlimited bandwidth, 50,000 hits/day, PHP 8.2, MySQL, free SSL, free subdomain | No card. Not a VPS: no root/SSH/custom ports, no email accounts; fair-use suspension; inactive accounts may be suspended |
| Cloudflare Workers / Pages | Free tier hosting | Not a VPS |

## Before you sign up

1. **Check the current terms on the provider's own page.** Quotas, regions, and eligibility change without notice, and this list is only as fresh as its last-checked date.
2. **Watch the egress and idle rules.** A free instance with 1 GB/month of free egress, or one that is reclaimed when idle, suits some workloads and ruins others.
3. **Set billing alerts wherever a card is attached**, and note when trials and credits expire so a free experiment does not become a surprise bill.
4. **Keep backups outside the free tier.** Free capacity can be reclaimed, suspended for inactivity, or discontinued; do not keep the only copy of anything important on it.
5. **Respect fair-use rules.** Community and shared offers in particular can suspend accounts that treat a free plan like a paid one.

## Checker

`check_sites.py` checks whether the listed provider sites are still reachable. It uses only the Python standard library:

```bash
python3 check_sites.py
```

Sample output:

```text
OK    DartNode Open Source  https://dartnode.com/open-source (200)
OK    Simafri               https://www.simafri.com (200)
...
16/16 sites reachable
```

The script exits with a non-zero status if any site is unreachable, so it can be used in CI or a cron job. A reachable site only proves the page loads — it does not prove the offer, limits, or card requirement are unchanged. Re-read the offer page before updating the last-checked date.

## Contributing

Found a free offer that is missing, or one that died? Open an issue or a pull request with:

- the provider and a link to the official offer page,
- the offer itself (CPU, RAM, disk, bandwidth, duration),
- whether a card is required, and any other eligibility conditions,
- the limits or catches you found in the fine print, and
- the date you checked it.

Corrections to existing rows are just as welcome as new offers. Please do not add referral links.

## Related

- [interesting-projects](https://github.com/hanaseami/interesting-projects) — curated open-source automation and chat-bridging tools for QQ, WeChat, and other messaging platforms, many of them small enough to run on the free servers listed here.

## License

[MIT](LICENSE)
