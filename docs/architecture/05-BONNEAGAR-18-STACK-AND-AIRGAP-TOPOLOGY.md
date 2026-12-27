# 05 — Dual-Mode Bonneagar 18-Stack & Air-Gap Topology

> **Vector Schematic:** [`./assets/04-dual-mode-18stack-topology.svg`](./assets/04-dual-mode-18stack-topology.svg) · **Back to:** [`00-INDEX.md`](./00-INDEX.md)

![Dual-Mode Bonneagar 18-Stack Topology](./assets/04-dual-mode-18stack-topology.svg)

---

## 1. 6-File `GOLD_STANDARD` Stack Anatomy

Every single one of the **18 stacks** under `bonneagar/stacks/<name>/` satisfies the strict 6-file contract validated by `stack-doctor.sh`, `hmgcc-stack-lint.ts`, `remediate-sidecars.py`, and `preflight-blueprint.py`:

```mermaid
flowchart LR
    S["bonneagar/stacks/<name>/"] --> C["compose.yaml<br/>Non-root, cap_drop ALL, healthcheck"]
    S --> SC["sidecar.yaml<br/>Locket tmpfs secret injection"]
    S --> SE["secrets.env<br/>infisical://dev-baile/hmgcc/..."]
    S --> PG["pangolin.yaml<br/>Private ZTNA resource labels"]
    S --> BP["blueprint.yaml<br/>Flat dual-site placeholders"]
    S --> EX[".env.example<br/>Safe template (no secrets)"]
    S -.-> OCI["compose.oci.yaml<br/>Attach to newt_default"]
    S -.-> AIR["compose.airgap.yaml<br/>internal: true (10 stacks)"]
```

---

## 2. Cold-Boot Dependency Tiers (Mode A & Mode B)

```mermaid
flowchart TD
    T1["Tier 1: infisical + locket-shim (Mode A Secrets)"] --> T2["Tier 2: lakehouse (Garage S3, Postgres/DuckLake, LanceDB)"]
    T2 --> T3["Tier 3: unsloth-serve (:8888 Gemma 4) + docling-serve"]
    T3 --> T4["Tier 4: bailo + gaffer + stroom + cyberchef (UKIC OSS)"]
    T4 --> T5["Tier 5: hmgcc-dagster (5-Stage Pipeline Worker)"]
    T5 --> T6["Tier 6: hmgcc-poc + hmgcc-web (Operator Consoles)"]
    T1 -.-> T7["Tier 7 (Mode A Only): pangolin + komodo + litellm + langfuse + crawl4ai + paseo + adk-web"]
```

---

## 3. Complete 18-Stack Inventory

| Stack Group | Stacks | Overlay Support |
| :--- | :--- | :--- |
| **7 HMGCC App & UKIC/GCHQ OSS** | `hmgcc-poc`, `hmgcc-web`, `hmgcc-dagster`, `bailo`, `gaffer`, `stroom`, `cyberchef` | All **7/7** ship `compose.airgap.yaml` (`internal: true`) + `compose.oci.yaml` |
| **11 Control, AI & Lakehouse Substrate** | `lakehouse`, `unsloth-serve`, `docling-serve`, `litellm`, `crawl4ai`, `langfuse`, `infisical`, `komodo`, `pangolin`, `paseo`, `adk-web` | `lakehouse`, `unsloth-serve`, `docling-serve` ship `compose.airgap.yaml` (**10/18** total air-gap stacks) |
