#!/usr/bin/env bash
# =============================================================================
# apply-blueprint.sh — Reconcile HMGCC Pangolin EE Declarative Blueprints
# =============================================================================
set -euo pipefail

BLUEPRINT="${1:-$(dirname "$0")/private-resources.blueprint.yaml}"
PF_DIR="$(cd "$(dirname "$0")" && pwd)"
REPO_ROOT="$(cd "$PF_DIR/../.." && pwd)"

BASE_DOMAIN="${HMGCC_BASE_DOMAIN:-hmgcc.internal}"
DEFAULT_PANGOLIN_API="https://pangolin.${BASE_DOMAIN}/v1"
API="${PANGOLIN_API:-$DEFAULT_PANGOLIN_API}"
ORG="${PANGOLIN_ORG_ID:-hmgcc}"

if [[ -z "${PANGOLIN_API_KEY:-}" ]]; then
  echo "error: PANGOLIN_API_KEY is not set (expected '{apiKeyId}.{apiKeySecret}')." >&2
  exit 1
fi

if [[ ! -f "$BLUEPRINT" ]]; then
  echo "error: blueprint not found: $BLUEPRINT" >&2
  exit 1
fi

SITES_JSON="$(curl -sS -H "Authorization: Bearer $PANGOLIN_API_KEY" "$API/org/$ORG/sites" || echo '{}')"
CLIENTS_JSON="$(curl -sS -H "Authorization: Bearer $PANGOLIN_API_KEY" "$API/org/$ORG/clients" || echo '{}')"
USERS_JSON="$(curl -sS -H "Authorization: Bearer $PANGOLIN_API_KEY" "$API/org/$ORG/users" || echo '{}')"

RENDERED_BLUEPRINT="$(mktemp "${TMPDIR:-/tmp}/hmgcc-pangolin-bp.XXXXXX.yaml")"
trap 'rm -f "$RENDERED_BLUEPRINT"' EXIT

python3 -c '
import os, re, sys
text = open(sys.argv[1]).read()
if re.search(r"\$\{[^}]*\$\{", text):
    sys.stderr.write("error: nested variable expansion syntax is forbidden in Pangolin blueprints\n")
    sys.exit(2)
pattern = re.compile(r"\$\{([A-Za-z_][A-Za-z0-9_]*)(?::-([^}]*))?\}")
def repl(m):
    val = os.environ.get(m.group(1), "")
    if val:
        return val
    return m.group(2) if m.group(2) is not None else m.group(0)
open(sys.argv[2], "w").write(pattern.sub(repl, text))
' "$BLUEPRINT" "$RENDERED_BLUEPRINT"

PY_CMD=(python3)
if ! python3 -c 'import yaml' >/dev/null 2>&1; then
  if command -v uv >/dev/null 2>&1; then
    PY_CMD=(uv run --project "$REPO_ROOT" python)
  fi
fi

if [[ "${SKIP_PREFLIGHT:-}" != "1" ]]; then
  "${PY_CMD[@]}" "$PF_DIR/preflight-blueprint.py" "$RENDERED_BLUEPRINT" "$SITES_JSON" "$CLIENTS_JSON" "$USERS_JSON"
fi

ENCODED="$("${PY_CMD[@]}" -c '
import base64, json, sys, yaml
with open(sys.argv[1]) as fh:
    doc = yaml.safe_load(fh)
print(base64.b64encode(json.dumps(doc).encode()).decode())
' "$RENDERED_BLUEPRINT")"

RESPONSE="$(curl -sS -X PUT "$API/org/$ORG/blueprint" \
  -H "Authorization: Bearer $PANGOLIN_API_KEY" \
  -H "Content-Type: application/json" \
  -d "{\"blueprint\": \"$ENCODED\"}")"

echo "$RESPONSE"
if printf '%s' "$RESPONSE" | grep -q '"success":true'; then
  if printf '%s' "$RESPONSE" | grep -qi 'with errors'; then
    echo "FAILED: applied with errors." >&2
    exit 1
  fi
  echo "OK: HMGCC blueprint applied."
else
  echo "FAILED: blueprint was not applied." >&2
  exit 1
fi
