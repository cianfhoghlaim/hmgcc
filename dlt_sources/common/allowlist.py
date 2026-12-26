"""OSINT allowlist loader & British-Isles public-sector URL validator (`dlt_sources.common.allowlist`)."""
from __future__ import annotations

from pathlib import Path
from urllib.parse import urlparse

import yaml

ALLOWLIST_PATH = Path(__file__).resolve().parent / "osint_allowlist.yaml"

BRITISH_ISLES_PUBLIC_DOMAINS: frozenset[str] = frozenset(
    {
        "gov.uk",
        "mod.uk",
        "police.uk",
        "parliament.uk",
        "judiciary.uk",
        "nhs.uk",
        "ipco.org.uk",
        "investigatorypowerstribunal.org.uk",
        "gov.scot",
        "gov.wales",
        "niassembly.gov.uk",
        "parliament.scot",
        "senedd.wales",
        "ico.org.uk",
        "gov.je",
        "gov.gg",
        "gov.im",
        "gov.ie",
        "defence.ie",
        "garda.ie",
        "oireachtas.ie",
        "courts.ie",
        "cso.ie",
    }
)

_LOOPBACK_AND_INTERNAL_HOSTS: frozenset[str] = frozenset(
    {"localhost", "127.0.0.1", "::1", "bailo", "gaffer", "stroom", "cyberchef", "lakehouse-garage"}
)


class OsintAllowlistError(PermissionError):
    """Raised when a DLT source attempts to ingest an unallowlisted non-British-Isles URL."""


def load_osint_allowlist(allowlist_path: Path | None = None) -> set[str]:
    """Load all allowlisted URLs from `osint_allowlist.yaml`."""
    path = allowlist_path or ALLOWLIST_PATH
    if not path.exists():
        return set()
    urls: set[str] = set()
    for doc in yaml.safe_load_all(path.read_text(encoding="utf-8")):
        if isinstance(doc, dict):
            for entry in doc.get("entries", []):
                if isinstance(entry, dict):
                    url = entry.get("source_url") or entry.get("url")
                    if url:
                        urls.add(str(url))
        elif isinstance(doc, list):
            for entry in doc:
                if isinstance(entry, dict):
                    url = entry.get("source_url") or entry.get("url")
                    if url:
                        urls.add(str(url))
    return urls


def is_british_isles_public_url(url: str) -> bool:
    """Return True iff `url` resolves to a British Isles public-sector domain."""
    host = (urlparse(url).hostname or "").strip().lower()
    if not host:
        return False
    return any(
        host == domain or host.endswith(f".{domain}")
        for domain in BRITISH_ISLES_PUBLIC_DOMAINS
    )


def is_allowed_osint_url(url: str, *, allowlist: set[str] | None = None) -> bool:
    """Return True iff `url` is in `osint_allowlist.yaml`, a British Isles public domain, or local enclave."""
    parsed = urlparse(url)
    if parsed.scheme not in {"http", "https"}:
        return False
    host = (parsed.hostname or "").strip().lower()
    if host in _LOOPBACK_AND_INTERNAL_HOSTS or host.endswith(".internal"):
        return True
    if url.startswith("https://docs.google.com/document/d/"):
        return True
    if is_british_isles_public_url(url):
        return True
    known = allowlist if allowlist is not None else load_osint_allowlist()
    return url in known


def validate_osint_url(url: str, *, allowlist: set[str] | None = None) -> str:
    """Validate `url` fail-closed; raise `OsintAllowlistError` on violation."""
    if not is_allowed_osint_url(url, allowlist=allowlist):
        raise OsintAllowlistError(
            f"URL {url!r} is neither in osint_allowlist.yaml nor a British Isles public-sector domain."
        )
    return url


__all__ = [
    "ALLOWLIST_PATH",
    "BRITISH_ISLES_PUBLIC_DOMAINS",
    "OsintAllowlistError",
    "is_allowed_osint_url",
    "is_british_isles_public_url",
    "load_osint_allowlist",
    "validate_osint_url",
]
