# HMGCC Platform Shared Python Workspace Packages (`packages/*`)

This directory contains the 8 shared PEP 420 Python workspace packages for the standalone HMGCC Co-Creation Sovereign Assurance Platform. Each package exposes both:
1. **Canonical HMGCC Namespace**: `hmgcc_platform.<subpackage>`
2. **Backward-Compatible Re-Export Shim**: `cianfhoghlaim.<subpackage>` (forwarding identically to `hmgcc_platform.<subpackage>`)

| Workspace Package | Import Module | Purpose |
| :--- | :--- | :--- |
| [`model-registry`](./model-registry/pyproject.toml) | `hmgcc_platform.model_registry` | 3-tier model routing (`Gemini 4` → `Vertex AI` → local `Unsloth Gemma 4 :8888`) and zero-egress BAML `ClientRegistry` overrides |
| [`dlt-common`](./dlt-common/pyproject.toml) | `hmgcc_platform.dlt_common` | Shared `dlt` 1.33+, DuckLake 1.0, LanceDB v2.2 Blob V2, and offline-first HTTP helpers |
| [`agui-bridge`](./agui-bridge/pyproject.toml) | `hmgcc_platform.agui_bridge` | AG-UI 1.0 SSE protocol event translation & streaming session manager |
| [`observability`](./observability/pyproject.toml) | `hmgcc_platform.observability` | Langfuse v4, Logfire OpenTelemetry, MLflow, and dataset provenance helpers |
| [`theming`](./theming/pyproject.toml) | `hmgcc_platform.theming` | UKIC `ic-ui-kit` & British Isles jurisdictional colour/theme tokens |
| [`fleet`](./fleet/pyproject.toml) | `hmgcc_platform.fleet` | Shared Gemma 4 Vision/OCR tools and ADK 2.16+ specialist agent helpers |
| [`oss-browser`](./oss-browser/pyproject.toml) | `hmgcc_platform.oss_browser` | Self-hosted `Crawl4AI` / Playwright / cache-first `httpx` scraping router |
| [`codeolas`](./codeolas/README.md) | `hmgcc_platform.codeolas` | Upstream source catalog & snapshot diff tracker ([`catalog/hmgcc_cocreation.yaml`](./codeolas/catalog/hmgcc_cocreation.yaml)) |
