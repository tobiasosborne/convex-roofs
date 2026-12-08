#!/usr/bin/env bash
# Build the whole design package from a clean checkout, in order. Each step is a light job.
#   design/build.sh            everything (about 6 minutes)
#   design/build.sh --quick    skip the film (the slowest step)
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/.."
L="bin/light --"
PY=.venv/bin/python
$PY design/fonts/fonts.py --check || $PY design/fonts/fonts.py   # fetches only what is missing
$PY design/fonts/fonts.py                                           # web fonts (skips up-to-date files)
$PY design/tokens/build.py && $PY design/tokens/build.py --check
$PY design/check/palettes.py
$L $PY design/specimens/build_print.py
$L $PY design/figures/redraw.py
$PY design/identity/make.py
$L $PY design/sound/render.py
$L $PY design/web/build.py
$L $PY design/web/shots.py
[[ "${1:-}" == "--quick" ]] || $L $PY design/video/make_film.py
$PY design/specimens/compare.py
$PY design/specimens/consistency.py
$PY design/check/refs.py --check
echo "design package built"
