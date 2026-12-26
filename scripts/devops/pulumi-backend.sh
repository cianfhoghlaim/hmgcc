#!/usr/bin/env bash
# =============================================================================
# pulumi-backend.sh — 4-Tier Self-Hosted Pulumi State Manager (Zero Pulumi Cloud)
# =============================================================================
# Architecture:
#   Tier 1: Local `file://` (`../stedding/hmgcc_pulumi_state`) — offline/air-gap default
#   Tier 2: Garage S3 (`s3://pulumi-state`) — lockable multi-host sovereign backend
#   Tier 3: Encrypted `rclone` Plane 3 DR archive mirror (`backup-gdrive`)
#   Tier 4: PostgreSQL (`pulumi_state_catalog`) — immutable deployment audit catalog
#
# Subcommands:
#   login local [--dry-run]
#   login garage [--dry-run]
#   backup-gdrive [--dry-run]
#   status
#   preview <oci|onprem> [--dry-run]
# =============================================================================
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "$SCRIPT_DIR/../.." && pwd)"
PULUMI_ROOT="$REPO_ROOT/bonneagar/iac/pulumi"

LOCAL_STATE_DIR="${PULUMI_LOCAL_STATE_DIR:-$(dirname "$REPO_ROOT")/stedding/hmgcc_pulumi_state}"
GARAGE_S3_ENDPOINT="${GARAGE_S3_ENDPOINT:-http://127.0.0.1:3900}"
GARAGE_DISABLE_SSL="${GARAGE_DISABLE_SSL:-true}"
GARAGE_BUCKET="${PULUMI_GARAGE_BUCKET:-pulumi-state}"
GARAGE_REGION="${GARAGE_REGION:-garage}"
GARAGE_BACKEND_URL="s3://${GARAGE_BUCKET}?endpoint=${GARAGE_S3_ENDPOINT}&s3ForcePathStyle=true&disableSSL=${GARAGE_DISABLE_SSL}&region=${GARAGE_REGION}"
DR_REMOTE="${PULUMI_DR_REMOTE:-archive-crypt:hmgcc-pulumi-state}"

DRY_RUN=false
POSITIONAL=()
for arg in "$@"; do
  case "$arg" in
    --dry-run) DRY_RUN=true ;;
    -h|--help)
      sed -n '2,18p' "$0" | sed 's/^# \{0,1\}//'
      exit 0
      ;;
    *) POSITIONAL+=("$arg") ;;
  esac
done

redact_uri() {
  printf '%s' "$1" | sed -E 's#(://)[^/@]+@#\1***@#'
}

require_cmd() {
  if ! command -v "$1" >/dev/null 2>&1; then
    echo "error: required command '$1' not found on PATH" >&2
    exit 1
  fi
}

cmd_login_local() {
  local target_url="file://${LOCAL_STATE_DIR}"
  echo "[pulumi-backend] tier=1 target=${target_url} dry_run=${DRY_RUN}"
  if [[ "$DRY_RUN" == "true" ]]; then
    echo "  DRY_RUN would mkdir -p '${LOCAL_STATE_DIR}' and run: pulumi login '${target_url}'"
    return 0
  fi
  require_cmd pulumi
  mkdir -p "$LOCAL_STATE_DIR"
  pulumi login "$target_url"
  echo "  OK  Logged into Tier-1 local file:// backend."
}

cmd_login_garage() {
  echo "[pulumi-backend] tier=2 target=$(redact_uri "$GARAGE_BACKEND_URL") dry_run=${DRY_RUN}"
  if [[ "$DRY_RUN" == "true" ]]; then
    echo "  DRY_RUN would run: pulumi login '$(redact_uri "$GARAGE_BACKEND_URL")'"
    return 0
  fi
  require_cmd pulumi
  pulumi login "$GARAGE_BACKEND_URL"
  echo "  OK  Logged into Tier-2 Garage S3 self-hosted backend."
}

cmd_backup_gdrive() {
  echo "[pulumi-backend] tier=3 src='${LOCAL_STATE_DIR}' dst='${DR_REMOTE}' dry_run=${DRY_RUN}"
  if [[ "$DRY_RUN" == "true" ]]; then
    echo "  DRY_RUN would mirror '${LOCAL_STATE_DIR}' -> '${DR_REMOTE}' via rclone --checksum"
    return 0
  fi
  if ! command -v rclone >/dev/null 2>&1; then
    echo "  WARN  rclone not installed — skipping Plane 3 encrypted DR mirror."
    return 0
  fi
  [[ -d "$LOCAL_STATE_DIR" ]] || { echo "  WARN  no state directory at '${LOCAL_STATE_DIR}' yet."; return 0; }
  rclone copy "$LOCAL_STATE_DIR" "$DR_REMOTE" --checksum --transfers 4
}

cmd_status() {
  echo "=== HMGCC Self-Hosted 4-Tier Pulumi Backend Status ==="
  echo "  Pulumi Cloud token : FORBIDDEN (sovereign/air-gap policy)"
  echo "  Tier-1 file:// dir : ${LOCAL_STATE_DIR} ($([[ -d "$LOCAL_STATE_DIR" ]] && echo EXISTS || echo READY_ON_INIT))"
  echo "  Tier-2 Garage S3   : $(redact_uri "$GARAGE_BACKEND_URL")"
  echo "  Tier-3 Plane 3 DR  : ${DR_REMOTE}"
  echo "  Tier-4 PG Catalog  : postgresql://lakekeeper:***@127.0.0.1:5432/pulumi_state_catalog"
  echo "  Passphrase env     : $([[ -n "${PULUMI_CONFIG_PASSPHRASE:-}" || -n "${PULUMI_CONFIG_PASSPHRASE_FILE:-}" ]] && echo SET || echo UNSET)"
}

cmd_preview() {
  local stack="${1:-}"
  case "$stack" in
    oci|onprem) ;;
    *)
      echo "error: usage: $0 preview <oci|onprem> [--dry-run]" >&2
      exit 2
      ;;
  esac
  local work_dir="$PULUMI_ROOT/$stack"
  local backend="${PULUMI_BACKEND_URL:-file://${LOCAL_STATE_DIR}}"
  echo "[pulumi-backend] preview stack='${stack}' dir='${work_dir}' backend='$(redact_uri "$backend")' dry_run=${DRY_RUN}"
  if [[ "$DRY_RUN" == "true" ]]; then
    echo "  DRY_RUN would run pulumi preview --non-interactive in ${work_dir}"
    return 0
  fi
  require_cmd pulumi
  [[ "$backend" == file://* ]] && mkdir -p "${backend#file://}"
  (cd "$work_dir" && PULUMI_BACKEND_URL="$backend" pulumi preview --non-interactive)
}

SUB="${POSITIONAL[0]:-status}"
ARG2="${POSITIONAL[1]:-}"
case "$SUB" in
  login)
    case "$ARG2" in
      local) cmd_login_local ;;
      garage) cmd_login_garage ;;
      *) echo "error: usage: $0 login <local|garage> [--dry-run]" >&2; exit 2 ;;
    esac
    ;;
  backup-gdrive) cmd_backup_gdrive ;;
  status) cmd_status ;;
  preview) cmd_preview "$ARG2" ;;
  *)
    echo "error: unknown subcommand '$SUB' (expected: login|backup-gdrive|status|preview)" >&2
    exit 2
    ;;
esac
