#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c SHA256SUMS
PY=${PYTHON:-python3}
"$PY" records.py
"$PY" audit.py
"$PY" highfirst.py
"$PY" corners.py
"$PY" geometry.py
"$PY" restore22.py
echo "PASS S100a 8x11 package audits"
