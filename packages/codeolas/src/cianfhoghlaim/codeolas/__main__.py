"""Backward-compatible CLI entrypoint shim forwarding to hmgcc_platform."""
from __future__ import annotations

from hmgcc_platform.codeolas.cli import main

if __name__ == "__main__":
    raise SystemExit(main())
