#!/bin/bash
# Build quick-reference cards on orca (docker image physics-tex), like Book/make.sh.
#   make.sh preview mechanics/01-03   -> Cards/out/preview-mechanics-01-03.{pdf,png}
#   make.sh sheets                    -> Cards/out/sheets.pdf (8 cards per A4) + sheets-N.png
set -e
cd "$(dirname "$0")"
python3 -I build.py "$@" >/dev/null
if [ "$1" = preview ]; then STEM=preview-${2//\//-}; else STEM=sheets; fi
ssh orca 'mkdir -p ~/physics-cards/out'
scp -q preamble.tex orca:physics-cards/
scp -q out/$STEM.tex orca:physics-cards/out/
ssh orca "cd ~/physics-cards/out && for i in 1 2; do
  docker run --rm -u \$(id -u):\$(id -g) -e HOME=/tmp -v \$HOME/physics-cards:/w -w /w/out physics-tex \\
    lualatex -interaction=nonstopmode -halt-on-error $STEM.tex > build.log 2>&1 || { tail -30 build.log; exit 1; }
done"
scp -q orca:physics-cards/out/$STEM.pdf orca:physics-cards/out/$STEM.log out/
rm -f out/$STEM*.png
pdftoppm -r 200 -png out/$STEM.pdf out/$STEM
echo "pages: $(pdfinfo out/$STEM.pdf | awk '/^Pages/{print $2}')  errors: $(grep -c '^!' out/$STEM.log || true)  missing chars: $(grep -c 'Missing character' out/$STEM.log || true)  overfull boxes: $(grep -c 'Overfull' out/$STEM.log || true)"
ls out/$STEM*.png
grep -E 'CARD-(NAME|OK|OVERFULL)' out/$STEM.log | paste - - || true
M=$(grep -c 'Missing character' out/$STEM.log || true); [ "$M" != 0 ] && echo "WARNING: $M missing characters (Cyrillic in math? use \\text{})" || true
