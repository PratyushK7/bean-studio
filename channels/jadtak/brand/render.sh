#!/bin/sh
# render the Jad Tak brand: sh render.sh  ->  jadtak-banner.png, jadtak-avatar.png, jadtak-logo.png
cd "$(dirname "$0")"; EDGE="/c/Program Files (x86)/Microsoft/Edge/Application/msedge.exe"; D=$(cygpath -m "$PWD")
for v in "banner 2560 1440" "avatar 1000 1000" "logo 2000 1000"; do set -- $v
  "$EDGE" --headless=new --disable-gpu --hide-scrollbars --virtual-time-budget=4000 --window-size=$2,$3 --screenshot="$(cygpath -w "$PWD")\jadtak-$1.png" "file:///$D/mark.html?v=$1" >/dev/null 2>&1; done; ls -la jadtak-*.png
