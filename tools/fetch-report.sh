#!/bin/sh
# Download a technical report PDF into a book's local source folder (not redistributed) and extract its text
# (control characters dropped, so grep reads it as text).
# Usage: tools/fetch-report.sh <book-dir> <pdf-url>
# Example: tools/fetch-report.sh books/minimax-m4 https://raw.githubusercontent.com/MiniMax-AI/MiniMax-M4/main/docs/MiniMax_M4_Technical_Report.pdf
set -e
[ $# -eq 2 ] || { echo "usage: $0 <book-dir> <pdf-url>"; exit 1; }
D="$1/production/source"; mkdir -p "$D"
curl -sL -o "$D/report.pdf" "$2"
uv run --quiet --with pypdf python -I -c "
import pypdf,sys; r=pypdf.PdfReader(sys.argv[1])
t='\n\f'.join(p.extract_text() or '' for p in r.pages)
import re; open(sys.argv[2],'w').write(re.sub(r'[\x00-\x08\x0b\x0e-\x1f]','',t))" "$D/report.pdf" "$D/report.txt" 2>/dev/null
ls -la "$D"
