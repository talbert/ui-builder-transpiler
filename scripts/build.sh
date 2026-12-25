#!/bin/zsh
# Builds UI-Builder-Monograph.html (one self-contained file) from monograph/*.md with pandoc.
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd $ROOT
for f in diagrams/*.dot; do s=${f%.dot}.svg; [[ -s $s && $s -nt $f ]] || dot -Tsvg $f -o $s 2>/dev/null || echo "dot failed: $f"; done
if [[ -d sources/youtube/lists && -d sources/youtube/transcripts/ ]]; then python3 scripts/gen_appendix_videos.py >/dev/null; else echo "skipping Appendix B generator: its inputs are not here; using the committed appB"; fi
# appE-components.md has hand-added lines ("Seen in later tests"): the generator would remove them, so it runs only on request.
if [[ -n "$REGEN_APPE" && -f tests/uibt/B1-06/catalog.json ]]; then python3 -I scripts/gen_appendix_components.py >/dev/null; else echo "Appendix E: using the committed appE (REGEN_APPE=1 makes it again)"; fi
cd monograph
files=(ch00-front.md ch01-*.md ch02-*.md ch03-*.md ch04-*.md ch05-*.md ch06-*.md ch07-*.md ch08-*.md ch09-*.md ch10-*.md ch11-*.md ch12-*.md ch13-*.md ch14-*.md ch15-*.md ch16-*.md ch17a-*.md ch17b-*.md ch17c-*.md ch18-*.md appA-*.md appB-*.md appC-*.md appD-*.md appE-*.md)
present=(); for f in $files; do [[ -f $f ]] && present+=($f); done
pandoc $present -f gfm -t html5 --standalone --toc --toc-depth=2 --embed-resources --resource-path=.:.. \
  --metadata title="ServiceNow UI Builder, Workspaces and Next Experience: a monograph" \
  --metadata lang=en -H $ROOT/scripts/style.html -o $ROOT/UI-Builder-Monograph.html 2>$ROOT/scripts/build.log
ls -la $ROOT/UI-Builder-Monograph.html; grep -c . $ROOT/scripts/build.log
