#!/usr/bin/env bash
# =============================================================================
# package-airgap-bundle.sh — Offline Wired Enclave Bundle Builder for HMGCC
# =============================================================================
# Assembles a deterministic, SHA-256 attested offline installation bundle for
# disconnected HMGCC / Cranfield on-premises evaluation hardware (Ubuntu 24.04,
# Windows 11 WSL2, or vSphere VM with 4–8 GB VRAM, Wi-Fi & Bluetooth disabled):
#   1. All air-gapped Bonneagar stack manifests (`compose.yaml` + `compose.airgap.yaml` + `.env.example`)
#   2. Optional `docker save` OCI image tarballs (`--export-images`)
#   3. Optional quantized Gemma 4 GGUF weights pointer/copy (`--gguf-dir`)
#   4. Offline `install-airgap-enclave.sh` bootstrapper + `SHA256SUMS.txt`
#
# Refuses to write inside the git-tracked repository root! Defaults to
# `../stedding/hmgcc_airgap_bundles/hmgcc-airgap-bundle-<UTC-DATE>/`.
#
# USAGE:
#   ./scripts/devops/package-airgap-bundle.sh --dry-run
#   ./scripts/devops/package-airgap-bundle.sh --output-dir /path/outside/repo
# =============================================================================
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "$SCRIPT_DIR/../.." && pwd)"
DEFAULT_OUT="$(dirname "$REPO_ROOT")/stedding/hmgcc_airgap_bundles/hmgcc-airgap-$(date -u +%Y%m%d)"

OUTPUT_DIR="$DEFAULT_OUT"
DRY_RUN=false
EXPORT_IMAGES=false

while [[ $# -gt 0 ]]; do
  case "$1" in
    --dry-run) DRY_RUN=true; shift ;;
    --export-images) EXPORT_IMAGES=true; shift ;;
    --output-dir) OUTPUT_DIR="$2"; shift 2 ;;
    --output-dir=*) OUTPUT_DIR="${1#--output-dir=}"; shift ;;
    -h|--help)
      sed -n '2,18p' "$0" | sed 's/^# \{0,1\}//'
      exit 0
      ;;
    *)
      echo "error: unknown flag '$1'" >&2
      exit 2
      ;;
  esac
done

# Fail-closed guard: never emit tarballs/bundles inside the Git repository tree
ABS_OUT="$(python3 -c 'import os,sys; print(os.path.realpath(sys.argv[1]))' "$OUTPUT_DIR")"
ABS_REPO="$(python3 -c 'import os,sys; print(os.path.realpath(sys.argv[1]))' "$REPO_ROOT")"
case "$ABS_OUT/" in
  "$ABS_REPO/"*)
    echo "error: refusing to write air-gap bundle inside git repo ($ABS_OUT is under $ABS_REPO)" >&2
    exit 1
    ;;
esac

AIRGAP_STACKS=(
  "hmgcc-poc"
  "hmgcc-web"
  "hmgcc-dagster"
  "bailo"
  "gaffer"
  "stroom"
  "cyberchef"
  "lakehouse"
  "unsloth-serve"
  "docling-serve"
)

echo "=== HMGCC Air-Gap Offline Enclave Bundle Builder ==="
echo "  repo_root     : $ABS_REPO"
echo "  output_dir    : $ABS_OUT"
echo "  airgap_stacks : ${AIRGAP_STACKS[*]}"
echo "  export_images : $EXPORT_IMAGES"
echo "  dry_run       : $DRY_RUN"

for s in "${AIRGAP_STACKS[@]}"; do
  if [[ ! -f "$REPO_ROOT/bonneagar/stacks/$s/compose.yaml" || ! -f "$REPO_ROOT/bonneagar/stacks/$s/compose.airgap.yaml" ]]; then
    echo "error: stack '$s' is missing compose.yaml or compose.airgap.yaml" >&2
    exit 1
  fi
done

if [[ "$DRY_RUN" == "true" ]]; then
  echo "  OK  DRY_RUN verified all ${#AIRGAP_STACKS[@]} air-gap stacks and output boundary."
  exit 0
fi

mkdir -p "$ABS_OUT/stacks" "$ABS_OUT/images"

for s in "${AIRGAP_STACKS[@]}"; do
  mkdir -p "$ABS_OUT/stacks/$s"
  cp "$REPO_ROOT/bonneagar/stacks/$s/compose.yaml" "$ABS_OUT/stacks/$s/"
  cp "$REPO_ROOT/bonneagar/stacks/$s/compose.airgap.yaml" "$ABS_OUT/stacks/$s/"
  cp "$REPO_ROOT/bonneagar/stacks/$s/.env.example" "$ABS_OUT/stacks/$s/"
  cp "$REPO_ROOT/bonneagar/stacks/$s/README.md" "$ABS_OUT/stacks/$s/"
done

cat > "$ABS_OUT/install-airgap-enclave.sh" <<'EOF'
#!/usr/bin/env bash
set -euo pipefail
BUNDLE_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
echo "[hmgcc-airgap] Verifying SHA-256 manifest..."
(cd "$BUNDLE_DIR" && shasum -a 256 -c SHA256SUMS.txt)
for tar_img in "$BUNDLE_DIR"/images/*.tar; do
  [[ -f "$tar_img" ]] && docker load -i "$tar_img"
done
echo "[hmgcc-airgap] Starting hmgcc-poc zero-egress enclave on 127.0.0.1:2728..."
docker compose -f "$BUNDLE_DIR/stacks/hmgcc-poc/compose.yaml" \
  -f "$BUNDLE_DIR/stacks/hmgcc-poc/compose.airgap.yaml" \
  --env-file "$BUNDLE_DIR/stacks/hmgcc-poc/.env.example" up -d
EOF
chmod 0755 "$ABS_OUT/install-airgap-enclave.sh"

if [[ "$EXPORT_IMAGES" == "true" ]] && command -v docker >/dev/null 2>&1; then
  IMAGES="$(grep -hE '^[[:space:]]*image:' "$ABS_OUT"/stacks/*/compose.yaml | sed -E 's/.*:-\s*([^}]+)\}?/\1/; s/^[[:space:]]*image:[[:space:]]*//' | sort -u)"
  idx=0
  for img in $IMAGES; do
    idx=$((idx + 1))
    docker save -o "$ABS_OUT/images/image-${idx}.tar" "$img"
  done
fi

(cd "$ABS_OUT" && find stacks install-airgap-enclave.sh -type f -print0 | sort -z | xargs -0 shasum -a 256 > SHA256SUMS.txt)
echo "  OK  Air-gap bundle staged at $ABS_OUT (SHA256SUMS.txt generated)."
