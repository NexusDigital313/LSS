#!/usr/bin/env bash
# Copyright (c) 2026 Jacob Douglas Parmenter. All Rights Reserved.
# Proprietary and Confidential.
#
# Unauthorized reproduction, copying, modification, distribution,
# redistribution, publication, reverse engineering, decompilation, or
# disassembly of this file, in whole or in part, via any medium, is
# strictly prohibited without explicit prior written authorization.

# Live demo of the LSS streaming audit UX (fade-in banner + streamed scan).
# Self-bootstrapping: finds a python >=3.10 and ensures `rich` is importable,
# pulling it from the offline USB bundle if present, else pip into a tmp dir.
#
#   bash _design/demo-audit.sh
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SRC="$HERE/../Source/lss"                       # the lss package source

# 1. pick a python >= 3.10 (LSS requires it)
PY=""
for c in python3.12 python3.11 python3.13 python3.10 python3; do
  if command -v "$c" >/dev/null 2>&1 && "$c" -c 'import sys;exit(0 if sys.version_info[:2]>=(3,10) else 1)' 2>/dev/null; then
    PY="$c"; break
  fi
done
[ -n "$PY" ] || { echo "need python >= 3.10"; exit 1; }

# 2. ensure rich is importable; provide it via a tmp PYTHONPATH dir if not
DEPS="$(mktemp -d)"
trap 'rm -rf "$DEPS"' EXIT
if ! "$PY" -c 'import rich' >/dev/null 2>&1; then
  BUNDLE_VENDOR="$HOME/Desktop/lss-usb/vendor"
  if compgen -G "$BUNDLE_VENDOR/*.whl" >/dev/null 2>&1; then
    for w in "$BUNDLE_VENDOR"/*.whl; do "$PY" -m zipfile -e "$w" "$DEPS" >/dev/null; done
  else
    "$PY" -m pip install --quiet --target "$DEPS" rich >/dev/null
  fi
fi

# 3. run the animated demo against the real output.py
PYTHONPATH="$SRC:$DEPS" "$PY" "$HERE/demo-audit.py"
