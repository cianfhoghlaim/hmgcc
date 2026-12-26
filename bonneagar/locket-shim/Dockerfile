# =============================================================================
# HMGCC Locket Shim — Dockerfile (v0.2.2)
# =============================================================================
# Non-root (65532:65532) CLI-compatible companion for bpbradley/locket with
# Infisical v0.161+ camelCase REST API support, single-login token caching,
# graceful air-gap offline fallback (`LOCKET_ALLOW_OFFLINE=true`), and
# zero-churn `/locket healthcheck`.
# =============================================================================

FROM python:3.12.8-alpine3.21

LABEL org.opencontainers.image.title="hmgcc-locket-shim" \
      org.opencontainers.image.description="HMGCC Locket shim v0.2.2 with Infisical v0.161+ camelCase & offline air-gap fallback" \
      org.opencontainers.image.licenses="Apache-2.0" \
      org.opencontainers.image.version="0.2.2"

RUN addgroup -g 65532 -S shim && adduser -u 65532 -S shim -G shim \
    && mkdir -p /app /run/secrets/locket /templates \
    && chown -R shim:shim /app /run/secrets/locket

WORKDIR /app

COPY --chown=shim:shim hmgcc-locket-shim.py /app/locket-shim.py

RUN printf '#!/bin/sh\nexec python3 /app/locket-shim.py "$@"\n' > /locket \
    && chmod 0755 /locket /app/locket-shim.py

USER shim

ENTRYPOINT ["/locket"]
CMD ["--mode=watch"]
