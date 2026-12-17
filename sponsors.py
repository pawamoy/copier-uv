"""Collect and update the project sponsors.

Run the sponsor collector with `GITHUB_TOKEN` set in your environment:

```bash
.venv/bin/python sponsors.py
```

The GitHub token must have permission to read your private sponsorships and lifetime donation totals.

The collector writes `sponsors.md`, which the project README template includes. It lists current sponsors first, with premium sections based on their current amounts, followed by **Past sponsors**. Within each section sponsors are sorted by combined lifetime donations.

Active recurring sponsors remain current. A one-time donor remains current for one calendar month plus one day after their latest payment. Month-end dates use the last valid day of the following month before adding the extra day. Repeat payments renew this period.

thanks.dev provides payment months without exact dates. The collector uses each month's last day as its payment date to avoid expiring donors early. Set `THANKS_DEV_ACCOUNTS` to a comma-separated list of recipient accounts. The default is `gh/pawamoy,gh/mkdocstrings`.

Matching GitHub identities are combined across platforms. Existing logo overrides in `sponsors-logo.json` remain supported. Public sponsors without avatars appear as text.

Totals use USD. GitHub provides lifetime totals; thanks.dev provides monthly payment amounts. When a GitHub lifetime total is unavailable, the stdout report labels the total as unknown or incomplete, and sorting uses the amounts available. The report includes private sponsor identities and amounts. Donation amounts are not displayed in `sponsors.md`.

If `gh_sponsors.csv` exists, the collector uses its processed transaction amounts for GitHub totals, replacing overlapping API totals. Use `--github-transactions PATH` for a different export. Export all transaction history from the GitHub Sponsors dashboard and refresh the file to include later payments; the report shows its latest transaction date. Settled transactions and credit balance adjustments are included, including negative adjustments; chargebacks are excluded. The export contains private data and should not be committed.

To preview one platform, select it explicitly and use a separate output file:

```bash
.venv/bin/python sponsors.py --platforms thanks.dev --output /tmp/thanks-sponsors.md
```

The default command requires a GitHub token. API errors also stop collection before the output changes.
"""

from __future__ import annotations

import argparse
import calendar
import csv
import json
import os
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from decimal import Decimal
from html import escape
from pathlib import Path
from urllib.parse import urlparse

import httpx


LOGO_DATA = json.loads(Path(__file__).with_name("sponsors-logo.json").read_text(encoding="utf8"))

GITHUB_TOTALS_QUERY = """
query($cursor: String) {
    viewer {
        lifetimeReceivedSponsorshipValues(first: 100, after: $cursor) {
            pageInfo { hasNextPage endCursor }
            nodes {
                amountInCents
                sponsor {
                    ... on Actor { login avatarUrl url }
                    sponsorshipForViewerAsSponsorable(activeOnly: false) {
                        isActive isOneTimePayment privacyLevel createdAt tierSelectedAt
                        tier { monthlyPriceInCents }
                    }
                }
            }
        }
    }
}
"""

GITHUB_PAYMENTS_QUERY = """
query($cursor: String) {
    viewer {
        sponsorsActivities(first: 100, after: $cursor, period: ALL, includePrivate: true) {
            pageInfo { hasNextPage endCursor }
            nodes {
                action timestamp currentPrivacyLevel
                sponsor { ... on Actor { login avatarUrl url } }
                sponsorsTier { isOneTime monthlyPriceInCents }
            }
        }
    }
}
"""

GITHUB_SPONSORSHIPS_QUERY = """
query($cursor: String) {
    viewer {
        sponsorshipsAsMaintainer(first: 100, after: $cursor, activeOnly: false, includePrivate: true) {
            pageInfo { hasNextPage endCursor }
            nodes {
                isActive isOneTimePayment privacyLevel createdAt tierSelectedAt
                tier { monthlyPriceInCents }
                sponsorEntity { ... on Actor { login avatarUrl url } }
            }
        }
    }
}
"""


@dataclass
class Sponsor:
    identity: str
    name: str
    url: str | None = None
    image: str | None = None
    total: Decimal = Decimal(0)
    current: bool = False
    private: bool = False
    current_amount: Decimal = Decimal(0)
    total_incomplete: bool = False


def parse_datetime(value: str) -> datetime:
    return datetime.fromisoformat(value.replace("Z", "+00:00")).astimezone(timezone.utc)


def one_time_expires(paid_at: datetime) -> datetime:
    year = paid_at.year + (paid_at.month == 12)
    month = paid_at.month % 12 + 1
    day = min(paid_at.day, calendar.monthrange(year, month)[1])
    return paid_at.replace(year=year, month=month, day=day)


