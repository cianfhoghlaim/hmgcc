# Códeolas (`hmgcc-codeolas`) — Upstream UKIC, AI & Infrastructure Source Tracker

`hmgcc_platform.codeolas` validates and tracks every upstream repository, documentation feed, and local research corpus referenced by the HMGCC Co-Creation Sovereign Assurance Platform.

## Catalog Files (`packages/codeolas/catalog/`)

- [`hmgcc_cocreation.yaml`](./catalog/hmgcc_cocreation.yaml) — Official UKIC / GCHQ / MI6 / NCSC open-source repositories (`Bailo`, `Gaffer`, `Stroom`, `CyberChef`, `ic-ui-kit`, `ic-design-system`, `Device-Security-Guidance-Configuration-Packs`, `dicos.rs`), HMGCC Co-Creation & UKRI/STFC TRL 1–9 portals, and local vault descriptors.
- [`software_stack.yaml`](./catalog/software_stack.yaml) — Core AI, `gVirtualXRay` Beer-Lambert physics, DuckLake, LanceDB, CocoIndex 1.4, BAML, Dagster, Unsloth Gemma 4, Marimo, Hono, and Antithesis Bombadil upstream repositories.
- [`iac_stacks.yaml`](./catalog/iac_stacks.yaml) — Bonneagar sovereign enclave infrastructure components (`Komodo`, `Newt`, `Garage S3`, `Pocket ID`, `Lakekeeper`, `Traefik`).
- [`policing_security.yaml`](./catalog/policing_security.yaml) — HMGCC & Dstl GOV.UK Atom feeds, NCSC advisories, and UK/Irish public-safety feeds.
- [`deep_research.yaml`](./catalog/deep_research.yaml) — In-tree adjacent research guides and air-gapped `stedding/deep_research` vault descriptor (`private: true`).

## CLI Usage

```bash
uv run --no-sync python -m hmgcc_platform.codeolas validate
uv run --no-sync python -m hmgcc_platform.codeolas list --domain policing_security
```
