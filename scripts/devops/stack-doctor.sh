#!/usr/bin/env bash
# =============================================================================
# stack-doctor.sh — Audit every bonneagar/stacks/* for 6-file GOLD_STANDARD
# =============================================================================
# Bash 3.2 compatible (macOS & Linux).
#
# USAGE:
#   ./scripts/devops/stack-doctor.sh
#   ./scripts/devops/stack-doctor.sh --json
#   ./scripts/devops/stack-doctor.sh --strict --check-grammar
#   ./scripts/devops/stack-doctor.sh --emit-md bonneagar/stacks/INDEX.md
# =============================================================================

set -uo pipefail
set +e

STACKS_DIR="${STACKS_DIR:-bonneagar/stacks}"
KOMODO_TOML="${KOMODO_TOML:-bonneagar/komodo/stacks.toml}"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "$SCRIPT_DIR/../.." && pwd)"

STRICT=0
EMIT_MD=""
JSON_MODE=0
CHECK_GRAMMAR=0
shift_next=0
for arg in "$@"; do
  case "$arg" in
    --strict) STRICT=1 ;;
    --json) JSON_MODE=1 ;;
    --check-grammar) CHECK_GRAMMAR=1 ;;
    --emit-md) shift_next=1 ;;
    --emit-md=*) EMIT_MD="${arg#--emit-md=}" ;;
    *)
      if [ "$shift_next" = "1" ]; then
        EMIT_MD="$arg"
        shift_next=0
      fi
      ;;
  esac
done

if [ ! -d "$REPO_ROOT/$STACKS_DIR" ]; then
  echo "ERROR: $REPO_ROOT/$STACKS_DIR not found" >&2
  exit 1
fi

CRITICALS_FILE="$(mktemp)"
WARNINGS_FILE="$(mktemp)"
INFOS_FILE="$(mktemp)"
GRAMMAR_FILE="$(mktemp)"
trap 'rm -f "$CRITICALS_FILE" "$WARNINGS_FILE" "$INFOS_FILE" "$GRAMMAR_FILE"' EXIT

audit_stack() {
  local stack_path="$1"
  local name
  name=$(basename "$stack_path")
  local issues=""

  local has_compose=0 has_sidecar=0 has_pangolin=0 has_blueprint=0 has_secrets=0 has_env=0
  [ -f "$stack_path/compose.yaml" ]   && has_compose=1
  [ -f "$stack_path/sidecar.yaml" ]   && has_sidecar=1
  [ -f "$stack_path/pangolin.yaml" ]  && has_pangolin=1
  [ -f "$stack_path/blueprint.yaml" ] && has_blueprint=1
  [ -f "$stack_path/secrets.env" ]    && has_secrets=1
  [ -f "$stack_path/.env.example" ]   && has_env=1

  if [ "$has_compose" -eq 0 ] || [ "$has_sidecar" -eq 0 ] || [ "$has_pangolin" -eq 0 ] || [ "$has_blueprint" -eq 0 ] || [ "$has_secrets" -eq 0 ] || [ "$has_env" -eq 0 ]; then
    echo "$name: missing-gold-standard-file" >> "$CRITICALS_FILE"
    return
  fi

  if [ ! -f "$stack_path/README.md" ]; then
    echo "$name: missing-doc" >> "$CRITICALS_FILE"
    return
  fi

  # Forbid nested variable expansion syntax across all stack files
  if grep -rnE '\$\{[^}]*\$\{' "$stack_path" >/dev/null 2>&1; then
    echo "$name: nested-placeholder-syntax" >> "$CRITICALS_FILE"
    return
  fi

  local refs
  refs=$(grep -cE "(infisical://dev-baile/|\{\{ infisical://)" "$stack_path/secrets.env" 2>/dev/null)
  refs=${refs:-0}
  if [ "$refs" = "0" ]; then
    echo "$name: secrets.env has no infisical:// refs" >> "$WARNINGS_FILE"
    return
  fi

  if grep -q "^  main-service:" "$stack_path/sidecar.yaml" 2>/dev/null; then
    echo "$name: sidecar.yaml still has placeholder main-service:" >> "$CRITICALS_FILE"
    return
  fi
  if grep -q '\$\${INFISICAL_' "$stack_path/sidecar.yaml" 2>/dev/null; then
    echo "$name: sidecar.yaml has double-dollar literal escape" >> "$WARNINGS_FILE"
    return
  fi

  if command -v docker >/dev/null 2>&1; then
    if ! docker compose -f "$stack_path/compose.yaml" --env-file "$stack_path/.env.example" config --quiet --no-env-resolution 2>/dev/null; then
      echo "$name: docker compose (compose.yaml) config --quiet failed" >> "$CRITICALS_FILE"
      return
    fi
    if ! docker compose -f "$stack_path/compose.yaml" -f "$stack_path/sidecar.yaml" --env-file "$stack_path/.env.example" config --quiet --no-env-resolution 2>/dev/null; then
      echo "$name: docker compose (compose.yaml + sidecar.yaml) config --quiet failed" >> "$CRITICALS_FILE"
      return
    fi
    if [ -f "$stack_path/compose.oci.yaml" ]; then
      if ! docker compose -f "$stack_path/compose.yaml" -f "$stack_path/compose.oci.yaml" --env-file "$stack_path/.env.example" config --quiet --no-env-resolution 2>/dev/null; then
        echo "$name: docker compose (compose.yaml + compose.oci.yaml) config --quiet failed" >> "$CRITICALS_FILE"
        return
      fi
    fi
    if [ -f "$stack_path/compose.airgap.yaml" ]; then
      if ! docker compose -f "$stack_path/compose.yaml" -f "$stack_path/compose.airgap.yaml" --env-file "$stack_path/.env.example" config --quiet --no-env-resolution 2>/dev/null; then
        echo "$name: docker compose (compose.yaml + compose.airgap.yaml) config --quiet failed" >> "$CRITICALS_FILE"
        return
      fi
    fi
  fi

  local latest_count
  latest_count=$(grep -c "image: .*:latest$" "$stack_path/compose.yaml" 2>/dev/null)
  latest_count=${latest_count:-0}
  if [ "$latest_count" -gt 0 ]; then
    issues+="${latest_count}-latest-tags "
  fi

  local hc_count
  hc_count=$(grep -c "healthcheck:" "$stack_path/compose.yaml" 2>/dev/null)
  hc_count=${hc_count:-0}
  if [ "$hc_count" = "0" ]; then
    issues+="no-healthchecks "
  fi

  if [ -n "$issues" ]; then
    echo "$name: $issues" >> "$INFOS_FILE"
  fi
}

