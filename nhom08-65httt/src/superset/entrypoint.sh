#!/bin/sh
set -eu

superset db upgrade

if [ -n "${SUPERSET_ADMIN_USERNAME:-}" ] && [ -n "${SUPERSET_ADMIN_PASSWORD:-}" ]; then
  python - <<'PY'
import os
from superset import app, security_manager

username = os.environ["SUPERSET_ADMIN_USERNAME"]
password = os.environ["SUPERSET_ADMIN_PASSWORD"]
email = os.environ.get("SUPERSET_ADMIN_EMAIL") or f"{username}@cafeflow.local"

with app.app_context():
    if security_manager.find_user(username=username) is None:
        admin_role = security_manager.find_role("Admin")
        security_manager.add_user(
            username=username,
            first_name="CafeFlow",
            last_name="Admin",
            email=email,
            role=admin_role,
            password=password,
        )
        print(f"Created Superset admin user '{username}'.")
    else:
        print(f"Superset admin user '{username}' already exists; skipping creation.")
PY
fi

superset init

exec gunicorn \
  --bind "0.0.0.0:8088" \
  --workers 2 \
  --worker-class gthread \
  --threads 4 \
  --timeout 120 \
  "superset.app:create_app()"
