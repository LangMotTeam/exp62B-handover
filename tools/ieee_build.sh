#!/bin/bash
# IEEE 版の論文を手元でコンパイルする（tectonic を使う。https://tectonic-typesetting.github.io/ の単体バイナリを PATH に置く）。
# 使い方: tools/ieee_build.sh main_ieee.tex ieee      # 英語版 → $BUILD/build_ieee/main_ieee.pdf
#         tools/ieee_build.sh main_ieee_ja.tex ieee_ja # 日本語版 → $BUILD/build_ieee_ja/（2 つ目の引数は接尾辞そのもの。"_ja" と書くと build__ja になる）
# 確認: 8 ページ（参考文献込み）を超えないこと → pdftotext -f 9 -l 9 <pdf> - | wc -l が 0、undefined の参照・引用が無いこと。
PAPER=${PAPER:-$HOME/overleaf_exp62B}; BUILD=${BUILD:-/tmp/exp62B_build}
B=$BUILD/build_${2:-ieee}; mkdir -p $B; cd $PAPER
tectonic -X compile --keep-logs --outdir $B ${1:-main_ieee.tex} >/dev/null 2>&1
n=${1:-main_ieee.tex}; n=${n%.tex}
pdfinfo $B/$n.pdf | grep Pages; grep -i "Reference.*undefined\|Citation.*undefined\|Overfull" $B/$n.log | head
echo "9 ページ目の行数: $(pdftotext -f 9 -l 9 $B/$n.pdf - 2>/dev/null | wc -l)"
