#!/bin/bash
# dist/ をローカルで配信してスクリーンショットを撮る
set -e
OUT=${1:-/workspace/plantstory-shots}
cd "$(dirname "$0")/../dist"
python3 -m http.server 8766 >/dev/null 2>&1 & PID=$!
sleep 1
shot(){ google-chrome --headless=new --no-sandbox --disable-gpu --hide-scrollbars --force-device-scale-factor=1 --window-size=$1 --virtual-time-budget=3000 --screenshot="$OUT/$2" "http://localhost:8766$3" >/dev/null 2>&1; }
shot 1280,1000 v2-top.png /
shot 1280,3500 v2-article.png /articles/nivalis-ice-pigging/
shot 390,6200 v2-article-mobile.png /articles/nivalis-ice-pigging/
kill $PID
