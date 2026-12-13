# Awesome Free Cloud

A verified list of free VPS, cloud servers, and dev environments — with the card requirement, limits, and last-checked date for every offer. No "free forever, no signup" traps.

Maintained by [Hana Seami](https://github.com/hanaseami), engineer, Singapore. Last checked: **2026-12-13**.

## Free VPS / cloud servers

| Site | Offer | Card? | Conditions / limits |
|---|---|---|---|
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
|---|---|---|
| GitHub Codespaces | 120 core-hours/month + 15 GB storage on free personal accounts | About 60 hours/month on a 2-core machine |
| CodeSandbox | About 40 VM-credit hours/month | VMs hibernate; no dedicated public IP |
| Google Colab | Free T4 GPU, up to ~12 hours per runtime | Disk wiped on recycle |
| Hugging Face | Free models and Spaces | Good for demos |
| [Free-Hosting.org](https://free-hosting.org) | Shared web hosting: 5 GB disk, unlimited bandwidth, 50,000 hits/day, PHP 8.2, MySQL, free SSL, free subdomain | No card. Not a VPS: no root/SSH/custom ports, no email accounts; fair-use suspension; inactive accounts may be suspended |
| Cloudflare Workers / Pages | Free tier hosting | Not a VPS |

## Checker

Check whether the listed sites are still reachable:

```bash
python3 check_sites.py
```

Sample output:

```text
OK    DartNode Open Source        https://dartnode.com/open-source
OK    Simafri                    https://www.simafri.com
...
```

## Contributing

Found a free offer that is missing, or one that died? Open an issue or a pull request with the offer, card requirement, limits, and the date you checked it. Offers are re-checked weekly; dead ones are removed.

## License

MIT
