#!/usr/bin/env bash
# Compila o motor @smogon/calc (github.com/smogon/damage-calc, branch master) e copia
# o JavaScript gerado para calc/vendor/smogon-calc. Roda no GitHub Actions.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
WORK="${RUNNER_TEMP:-/tmp}/damage-calc"
rm -rf "$WORK"
git clone --depth 1 https://github.com/smogon/damage-calc.git "$WORK"
COMMIT=$(git -C "$WORK" rev-parse HEAD)
cd "$WORK/calc"
npm install --no-audit --no-fund --ignore-scripts
npx tsc -p .
DEST="$ROOT/calc/vendor/smogon-calc"
rm -rf "$DEST"
mkdir -p "$DEST"
( cd dist && find . -name '*.js' ! -path './test/*' -exec cp --parents {} "$DEST" \; )
cp "$WORK/LICENSE" "$DEST/LICENSE"
echo "$COMMIT" > "$DEST/COMMIT"
echo "smogon/damage-calc $COMMIT compilado em $DEST"
