#!/bin/sh
# Check what the build tools need and say how to get what is missing.
# Usage: tools/doctor.sh
ok=0
say() { printf '%-8s %s\n' "$1" "$2"; }
if command -v uv >/dev/null 2>&1; then say ok "uv $(uv --version 2>/dev/null | cut -d' ' -f2)"
else say missing "uv (Python runner) — https://docs.astral.sh/uv/getting-started/installation/"; ok=1; fi
CH="${CHROME_PATH:-/Applications/Google Chrome.app/Contents/MacOS/Google Chrome}"
if [ -x "$CH" ] || command -v google-chrome >/dev/null 2>&1 || command -v chromium >/dev/null 2>&1; then say ok "chrome"
else say missing "Google Chrome or Chromium (screenshots, post images); set CHROME_PATH if it is elsewhere"; ok=1; fi
if [ -d "$(dirname "$0")/fonts-src" ]; then say ok "fonts-src"
else say todo "full fonts not downloaded yet — run tools/fetch-fonts.sh"; fi
command -v pyftsubset >/dev/null 2>&1 || say note "pyftsubset comes with fonttools: the build commands run it through uv --with fonttools"
exit $ok
