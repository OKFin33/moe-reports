#!/bin/sh
# Download the full open-source fonts that each book's fonts/ is subset from (SIL OFL).
set -e
D="$(cd "$(dirname "$0")" && pwd)/fonts-src"
mkdir -p "$D" && cd "$D"
curl -sL -o wk-reg.ttf https://github.com/lxgw/LxgwWenKai/releases/download/v1.530/LXGWWenKai-Regular.ttf
curl -sL -o wk-med.ttf https://github.com/lxgw/LxgwWenKai/releases/download/v1.530/LXGWWenKai-Medium.ttf
curl -sL -o smiley.zip https://github.com/atelier-anchor/smiley-sans/releases/download/v2.0.1/smiley-sans-v2.0.1.zip
unzip -o -q smiley.zip SmileySans-Oblique.ttf && rm smiley.zip
ls -la "$D"