def recent_payment(paid_at: datetime, now: datetime) -> bool:
    return paid_at <= now < one_time_expires(paid_at)


def github_pages(client: httpx.Client, query: str, connection: str, **variables):
    variables = {"cursor": None, **variables}
    while True:
        response = client.post("https://api.github.com/graphql", json={"query": query, "variables": variables})
        response.raise_for_status()
        data = response.json()
        if data.get("errors"):
            raise RuntimeError(f"GitHub GraphQL request failed: {data['errors']}")
        page = data["data"]["viewer"][connection]
        # GitHub connections can contain null entries for unavailable records.
        yield from (node for node in page["nodes"] if node is not None)
        if not page["pageInfo"]["hasNextPage"]:
            break
        variables["cursor"] = page["pageInfo"]["endCursor"]


def github_sponsors(client: httpx.Client, now: datetime) -> list[Sponsor]:
    sponsors = {}
    for item in github_pages(client, GITHUB_TOTALS_QUERY, "lifetimeReceivedSponsorshipValues"):
        account = item["sponsor"]
        if account is None:
            continue
        sponsorship = account.get("sponsorshipForViewerAsSponsorable") or {}
        current = bool(sponsorship.get("isActive") and not sponsorship.get("isOneTimePayment"))
        if sponsorship.get("isOneTimePayment"):
            paid_at = sponsorship.get("tierSelectedAt") or sponsorship["createdAt"]
            current = recent_payment(parse_datetime(paid_at), now)
        identity = f"gh/{account['login'].casefold()}"
        sponsors[identity] = Sponsor(
            identity=identity,
            name=account["login"],
            url=account["url"],
            image=account["avatarUrl"],
            total=Decimal(item["amountInCents"]) / 100,
            current=current,
            private=sponsorship.get("privacyLevel") != "PUBLIC",
            current_amount=Decimal((sponsorship.get("tier") or {}).get("monthlyPriceInCents", 0)) / 100 if current else Decimal(0),
        )

    for sponsorship in github_pages(client, GITHUB_SPONSORSHIPS_QUERY, "sponsorshipsAsMaintainer"):
        account = sponsorship["sponsorEntity"]
        if not account:
            continue
        identity = f"gh/{account['login'].casefold()}"
        current = bool(sponsorship["isActive"] and not sponsorship["isOneTimePayment"])
        if sponsorship["isOneTimePayment"]:
            paid_at = sponsorship.get("tierSelectedAt") or sponsorship["createdAt"]
            current = recent_payment(parse_datetime(paid_at), now)
        if identity not in sponsors:
            sponsors[identity] = Sponsor(identity=identity, name=account["login"], url=account["url"], image=account["avatarUrl"], private=True, total_incomplete=True)
        sponsors[identity].current |= current
        if current:
            amount = Decimal((sponsorship.get("tier") or {}).get("monthlyPriceInCents", 0)) / 100
            sponsors[identity].current_amount = max(sponsors[identity].current_amount, amount)
        if sponsorship["privacyLevel"] == "PUBLIC":
            sponsors[identity].private = False

    for item in github_pages(client, GITHUB_PAYMENTS_QUERY, "sponsorsActivities"):
        if not item.get("sponsor") or not item.get("timestamp"):
            continue
        identity = f"gh/{item['sponsor']['login'].casefold()}"
        if identity not in sponsors:
            account = item["sponsor"]
            sponsors[identity] = Sponsor(identity=identity, name=account["login"], url=account.get("url"), image=account.get("avatarUrl"), private=item.get("currentPrivacyLevel") != "PUBLIC", total_incomplete=True)
        tier = item.get("sponsorsTier")
        if item.get("action", "NEW_SPONSORSHIP") == "NEW_SPONSORSHIP" and tier and tier["isOneTime"] and recent_payment(parse_datetime(item["timestamp"]), now):
            sponsors[identity].current = True
            amount = Decimal(tier.get("monthlyPriceInCents", 0)) / 100
            sponsors[identity].current_amount = max(sponsors[identity].current_amount, amount)

    return list(sponsors.values())


