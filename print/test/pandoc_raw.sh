#!/bin/sh
# Report every RawInline/RawBlock pandoc finds in the converter output (there should be none).
cd "$(dirname "$0")/../build/md" || exit 2
for f in *.md nodes/*.md reports/*.md; do
  [ -f "$f" ] || continue
  n=$(pandoc -f markdown -t native "$f" | grep -c 'RawInline\|RawBlock')
  [ "$n" = 0 ] || { echo "$f: $n raw"; pandoc -f markdown -t native "$f" | grep -A1 'RawInline\|RawBlock' | head -6; }
done
echo done
