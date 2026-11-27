#!/bin/sh
# Local Docker smoke deployment; a real remote target must be configured separately.
set -eu
cd "$(dirname "$0")/.."
docker compose up -d --build
python -c 'import urllib.request; r=urllib.request.urlopen("http://127.0.0.1:8000/health", timeout=10); assert r.status == 200'
