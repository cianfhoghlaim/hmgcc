# HMGCC Bonneagar Stacks — 6-File `GOLD_STANDARD` Contract

Every stack under `bonneagar/stacks/<stack_name>/` ships all **6 `GOLD_STANDARD` files** plus `README.md` and `compose.oci.yaml` (and `compose.airgap.yaml` for disconnected on-premises HMGCC workloads):

1. `compose.yaml` — Hardened base application services (pinned semantic tags, loopback `127.0.0.1` ports, healthchecks, non-root `security_opt: [no-new-privileges:true]`)
2. `sidecar.yaml` — Non-root (`65532:65532`), read-only Locket Infisical-injection sidecar mounting `tmpfs` `/run/secrets/locket`
3. `secrets.env` — Canonical Infisical URI template (`infisical://dev-baile/hmgcc/<stack>/<key>`) — zero plaintext secrets
4. `pangolin.yaml` — 6-label Pangolin private-resource discovery overlay (`roles[0]=Member`)
5. `blueprint.yaml` — Declarative Pangolin EE `private-resources:` blueprint with flat site `niceId` placeholders (`${PANGOLIN_OCI_SITE_NICE_ID:-your-oci-site-nice-id}` / `${PANGOLIN_SITE_NICE_ID:-your-site-nice-id}`)
6. `.env.example` — Non-secret local & offline defaults validated by `docker compose config --quiet --no-env-resolution`

## Hard Invariants

- **Zero Nested Variable Expansions**: Never write nested variable defaults inside `compose*.yaml`, `sidecar.yaml`, or `blueprint.yaml`; always use flat `${VAR:-default}` placeholders.
- **No Host-Parsed Locket `env_file`**: Never reference `/run/secrets/locket/secrets.env` via `env_file:` in `compose.yaml` or `sidecar.yaml`; mount `stack-secrets:/run/secrets/locket:ro` (`tmpfs`, `mode=755`).
- **No `:latest` Image Tags**: Pin every container image to an explicit semantic version tag.
- **Air-Gap Zero Egress (`compose.airgap.yaml`)**: Air-gapped stacks set `internal: true` on their bridge network, strip internal host port mappings (`!reset []`), enforce `CLEARANCE_SCOPE=RESTRICTED`, and disable external telemetry SDKs (`OTEL_SDK_DISABLED=true`, `HF_HUB_OFFLINE=1`).

## Mandatory Pre-Commit Validation

```bash
bash scripts/devops/stack-doctor.sh --strict --check-grammar
bun scripts/devops/hmgcc-stack-lint.ts
python3 scripts/devops/remediate-sidecars.py --check
```