def apply_github_transactions(sponsors: list[Sponsor], path: Path, now: datetime) -> tuple[list[Sponsor], str | None]:
    by_identity = {sponsor.identity: sponsor for sponsor in sponsors}
    totals = {}
    latest = None
    with path.open(encoding="utf-8-sig", newline="") as file:
        for row in csv.DictReader(file):
            status = row["Status"].strip().casefold()
            if status == "charged_back":
                continue
            if status not in {"settled", "credit_balance_adjusted", ""}:
                raise ValueError(f"Unsupported GitHub transaction status: {status!r}")
            login = row["Sponsor Handle"].strip()
            if not login:
                raise ValueError("GitHub transaction has no sponsor handle")
            identity = f"gh/{login.casefold()}"
            amount = Decimal(row["Processed Amount"].strip().removeprefix("$").replace(",", ""))
            totals[identity] = totals.get(identity, Decimal(0)) + amount
            timestamp = parse_datetime(row["Transaction Date"])
            latest = max(latest, timestamp) if latest else timestamp
            if identity not in by_identity:
                by_identity[identity] = Sponsor(identity=identity, name=login, url=f"https://github.com/{login}", image=f"https://github.com/{login}.png", private=row["Is Public?"].strip().casefold() != "true")
            if "one time" in row["Tier Name"].casefold() and amount > 0 and recent_payment(timestamp, now):
                by_identity[identity].current = True
                by_identity[identity].current_amount = max(by_identity[identity].current_amount, amount)
    for identity, total in totals.items():
        by_identity[identity].total = total
        by_identity[identity].total_incomplete = False
    return list(by_identity.values()), latest.isoformat() if latest else None


def thanks_sponsors(client: httpx.Client, accounts: list[str], now: datetime) -> list[Sponsor]:
    sponsors = []
    for account in dict.fromkeys(accounts):
        response = client.get(f"https://api.thanks.dev/v1/entity/{account}/donors")
        response.raise_for_status()
        for identity, donor in response.json()["donors"].items():
            sponsor = Sponsor(
                identity=identity.casefold(),
                name=donor["login"],
                url=f"https://thanks.dev/u/{identity}",
                image=donor.get("avatar"),
            )
            if identity.startswith("gh/"):
                sponsor.url = f"https://github.com/{donor['login']}"
                sponsor.image = sponsor.image or f"https://github.com/{donor['login']}.png"
            recent_amounts = {}
            for payment in donor["payments"]:
                amount = Decimal(payment["amount"])
                if amount <= 0:
                    continue
                year, month = map(int, payment["month"].split("-"))
                month_start = datetime(year, month, 1, tzinfo=timezone.utc)
                if month_start > now:
                    continue
                sponsor.total += amount
                # The public API has no payment day; use month-end to avoid expiring donors early.
                paid_at = month_start.replace(day=calendar.monthrange(year, month)[1])
                sponsor.current |= month_start <= now < one_time_expires(paid_at) + timedelta(days=1)
                if month_start <= now < one_time_expires(paid_at) + timedelta(days=1):
                    recent_amounts[month_start] = recent_amounts.get(month_start, Decimal(0)) + amount
            if recent_amounts:
                sponsor.current_amount = recent_amounts[max(recent_amounts)]
            if sponsor.total:
                sponsors.append(sponsor)
    return sponsors


def merge_sponsors(sponsors: list[Sponsor]) -> list[Sponsor]:
    merged = {}
    for sponsor in sponsors:
        identity = sponsor.identity.casefold()
        if identity not in merged:
            merged[identity] = Sponsor(**vars(sponsor))
            continue
        existing = merged[identity]
        existing.total += sponsor.total
        existing.total_incomplete |= sponsor.total_incomplete
        existing.current_amount += sponsor.current_amount
        existing.current |= sponsor.current
        # A public donation allows the profile to be acknowledged without revealing private amounts.
        if existing.private and not sponsor.private:
            existing.name, existing.url, existing.image = sponsor.name, sponsor.url, sponsor.image
        existing.private &= sponsor.private
        existing.url = existing.url or sponsor.url
        existing.image = existing.image or sponsor.image
    return list(merged.values())


def html(sponsor: Sponsor, *, premium: bool = False) -> str:
    logo = next((data for name, data in LOGO_DATA.items() if name.casefold() == sponsor.name.casefold()), None) if premium else None
    name = escape(logo["name"] if logo else sponsor.name)
    url = logo["url"] if logo else sponsor.url
    image = logo["logo"] if logo else sponsor.image
    height = logo["height"] if logo else 32
    style = "" if logo else "border-radius: 100%;"
    if not image:
        content = name
    elif isinstance(image, str):
        content = f'<img alt="{name}" src="{escape(image, quote=True)}" style="height: {height}px; {style}">'
    else:
        light, dark = (escape(src, quote=True) for src in image)
        content = (
            f'<picture><source media="(prefers-color-scheme: light)" srcset="{light}">'
            f'<source media="(prefers-color-scheme: dark)" srcset="{dark}">'
            f'<img alt="{name}" src="{light}" style="height: {height}px; {style}"></picture>'
        )
    if url and urlparse(url).scheme in {"http", "https"}:
        return f'<a href="{escape(url, quote=True)}">{content}</a>'
    return content