for stack in "$REPO_ROOT/$STACKS_DIR"/*/; do
  [ -d "$stack" ] || continue
  case "$(basename "$stack")" in _*) continue ;; esac
  audit_stack "$stack"
done

if [ "$CHECK_GRAMMAR" = "1" ]; then
  for stack in "$REPO_ROOT/$STACKS_DIR"/*/; do
    [ -d "$stack" ] || continue
    case "$(basename "$stack")" in _*) continue ;; esac
    [ -f "$stack/secrets.env" ] || continue
    stack_name=$(basename "$stack")
    bare_count=$(grep -cE '^[[:space:]]*[^#[:space:]][^=]*=infisical://dev-baile/' "$stack/secrets.env" 2>/dev/null | tr -d ' ')
    bare_count=${bare_count:-0}
    jinja_count=$(grep -cE '^[[:space:]]*[^#[:space:]][^=]*=\{\{[[:space:]]*infisical:' "$stack/secrets.env" 2>/dev/null | tr -d ' ')
    jinja_count=${jinja_count:-0}
    if [ "$bare_count" -gt 0 ] && [ "$jinja_count" -gt 0 ]; then
      echo "$stack_name: MIXED-GRAMMAR (bare=$bare_count jinja=$jinja_count)" >> "$GRAMMAR_FILE"
    fi
  done
  grammar_count=$(wc -l < "$GRAMMAR_FILE" | tr -d ' ')
  if [ "$grammar_count" -gt 0 ]; then
    cat "$GRAMMAR_FILE" >> "$WARNINGS_FILE"
  fi
fi

PANGOLIN_BP="$REPO_ROOT/bonneagar/pangolin/private-resources.blueprint.yaml"
if [ -f "$PANGOLIN_BP" ] && grep -qE '\$\{[^}]*\$\{' "$PANGOLIN_BP"; then
  echo "pangolin-blueprint: nested placeholder detected in $PANGOLIN_BP" >> "$CRITICALS_FILE"
fi

critical_count=$(wc -l < "$CRITICALS_FILE" | tr -d ' ')
warning_count=$(wc -l < "$WARNINGS_FILE"  | tr -d ' ')
info_count=$(wc -l < "$INFOS_FILE"      | tr -d ' ')

if [ -n "$EMIT_MD" ]; then
  {
    echo "# HMGCC Bonneagar Stacks — INDEX"
    echo ""
    echo "| Severity | Count |"
    echo "|----------|-------|"
    echo "| CRITICAL | $critical_count |"
    echo "| WARNING  | $warning_count |"
    echo "| INFO     | $info_count |"
  } > "$EMIT_MD"
fi

if [ "$JSON_MODE" = "1" ]; then
  printf '{"critical":%s,"warning":%s,"info":%s,"criticals":[' "$critical_count" "$warning_count" "$info_count"
  first=1
  while IFS= read -r c; do
    [ -z "$c" ] && continue
    [ $first -eq 0 ] && printf ','
    printf '"%s"' "$c"
    first=0
  done < "$CRITICALS_FILE"
  printf '],"warnings":['
  first=1
  while IFS= read -r w; do
    [ -z "$w" ] && continue
    [ $first -eq 0 ] && printf ','
    printf '"%s"' "$w"
    first=0
  done < "$WARNINGS_FILE"
  printf '],"infos":['
  first=1
  while IFS= read -r i; do
    [ -z "$i" ] && continue
    [ $first -eq 0 ] && printf ','
    printf '"%s"' "$i"
    first=0
  done < "$INFOS_FILE"
  printf ']}\n'
  exit_code=0
  [ "$critical_count" -gt 0 ] && exit_code=1
  [ "$STRICT" = "1" ] && [ "$warning_count" -gt 0 ] && [ "$exit_code" -eq 0 ] && exit_code=2
  exit $exit_code
fi

if [ -z "$EMIT_MD" ]; then
  echo "# HMGCC Stack Doctor Report"
  echo ""
  echo "| Severity | Count |"
  echo "|----------|-------|"
  echo "| CRITICAL | $critical_count |"
  echo "| WARNING  | $warning_count |"
  echo "| INFO     | $info_count |"
  [ "$critical_count" -gt 0 ] && { echo ""; echo "## CRITICALS"; cat "$CRITICALS_FILE"; }
  [ "$warning_count" -gt 0 ] && { echo ""; echo "## WARNINGS"; cat "$WARNINGS_FILE"; }
  [ "$info_count" -gt 0 ] && { echo ""; echo "## INFOS"; cat "$INFOS_FILE"; }
fi

exit_code=0
[ "$critical_count" -gt 0 ] && exit_code=1
[ "$STRICT" = "1" ] && [ "$warning_count" -gt 0 ] && [ "$exit_code" -eq 0 ] && exit_code=2
exit $exit_code
