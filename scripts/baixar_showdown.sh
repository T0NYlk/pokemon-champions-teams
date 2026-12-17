#!/usr/bin/env bash
# Baixa só os arquivos de dados do Pokémon Showdown (nada é executado).
# Uso: bash scripts/baixar_showdown.sh <pasta-destino> [commit]
set -euo pipefail
# Opcional: um commit específico como 2º argumento (para regenerar sem trazer mudanças novas do Showdown).
DEST="${1:?pasta de destino}"
mkdir -p "$DEST/mod" "$DEST/text"
COMMIT="${2:-}"
if [ -z "$COMMIT" ]; then
  INFO=$(curl -sf https://api.github.com/repos/smogon/pokemon-showdown/commits/master)
  COMMIT=$(printf '%s\n' "$INFO" | grep '"sha"' | head -1 | cut -d'"' -f4)
fi
[ -n "$COMMIT" ] || { echo "não achei o commit do Showdown"; exit 1; }
B="https://raw.githubusercontent.com/smogon/pokemon-showdown/$COMMIT"
for f in pokedex moves abilities items typechart; do curl -sfL "$B/data/$f.ts" -o "$DEST/$f.ts"; done
for f in moves abilities items; do curl -sfL "$B/data/text/$f.ts" -o "$DEST/text/$f.ts"; done
for f in abilities conditions formats-data items learnsets moves rulesets scripts; do
  curl -sfL "$B/data/mods/champions/$f.ts" -o "$DEST/mod/$f.ts"
done
curl -sfL "$B/config/formats.ts" -o "$DEST/formats.ts"
echo "$COMMIT" > "$DEST/COMMIT"
echo "Showdown $COMMIT baixado em $DEST"
