# HMGCC Sovereign Lakehouse (Garage S3 + DuckLake PG16 + Lakekeeper + LanceDB + FalkorDB) (`bonneagar/stacks/lakehouse/`)

Unified zero-egress analytical & vector/graph lakehouse backing DuckLake 1.0, Garage S3 (`v2.4.1`, including `s3://pulumi-state`), Apache Iceberg REST (`Lakekeeper`), LanceDB v2.2 (`CocoIndex 1.4`), and FalkorDB (`v4.18.11`).

Conforms to the 6-file [`GOLD_STANDARD`](../../GOLD_STANDARD.md) contract and reconciles via [`../../komodo/stacks.toml`](../../komodo/stacks.toml).

## Services

| Service | Pinned Image | Loopback / Internal Port |
|:--|:--|:--|
| `lakehouse-garage` | `dxflrs/garage:v2.4.1` | `3900->3900` |
| `lakehouse-postgres` | `pgvector/pgvector:pg16` | `5432->5432` |
| `lakehouse-lakekeeper` | `quay.io/lakekeeper/catalog:v0.13.1` | `8181->8181` |
| `lakehouse-lancedb` | `ghcr.io/hmgcc-platform/lance-namespace-sidecar:v0.3.0` | `8182->8182` |
| `lakehouse-falkordb` | `falkordb/falkordb:v4.18.11` | `6380->6379` |

## Deployment

### Mode A — Sovereign Pangolin EE + Komodo v2 Private Enclave

```bash
docker compose -f compose.yaml -f sidecar.yaml -f pangolin.yaml --env-file .env.example up -d
# Sovereign OCI enclave (`newt_default` outbound WireGuard tunnel):
docker compose -f compose.yaml -f compose.oci.yaml -f sidecar.yaml --env-file .env.example up -d
```

### Mode B — 100% Disconnected Wired Air-Gap Enclave (`compose.airgap.yaml`)

```bash
docker compose -f compose.yaml -f compose.airgap.yaml --env-file .env.example up -d
```