def sponsor_order(sponsor: Sponsor) -> tuple:
    tier = next((threshold for threshold in (1000, 500, 200, 100) if sponsor.current_amount >= threshold), 0) if sponsor.current else 0
    return (not sponsor.current, -tier, -sponsor.total, sponsor.identity.casefold())


def render_sponsors(sponsors: list[Sponsor]) -> str:
    sponsors = sorted(merge_sponsors(sponsors), key=sponsor_order)
    lines = []
    for current in (True, False):
        group = [sponsor for sponsor in sponsors if sponsor.current == current]
        if not group:
            continue
        if not current:
            lines.append("### Past sponsors\n")
        group_id = "sponsors" if current else "past-sponsors"
        lines.append(f'<div id="{group_id}" style="text-align: center;">')
        private = 0
        visible = []
        for sponsor in group:
            if sponsor.private and not any(name.casefold() == sponsor.name.casefold() for name in LOGO_DATA):
                private += 1
            else:
                visible.append(sponsor)
        if current:
            tiers = ((1000, "Platinum"), (500, "Gold"), (200, "Silver"), (100, "Bronze"))
            premium = []
            remaining = visible
            for threshold, name in tiers:
                members = [sponsor for sponsor in remaining if sponsor.current_amount >= threshold]
                remaining = [sponsor for sponsor in remaining if sponsor.current_amount < threshold]
                premium.append((name, members))
            if any(members for _, members in premium):
                lines.append('<div id="premium-sponsors">')
                for name, members in premium:
                    if members:
                        lines.append(f'<div id="{name.lower()}-sponsors"><b>{name} sponsors</b><p>')
                        lines.extend(html(sponsor, premium=True) + "<br>" for sponsor in members)
                        lines.append("</p><hr></div>")
                lines.append("</div>")
            visible = remaining
        lines.append("<p>")
        lines.extend(html(sponsor) for sponsor in visible)
        lines.append("</p></div>\n")
        if private:
            lines.append(f"And {private} more private sponsor{'s' if private > 1 else ''}.\n")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Collect current and past sponsors, sorted by lifetime donations.")
    parser.add_argument("--platforms", nargs="+", choices=("github", "thanks.dev"), default=["github", "thanks.dev"])
    parser.add_argument("--output", type=Path, default=Path("sponsors.md"))
    parser.add_argument("--github-transactions", type=Path, default=Path("gh_sponsors.csv"), help="GitHub Sponsors transaction export (used if the file exists).")
    args = parser.parse_args()
    now = datetime.now(timezone.utc)
    sponsors = []
    github_token = os.getenv("GITHUB_TOKEN")
    if "github" in args.platforms and not github_token:
        parser.error("Set GITHUB_TOKEN to collect github sponsors, or select --platforms explicitly.")
    if "github" in args.platforms:
        with httpx.Client(headers={"Authorization": f"Bearer {github_token}"}, timeout=30) as client:
            sponsors.extend(github_sponsors(client, now))
        if args.github_transactions.exists():
            sponsors, latest = apply_github_transactions(sponsors, args.github_transactions, now)
            print(f"GitHub transaction export: {args.github_transactions} (latest recorded transaction: {latest or 'none'}). Totals exclude transactions not in this export.")
    accounts = [account.strip() for account in os.getenv("THANKS_DEV_ACCOUNTS", "gh/pawamoy,gh/mkdocstrings").split(",") if account.strip()]
    if "thanks.dev" in args.platforms and accounts:
        with httpx.Client(timeout=30) as client:
            sponsors.extend(thanks_sponsors(client, accounts, now))
    sponsors = sorted(merge_sponsors(sponsors), key=sponsor_order)
    args.output.write_text(render_sponsors(sponsors), encoding="utf8")
    for sponsor in sorted(sponsors, key=lambda sponsor: (-sponsor.total, sponsor.identity.casefold())):
        status = "current" if sponsor.current else "past"
        if sponsor.total_incomplete:
            total = f"at least ${sponsor.total}; GitHub total unavailable" if sponsor.total else "unknown; GitHub total unavailable"
        else:
            total = f"${sponsor.total}"
        print(f"{sponsor.identity}: total {total} ({status}, current amount ${sponsor.current_amount})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
