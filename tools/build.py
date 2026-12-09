# /// script
# requires-python = ">=3.10"
# dependencies = ["pillow", "fonttools", "brotli", "pypdf", "websockets"]
# ///
"""Build helpers for a book. Run from the repository root (uv reads the dependencies above):

  uv run tools/build.py <book-dir> <command>

  fonts                 subset <book>/fonts/*.woff2 to the characters used in <book>/*.html and book.css
  art NAME [--cutout]   convert <book>/production/out/NAME.png (or .jpg, .webp) to <book>/assets/NAME.webp (cutout removes a plain white background)
  faces                 crop round-avatar faces from every <book>/assets/c-bust-*.webp into face-*.webp
  book                  bind all chapters into <book>/index.html, one chapter per page, with a pager and a contents panel
  gloss                 copy the glossary in <book>/world.md into each chapter's recap table (terms up to that chapter)
  shots [PAGE]          screenshot pages (or one, `shots 03`) into <book>/production/shots/ with Google Chrome: NN.png (1280px),
                        NN-m.png (390px phone), blank space trimmed, and NN-top.png, the first desktop screen to show someone
  single                pack the bound index.html, its stylesheet, fonts and pictures into one offline file in <book>/production/out/
  social                render <book>/social.html (post images and the link card) into <book>/production/out/social/;
                        the link card is also copied to <book>/share.png for link previews
  meta                  write link-preview tags (og:*, from <book>/source.json "site" and "description") into every chapter;
                        `book` writes them into index.html
  text                  write <book>/book.md, the book as labelled plain text for agents, and the site's llms.txt
                        (`book` does this too)
  A book's language is "lang" in <book>/source.json (zh by default). A translation is a subfolder named by its code
  (books/minimax-m4/en/, run as `build.py books/minimax-m4/en <command>`): it uses the pictures and the report one level
  up, its own fonts (templates/book.en.css), and both bound books get a language switch that keeps the chapter.

  cite                  turn each card's locator line (「报告 6.2.3，图 16」) into one link to the report, with the pages
                        worked out from <book>/production/source/report.pdf; the report URL is in <book>/source.json,
                        other sources come from the card's data-also="定位 · 页码|网址;…" (needs pypdf)
"""
import os, re, sys, glob, shutil, subprocess
TOOLS = os.path.dirname(os.path.abspath(__file__))
BOOK = OUT = None
def _chrome():
    import shutil
    mac = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
    return (os.environ.get("CHROME_PATH") or (mac if os.path.exists(mac) else None)
            or next((p for p in map(shutil.which, ("google-chrome", "google-chrome-stable", "chromium", "chromium-browser")) if p), mac))
CHROME = _chrome()

# A book's language comes from <book>/source.json "lang" (zh by default). A translation lives in a subfolder named by
# its language code (books/minimax-m4/en/) and uses the pictures one level up.
LANG = "zh"
L = {
    "zh": {"html": "zh-CN", "name": "中文", "sep": "　", "pager": "翻页", "prev": "上一章", "next": "下一章", "close": "关闭",
           "home": "← 回到 moe-reports 书架", "split": "，、：；—",
           "extra": "0123456789·…—「」『』（）？！，。：；、%–+",
           "fonts": [("wk-reg.ttf", "wk-reg.woff2"), ("wk-med.ttf", "wk-med.woff2"), ("SmileySans-Oblique.ttf", "smiley.woff2")],
           "ofl": ["OFL-LXGWWenKai.txt", "OFL-SmileySans.txt"]},
    "en": {"html": "en", "name": "EN", "sep": ": ", "pager": "Pages", "prev": "Previous chapter", "next": "Next chapter", "close": "Close",
           "home": "← Back to the moe-reports shelf", "split": ",;:—",
           "extra": "0123456789·…—–‘’“”%+",
           "fonts": [("literata.ttf", "literata.woff2"), ("fredoka.ttf", "fredoka.woff2")],
           "ofl": ["OFL-Literata.txt", "OFL-Fredoka.txt"]},
}

def _lang_of(d):
    import json
    try: return json.load(open(os.path.join(d, "source.json"), encoding="utf-8")).get("lang", "zh")
    except (OSError, ValueError): return "zh"

def other_lang():
    """(href, lang) of the same book in the other language, if it has been made: a language subfolder, or the parent."""
    for code in L:
        if code != LANG and os.path.exists(os.path.join(BOOK, code, "00.html")):
            return code + "/index.html", code
    parent = os.path.dirname(BOOK.rstrip("/"))
    if os.path.basename(BOOK.rstrip("/")) in L and os.path.exists(os.path.join(parent, "00.html")):
        return "../index.html", _lang_of(parent)  # explicit file, so it also works opened from disk
    return None

def fonts():
    src = os.path.join(TOOLS, "fonts-src")
    if not os.path.isdir(src):
        sys.exit("run tools/fetch-fonts.sh first")
    text = ""
    for f in glob.glob(os.path.join(BOOK, "*.html")) + [os.path.join(BOOK, "book.css")]:
        text += re.sub(r"<[^>]+>", "", open(f, encoding="utf-8").read())
    text += L[LANG]["extra"] + "".join(chr(c) for c in range(32, 127))
    chars = os.path.join(OUT, "chars.txt"); os.makedirs(os.path.dirname(chars), exist_ok=True)
    fdir = os.path.join(BOOK, "fonts"); os.makedirs(fdir, exist_ok=True)
    for lic in L[LANG]["ofl"]:  # the licence travels with the subsets
        if not os.path.exists(os.path.join(fdir, lic)):
            shutil.copy(os.path.join(TOOLS, "..", "templates", "fonts", lic), fdir)
    open(chars, "w").write("".join(sorted(set(text))))
    for s, d in L[LANG]["fonts"]:
        if not os.path.exists(os.path.join(src, s)): sys.exit("run tools/fetch-fonts.sh again: %s is missing" % s)
        subprocess.run([sys.executable, "-m", "fontTools.subset", os.path.join(src, s), f"--text-file={chars}", "--flavor=woff2",
                        f"--output-file={os.path.join(BOOK, 'fonts', d)}", "--layout-features=*"], check=True)
    # Smiley Sans reserves its names (SIL OFL), so the subset, a modified version, carries a name of its own.
    if LANG != "zh":
        print("fonts subset:", len(set(text)), "characters"); return
    from fontTools.ttLib import TTFont
    f = TTFont(os.path.join(BOOK, "fonts", "smiley.woff2"), recalcTimestamp=False)
    for rec in f["name"].names:
        if rec.nameID in (1, 3, 4, 6, 16, 17, 18, 21, 22):
            rec.string = {3: "DeyiSubset-Oblique", 4: "Deyi Subset Oblique", 6: "DeyiSubset-Oblique", 17: "Oblique", 18: "Deyi Subset Oblique", 22: "Oblique"}.get(rec.nameID, "Deyi Subset")
    f.save(os.path.join(BOOK, "fonts", "smiley.woff2"))
    print("fonts subset:", len(set(text)), "characters")

def art(name, cutout=False, maxw=1600):
    from PIL import Image, ImageDraw, ImageFilter
    src = next((os.path.join(OUT, name + e) for e in (".png", ".jpg", ".jpeg", ".webp") if os.path.exists(os.path.join(OUT, name + e))), None)
    if not src: sys.exit("no %s.png (or .jpg, .webp) in %s" % (name, OUT))
    im = Image.open(src).convert("RGB"); w, h = im.size
    if cutout:
        mask = im.copy()
        for seed in [(0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1), (w // 2, 0), (w // 2, h - 1)]:
            ImageDraw.floodfill(mask, seed, (255, 0, 255), thresh=28)
        m = Image.new("L", (w, h), 255); mp, mm = mask.load(), m.load()
        for y in range(h):
            for x in range(w):
                if mp[x, y] == (255, 0, 255): mm[x, y] = 0
        im = im.convert("RGBA"); im.putalpha(m.filter(ImageFilter.GaussianBlur(0.8)))
        maxw = 700
    if im.width > maxw: im = im.resize((maxw, int(im.height * maxw / im.width)), Image.LANCZOS)
    im.save(os.path.join(BOOK, "assets", name + ".webp"), "WEBP", quality=88, method=6)
    print("wrote", os.path.join(BOOK, "assets", name + ".webp"))

def faces():
    from PIL import Image
    for p in glob.glob(os.path.join(BOOK, "assets", "c-bust-*.webp")):
        n = os.path.basename(p)[7:-5]; im = Image.open(p).convert("RGBA"); W, H = im.size
        bg = Image.new("RGBA", im.size, (255, 255, 255, 255)); bg.alpha_composite(im); im = bg.convert("RGB")  # a cut-out bust gets a white face circle, not black
        s = 0.40 * W; cx, cy = 0.5 * W, 0.205 * H
        im.crop((int(cx - s / 2), int(cy - s / 2), int(cx + s / 2), int(cy + s / 2))).resize((240, 240), Image.LANCZOS) \
          .save(os.path.join(BOOK, "assets", "face-%s.webp" % n), "WEBP", quality=88, method=6)
        print("face", n)

def share(title, page):
    """Link-preview tags for a page (shown when its address is pasted into X and the like), from <book>/source.json."""
    import json, html as H
    cfg = json.load(open(os.path.join(BOOK, "source.json"), encoding="utf-8"))
    site, desc = cfg.get("site"), cfg.get("description", "")
    if not site:
        return ""
    url = site + ("" if page == "index.html" else page)
    tags = [("og:type", "website"), ("og:title", title), ("og:description", desc), ("og:url", url),
            ("og:image", site + "share.png"), ("og:image:width", "1200"), ("og:image:height", "630")]
    return "\n".join(['<!-- share -->', '<meta name="description" content="%s">' % H.escape(desc)]
                     + ['<meta property="%s" content="%s">' % (k, H.escape(v)) for k, v in tags]
                     + ['<meta name="twitter:card" content="summary_large_image">', '<!-- /share -->'])

def meta():
    for p in sorted(glob.glob(os.path.join(BOOK, "[0-9][0-9].html"))):
        s = open(p, encoding="utf-8").read()
        s = re.sub(r"\n<!-- share -->.*?<!-- /share -->", "", s, flags=re.S)
        title = re.search(r"<title>(.*?)</title>", s).group(1).replace("　", " ")
        s = s.replace("</title>\n", "</title>\n%s\n" % share(title, os.path.basename(p)), 1)
        open(p, "w", encoding="utf-8").write(s)
        print("meta", os.path.basename(p))

def home_link():
    """A way back from the book to the project's home page (source.json "home"), shown under the contents."""
    import json, html as H
    home = json.load(open(os.path.join(BOOK, "source.json"), encoding="utf-8")).get("home")
    return '\n  <a class="toc-home" href="%s">%s</a>' % (H.escape(home), L[LANG]["home"]) if home else ""

_sizes = {}
def sized(src):
    """width/height attributes for a picture under the book, read from the file."""
    path = os.path.join(BOOK, src)
    if src.startswith(("http", "data:")) or not os.path.exists(path):
        return ""
    if src not in _sizes:
        from PIL import Image
        with Image.open(path) as im:
            _sizes[src] = im.size
    return 'width="%d" height="%d" ' % _sizes[src]

def book():
    """Bind NN.html chapters into one page-turning index.html (chapter scripts kept, the #open helper dropped)."""
    import html as H
    leaves, toc, scripts, series = [], [], [], ""
    for p in sorted(glob.glob(os.path.join(BOOK, "[0-9][0-9].html"))):
        n = os.path.basename(p)[:2]; s = open(p, encoding="utf-8").read()
        title = re.search(r"<title>(.*?)</title>", s).group(1).split(" · ")
        series = series or title[1].strip()
        label, name = (title[0].split(L[LANG]["sep"], 1) + [""])[:2]
        kv = re.search(r'<div class="kv"><img src="([^"]+)"', s)
        chap = re.search(r'<div class="chap">(.*?)</div>', s)
        parts = [x.strip() for x in (chap.group(1) if chap else label).split("·")]
        short = parts[-1] if len(parts) > 1 else ""  # pager: the chapter's short name, e.g. 预训练
        body = s[s.index("<body>") + 6:s.index("</body>")]
        for js in re.findall(r"<script>(.*?)</script>", body, flags=re.S):
            js = re.sub(r'if\(location\.hash==="#open"\).*?\n', "", js).strip()
            if js: scripts.append(js)
        body = re.sub(r"\s*<script>.*?</script>\s*", "\n", body, flags=re.S)
        body = re.sub(r'href="(\d\d)\.html"', r'href="#\1"', body)
        # every picture gets its size, so the page keeps its place while the picture is on its way; the first
        # chapter's cover is fetched at once, everything else lazily (the script below loads the open chapter
        # in full and fetches the neighbouring chapters in the background)
        body = re.sub(r'<img ([^>]*?)src="([^"]+)"', lambda m: '<img %s%ssrc="%s"' % (
            m.group(1), "" if "width=" in m.group(1) else sized(m.group(2)), m.group(2)), body)
        first = not leaves
        body = body.replace("<img ", '<img loading="lazy" ')
        if first and kv:
            body = re.sub(r'<img loading="lazy" ((?:width="\d+" height="\d+" )?src="%s")' % re.escape(kv.group(1)), r'<img fetchpriority="high" \1', body, count=1)
        leaves.append('<article class="leaf" id="c%s" data-title="%s" data-label="%s" data-short="%s" hidden>%s</article>' % (
            n, H.escape(title[0].strip()), H.escape(label.strip()), H.escape(short), body))
        topic = parts[-1] if len(parts) > 2 else ""  # contents: 「第一章 · 读书 · 预训练」 adds 「 · 预训练」 after the title
        toc.append('<li><a href="#%s">%s<span><small>%s</small>%s%s</span></a></li>' % (
            n, '<img loading="lazy" src="%s" alt="">' % kv.group(1) if kv else "", H.escape(label), H.escape(name),
            '<em> · %s</em>' % H.escape(topic) if topic else ""))
    other = other_lang()
    alt = ('<link rel="alternate" hreflang="%s" href="index.html">\n<link rel="alternate" hreflang="%s" href="%s">' % (
        L[LANG]["html"], L[other[1]]["html"], other[0])) if other else ""
    switch = ""
    if other:  # a two-way switch, Chinese on the left and English on the right; the current side is marked
        opts = {LANG: '<span class="opt on" lang="%s" aria-current="true">%s</span>' % (L[LANG]["html"], L[LANG]["name"]),
                other[1]: '<a class="opt" href="%s" hreflang="%s" lang="%s">%s</a>' % (other[0], L[other[1]]["html"], L[other[1]]["html"], L[other[1]]["name"])}
        switch = '<nav class="lang" aria-label="Language / 语言" data-side="%s">%s%s<i class="thumb"></i></nav>' % (
            "l" if LANG == "zh" else "r", opts.get("zh", ""), opts.get("en", ""))
    page = """<!doctype html>
<html lang="%(html)s">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>%(series)s</title>
%(share)s%(alt)s
<link rel="stylesheet" href="book.css">
<noscript><style>.leaf[hidden]{display:block!important}.pager{display:none}</style></noscript>
</head>
<body class="bound">
<!-- 由 tools/build.py book 从各章生成，不要手改 -->
%(switch)s%(leaves)s
<nav class="pager" aria-label="%(pager)s">
  <button class="pg-prev" aria-label="%(prev)s">‹</button>
  <button class="pg-toc"><small class="pg-label"></small><span class="pg-name"></span></button>
  <button class="pg-next" aria-label="%(next)s">›</button>
</nav>
<div class="toc" hidden><div class="toc-in">
  <div class="toc-head"><span>%(series)s</span><button class="toc-close" aria-label="%(close)s">×</button></div>
  <ol>%(toc)s</ol>%(home)s
</div></div>
<script>
(function(){
  const leaves=[...document.querySelectorAll(".leaf")], toc=document.querySelector(".toc"), key="bound:"+location.pathname;
  const $=s=>document.querySelector(s); let cur=-1;
  const idle=window.requestIdleCallback||(f=>setTimeout(f,300));
  function warm(l){ // fetch a chapter's pictures in the background, so turning to it shows them at once
    if(!l||l.dataset.warm)return; l.dataset.warm=1;
    l.querySelectorAll("img").forEach(im=>{const p=new Image(); p.src=im.getAttribute("src")});
  }
  function show(i,keepScroll){
    i=Math.max(0,Math.min(leaves.length-1,i)); if(i===cur)return;
    leaves.forEach((l,k)=>l.hidden=k!==i); cur=i; const l=leaves[i];
    const pics=[...l.querySelectorAll("img")]; pics.forEach(im=>{im.loading="eager"});
    Promise.all(pics.map(im=>im.complete?0:new Promise(r=>{im.addEventListener("load",r,{once:true});im.addEventListener("error",r,{once:true})})))
      .then(()=>idle(()=>{warm(leaves[i+1]);warm(leaves[i-1])}));
    document.title=l.dataset.title+" · %(series)s";
    $(".pg-label").textContent=l.dataset.short?l.dataset.label:""; $(".pg-name").textContent=l.dataset.short||l.dataset.label;
    $(".pg-prev").disabled=i===0; $(".pg-next").disabled=i===leaves.length-1;
    if(location.hash!=="#"+l.id.slice(1))history.replaceState(null,"","#"+l.id.slice(1));
    try{localStorage.setItem(key,i)}catch(e){}
    document.querySelectorAll(".toc a").forEach((a,k)=>a.classList.toggle("on",k===i));
    if(!keepScroll)window.scrollTo(0,0); toc.hidden=true;
  }
  const fromHash=()=>leaves.findIndex(l=>"#"+l.id.slice(1)===location.hash);
  let start=fromHash(); if(start<0){try{start=+localStorage.getItem(key)||0}catch(e){start=0}}
  show(start,false);
  addEventListener("hashchange",()=>{const i=fromHash(); if(i>=0)show(i)});
  $(".pg-prev").onclick=()=>show(cur-1); $(".pg-next").onclick=()=>show(cur+1);
  $(".pg-toc").onclick=()=>{toc.hidden=false}; $(".toc-close").onclick=()=>{toc.hidden=true};
  toc.onclick=e=>{if(e.target===toc)toc.hidden=true};
  document.querySelectorAll(".leaf .next").forEach(b=>{if(!b.querySelector("a")){b.classList.add("go");b.onclick=()=>show(cur+1)}});
  addEventListener("keydown",e=>{if(e.metaKey||e.ctrlKey||e.altKey)return;
    if(e.key==="ArrowRight")show(cur+1); else if(e.key==="ArrowLeft")show(cur-1); else if(e.key==="Escape")toc.hidden=true});
  let t0=null; addEventListener("touchstart",e=>{const t=e.touches[0]; t0=(t.clientX>30&&t.clientX<innerWidth-30)?[t.clientX,t.clientY]:null},{passive:true});
  addEventListener("touchend",e=>{if(!t0)return; const t=e.changedTouches[0],dx=t.clientX-t0[0],dy=t.clientY-t0[1]; t0=null;
    if(Math.abs(dx)>90&&Math.abs(dy)<50)show(cur+(dx<0?1:-1))},{passive:true});
  if(location.search.includes("open"))document.querySelectorAll("details").forEach(d=>d.open=true);
  // Language switch: keep the reader at the same place. The two editions have the same blocks in the same order,
  // so remember which block is at the top of the screen, slide the thumb, and open the other edition there.
  const blocks=l=>[...l.querySelectorAll(".leaf > :not(main):not(.col), .leaf main > *, .leaf .col > *")].filter(b=>b.offsetParent);
  const sw=$(".lang a");
  if(sw){
    sw.addEventListener("click",e=>{
      e.preventDefault(); const l=leaves[cur], bs=blocks(l);
      const k=Math.max(0,bs.findIndex(b=>b.getBoundingClientRect().bottom>80));
      try{sessionStorage.setItem("lang-at",JSON.stringify({c:l.id,k:k,y:bs[k]?bs[k].getBoundingClientRect().top:0}))}catch(_){}
      const go=()=>location.href=sw.getAttribute("href").split("#")[0]+location.hash;
      $(".lang").classList.add("flip");
      ("onpagereveal" in window)?go():setTimeout(go,170); // with cross-page view transitions the browser animates it
    });
  }
  try{const at=JSON.parse(sessionStorage.getItem("lang-at")||"null"); sessionStorage.removeItem("lang-at");
    if(at&&leaves[cur]&&leaves[cur].id===at.c){
      let y=-1; const place=()=>{if(y>=0&&Math.abs(scrollY-y)>2)return; // the reader has moved on: leave them be
        const b=blocks(leaves[cur])[at.k]; if(b){window.scrollTo(0,b.getBoundingClientRect().top+scrollY-at.y); y=scrollY}};
      place(); if(document.fonts)document.fonts.ready.then(place); addEventListener("load",place,{once:true}); // fonts reflow the text
    }}catch(_){}
})();
%(scripts)s
</script>
</body>
</html>
""" % {"series": series, "share": share(series, "index.html"), "home": home_link(), "html": L[LANG]["html"], "alt": alt and "\n" + alt,
       "switch": switch and switch + "\n", "pager": L[LANG]["pager"], "prev": L[LANG]["prev"], "next": L[LANG]["next"], "close": L[LANG]["close"], "leaves": "\n".join(leaves), "toc": "".join(toc),
       "scripts": "\n".join("(function(){%s})();" % j for j in scripts)}
    open(os.path.join(BOOK, "index.html"), "w", encoding="utf-8").write(page)
    print("bound", len(leaves), "chapters into", os.path.join(BOOK, "index.html"))
    text()

def single():
    """One self-contained HTML file: stylesheet, fonts and pictures inlined, so it opens offline from anywhere."""
    import base64, mimetypes
    page = open(os.path.join(BOOK, "index.html"), encoding="utf-8").read()
    def data(rel):
        path = os.path.join(BOOK, rel)
        kind = {".woff2": "font/woff2", ".webp": "image/webp"}.get(os.path.splitext(rel)[1]) or mimetypes.guess_type(rel)[0]
        return "data:%s;base64,%s" % (kind, base64.b64encode(open(path, "rb").read()).decode())
    page = re.sub(r'\n?<nav class="lang".*?</nav>|\n?<link rel="alternate"[^>]*>', "", page)  # one language per offline file
    missing = sorted({r for r in re.findall(r'src="((?:\.\./)*assets/[^"]+)"', page) if not os.path.exists(os.path.join(BOOK, r))})
    if missing: sys.exit("pictures not there yet (make them or take their <img> out): " + ", ".join(missing))
    def sheet(path):  # the stylesheet with its @imports inlined, every url() relative to the book folder
        base, css = os.path.dirname(path), open(path, encoding="utf-8").read()
        css = re.sub(r"url\(([^)\"']+)\)", lambda m: m.group(0) if m.group(1).startswith("data:")
                     else "url(%s)" % os.path.relpath(os.path.normpath(os.path.join(base, m.group(1))), BOOK), css)
        return re.sub(r'@import\s+url\(([^)]+)\)\s*;', lambda m: sheet(os.path.join(BOOK, m.group(1))), css)
    css = sheet(os.path.join(BOOK, "book.css"))
    css = re.sub(r"url\(([^)\"']+)\)", lambda m: "url(%s)" % data(m.group(1)), css)
    page = page.replace('<link rel="stylesheet" href="book.css">', "<style>\n%s\n</style>" % css)
    # pictures go straight into src, so the file still shows them where scripts don't run (some phone previews)
    cache = {}
    page = re.sub(r'src="((?:\.\./)*assets/[^"]+)"', lambda m: 'src="%s"' % cache.setdefault(m.group(1), data(m.group(1))), page)
    left = re.findall(r'(?:src|href)="(?!data:|https?:|#|mailto:)([^"]+)"', page)
    if left: sys.exit("not inlined: %s" % sorted(set(left)))
    name = os.path.basename(BOOK.rstrip("/"))
    if name in L: name = os.path.basename(os.path.dirname(BOOK.rstrip("/"))) + "-" + name  # a translation: minimax-m4-en.html
    out = os.path.join(OUT, name + ".html"); os.makedirs(OUT, exist_ok=True)
    open(out, "w", encoding="utf-8").write(page)
    print("packed", out, "%.1f MB" % (os.path.getsize(out) / 1e6))

def pagemap(pdf):
    """Report page of every numbered section, figure, table and appendix, found by reading the PDF page by page."""
    import logging, pypdf
    logging.disable(logging.CRITICAL)
    m, refs = {}, False  # appendix headings count only after the "Appendix" heading
    for i, text in enumerate((p.extract_text() or "") for p in pypdf.PdfReader(pdf).pages):
        # contents pages, including ones that continue without a "Contents" heading (dot leaders give them away)
        if "Contents" in text[:300] or len(re.findall(r"(?:\. ){4,}", text)) >= 3:
            continue
        for line in text.split("\n"):
            s = line.strip()
            refs = refs or s == "Appendix"
            g = re.match(r"^(\d+(?:\.\d+){0,3})\.?\s+[A-Z][A-Za-z]", s)
            if g and 1 <= int(g.group(1).split(".")[0]) <= 12:
                m.setdefault(g.group(1), i + 1)
            g = re.match(r"^([A-H](?:\.\d+){0,2})\.?\s+[A-Z][A-Za-z]", s)
            if g and refs:
                m.setdefault("附录 " + g.group(1), i + 1)
        for g in re.finditer(r"(Figure|Table)\s*(\d+)\s*[|:]", text):
            m.setdefault(("图 " if g.group(1) == "Figure" else "表 ") + g.group(2), i + 1)
    m["摘要"], m["_last"] = 1, len(pypdf.PdfReader(pdf).pages)
    return m

def locate(line, m):
    """Pages for a locator line such as 「报告引言、6.2.3–6.2.5，图 16、图 17」; unknown items stop the build."""
    pages, nxt = set(), lambda k: min([v for kk, v in m.items() if (kk[0].isdigit() or kk.startswith("附录")) and v > m[k]] + [m["_last"] + 1]) - 1
    s = re.sub(r"第\s*(\d+)\s*节引言", r"\1", line)
    s = re.sub(r"第\s*(\d+)\s*节全文", r"\1全文", s)
    s = re.sub(r"第\s*(\d+)\s*节", r"\1", s)
    s = s.replace("引言", "1").replace("目录", "").replace("及其引用", "")
    s = re.sub(r"\d+(?:\.\d+)+\s*脚注\s*\d+", "", s)
    for g in re.finditer(r"(图|表)\s*(\d+)(?:\s*[–-]\s*(\d+))?", s):
        for n in range(int(g.group(2)), int(g.group(3) or g.group(2)) + 1):
            pages.add(m[g.group(1) + " " + str(n)])
    s = re.sub(r"(图|表)\s*\d+(?:\s*[–-]\s*\d+)?", "", s)
    for g in re.finditer(r"附录\s*([A-H](?:\.\d+)*)", s):  # 附录 B or 附录 B.3
        if "附录 " + g.group(1) not in m:
            sys.exit("no page for %r in %r" % ("附录 " + g.group(1), line))
        pages.add(m["附录 " + g.group(1)])
    s = re.sub(r"附录\s*[A-H](?:\.\d+)*", "", s)
    if "摘要" in s:
        pages.add(1)
    for g in re.finditer(r"(\d+(?:\.\d+)*)(?:\s*[–-]\s*(\d+(?:\.\d+)*))?(全文)?", s):
        a, b, whole = g.group(1), g.group(2), g.group(3)
        if a not in m or (b and b not in m):
            sys.exit("no page for %r in %r" % (b if a in m else a, line))
        pages.update(range(m[a], (nxt(b) if b else nxt(a) if whole else m[a]) + 1))
    return sorted(pages)

def _loc_en(s):
    """An English locator (「Report §6.2.3, Fig. 16, Table 2, App. B.3 · p. 36」) in the words locate() reads."""
    for a, b in [(r"\bApp(?:endix|\.)\s*", "附录 "), (r"\bFig(?:ure|s?\.)\s*", "图 "), (r"\bTables?\s*", "表 "),
                 (r"\bAbstract\b", "摘要"), (r"\bIntro(?:duction)?\b", "引言"), (r"\s+in full\b", "全文"),
                 (r"\bfootnote\s*", "脚注 "), (r"\band\b", ","), ("§", "")]:
        s = re.sub(a, b, s)
    return s

def pagelabel(pages):
    runs = []
    for p in pages:
        if runs and p == runs[-1][1] + 1: runs[-1][1] = p
        else: runs.append([p, p])
    words = ["%d" % a if a == b else "%d–%d" % (a, b) for a, b in runs]
    if LANG == "en":
        return ("p. " if len(pages) == 1 else "pp. ") + ", ".join(words[:4]) + ("" if len(words) <= 4 else ", etc.")
    return "第 %s 页" % ("、".join(words) if len(words) <= 4 else "、".join(words[:3])) + ("" if len(words) <= 4 else "等")

def cite():
    import json, html as H
    cfg = json.load(open(os.path.join(BOOK, "source.json"), encoding="utf-8"))
    pdf = os.path.join(BOOK, "production", "source", "report.pdf")
    if not os.path.exists(pdf) and os.path.basename(BOOK.rstrip("/")) in L:  # a translation cites the original's copy
        pdf = os.path.join(os.path.dirname(BOOK.rstrip("/")), "production", "source", "report.pdf")
    m = pagemap(pdf)
    def link(label, url):
        return '<a href="%s" target="_blank" rel="noopener">%s</a>' % (H.escape(url), label)
    def card(c):
        c = c.group(0)
        small = re.search(r"<small>(.*?)</small>", c)
        loc = re.sub(r"<[^>]+>", "", small.group(1)).split("；")[0].split(" · ")[0].strip()
        if loc.startswith("报告") or loc.startswith("Report"):
            pages = locate(loc[2:] if loc.startswith("报告") else _loc_en(loc[6:]), m)
            parts = [link(loc + (" · " + pagelabel(pages) if pages else ""), cfg["report"])]
        else:
            parts = [H.escape(loc)]
        also = re.search(r'data-also="([^"]*)"', c)
        for item in ([x for x in also.group(1).split(";") if x.strip()] if also else []):
            label, url = item.split("|")
            parts.append(link(label, url))
        return c[:small.start()] + "<small>%s</small>" % ("；" if LANG == "zh" else "; ").join(parts) + c[small.end():]
    for p in sorted(glob.glob(os.path.join(BOOK, "[0-9][0-9].html"))):
        s = open(p, encoding="utf-8").read()
        s2, n = re.subn(r'<details class="note"[^>]*>.*?</div></details>', card, s, flags=re.S)
        if s2 != s: open(p, "w", encoding="utf-8").write(s2)
        print("cite", os.path.basename(p), n, "cards")

def social():
    """Render <book>/social.html with Chrome over the DevTools protocol. Each <section data-name data-w data-h data-out>
    becomes production/out/social/NAME.png, data-out pixels wide. An <img data-page="03.html" data-sel="figure"> is
    filled with a 390px-wide phone screenshot of that element of that chapter; data-text picks the first match whose
    text contains it, data-until extends the clip to a later element (data-until-text narrows it), data-open opens
    every card first, data-pad adds space above and below (default 6), data-max caps the height."""
    import asyncio, json, shutil, socket, tempfile, time, base64, urllib.request
    import websockets
    src = os.path.join(BOOK, "social.html")
    if not os.path.exists(src):
        sys.exit("no social.html in the book yet: copy templates/social.html there and pick the frames")
    out = os.path.join(OUT, "social"); os.makedirs(out, exist_ok=True)
    tmp = tempfile.mkdtemp(prefix="social-")
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0)); port = s.getsockname()[1]
    chrome = subprocess.Popen([CHROME, "--headless=new", f"--remote-debugging-port={port}", f"--user-data-dir={tmp}/profile",
                               "--allow-file-access-from-files", "--hide-scrollbars", "about:blank"],
                              stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    ws_url = None
    for _ in range(100):
        try:
            pages = json.load(urllib.request.urlopen(f"http://127.0.0.1:{port}/json/list"))
            ws_url = next(p["webSocketDebuggerUrl"] for p in pages if p["type"] == "page"); break
        except Exception:
            time.sleep(0.1)
    if not ws_url:
        chrome.kill(); sys.exit("could not start Chrome at " + CHROME)

    async def run():
        async with websockets.connect(ws_url, max_size=None) as ws:
            seq = 0
            async def send(method, params=None):
                nonlocal seq
                seq += 1; mine = seq
                await ws.send(json.dumps({"id": mine, "method": method, "params": params or {}}))
                while True:
                    m = json.loads(await ws.recv())
                    if m.get("id") == mine:
                        return m
            async def js(expr):
                m = await send("Runtime.evaluate", {"expression": expr, "returnByValue": True, "awaitPromise": True})
                if m["result"].get("exceptionDetails"):
                    raise SystemExit(m["result"]["exceptionDetails"].get("exception", {}).get("description", expr))
                return m["result"]["result"].get("value")
            async def load(path, width, scale):
                await send("Emulation.setDeviceMetricsOverride", {"width": width, "height": 900, "deviceScaleFactor": scale, "mobile": width < 600})
                await send("Page.navigate", {"url": "file://" + path})
                await asyncio.sleep(1.5)
                await js("document.fonts.ready.then(() => Promise.all([...document.images].map(i => i.decode().catch(() => 0)))).then(() => 1)")
            async def shot(clip, path):
                m = await send("Page.captureScreenshot", {"format": "png", "captureBeyondViewport": True, "clip": dict(clip, scale=1)})
                open(path, "wb").write(base64.b64decode(m["result"]["data"]))
            await send("Page.enable")
            # 1. the pieces each section asks for, cut from the chapters at phone width
            await load(src, 1300, 1)
            pieces = await js('[...document.querySelectorAll("img[data-page]")].map(i => ({ ...i.dataset }))')
            for n, p in enumerate(pieces):
                await load(os.path.join(BOOK, p["page"]), 390, 3)
                if "open" in p:
                    await js('document.querySelectorAll("details").forEach(d => d.open = true); 1'); await asyncio.sleep(0.3)
                clip = await js("""(() => {
                  const pick = (sel, text, after) => [...document.querySelectorAll(sel)].find(e =>
                    (!text || e.textContent.includes(text)) && (after == null || e.getBoundingClientRect().top + scrollY >= after));
                  const y = (e, edge) => e.getBoundingClientRect()[edge] + scrollY;
                  const a = pick(%(sel)s, %(text)s);
                  if (!a) throw new Error("not found: " + %(sel)s + " " + %(text)s);
                  const b = %(until)s ? pick(%(until)s, %(untilText)s, y(a, "top")) : a;
                  if (!b) throw new Error("not found: " + %(until)s);
                  const h = y(b, "bottom") - y(a, "top") + 2 * %(pad)s;
                  return { x: 0, y: y(a, "top") - %(pad)s, width: 390, height: Math.min(h, %(max)s) };
                })()""" % {k: json.dumps(v) for k, v in dict(sel=p["sel"], text=p.get("text", ""), until=p.get("until", ""),
                           untilText=p.get("untilText", ""), pad=float(p.get("pad", 6)), max=float(p.get("max", 1e9))).items()})
                await shot(clip, os.path.join(tmp, f"piece-{n}.png"))
            # 2. fill them in and render each section at its own size
            await load(src, 1300, 1)
            await js('(() => { [...document.querySelectorAll("img[data-page]")].forEach((i, n) => i.src = %s + "/piece-" + n + ".png"); return 1; })()' % json.dumps("file://" + tmp))
            await js("Promise.all([...document.images].map(i => i.decode().catch(() => 0))).then(() => 1)")
            for s in await js('[...document.querySelectorAll("section[data-name]")].map(s => ({ ...s.dataset }))'):
                w = float(s["w"])
                await send("Emulation.setDeviceMetricsOverride", {"width": 1300, "height": 900, "deviceScaleFactor": float(s.get("out", s["w"])) / w, "mobile": False})
                await asyncio.sleep(0.2)
                r = await js("""(() => { const r = document.querySelector('section[data-name=%s]').getBoundingClientRect();
                  return { x: r.left + scrollX, y: r.top + scrollY, width: r.width, height: r.height }; })()""" % json.dumps(s["name"]))
                path = os.path.join(out, s["name"] + ".png"); await shot(r, path); print("social", path)
    try:
        asyncio.run(run())
    finally:
        chrome.kill(); time.sleep(0.3); shutil.rmtree(tmp, ignore_errors=True)
    shutil.copy(os.path.join(out, "link-card.png"), os.path.join(BOOK, "share.png"))

def gloss():
    rows = []
    for line in open(os.path.join(BOOK, "world.md"), encoding="utf-8"):
        m = re.match(r"\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|\s*(序章|终章|Prologue|Epilogue|第\s*(\d+)\s*章|Chapter\s*(\d+))\s*\|", line)
        if m:
            n = 0 if m.group(3) in ("序章", "Prologue") else 99 if m.group(3) in ("终章", "Epilogue") else int(m.group(4) or m.group(5))
            rows.append((m.group(1), m.group(2), n))
    for p in sorted(glob.glob(os.path.join(BOOK, "[0-9][0-9].html"))):
        n = int(os.path.basename(p)[:2]); s = open(p, encoding="utf-8").read()
        body = "".join("\n    <tr><td>%s</td><td>%s</td></tr>" % (a, b) for a, b, k in rows if k <= n)
        new = re.sub(r'(<table class="gloss">).*?(\s*</table>)', lambda m: m.group(1) + body + m.group(2), s, count=1, flags=re.S)
        if new != s: open(p, "w", encoding="utf-8").write(new); print("gloss", os.path.basename(p))

def _trim(png, top=None):
    """Cut the blank space under the page off a screenshot; with top, also save its first screen to that file."""
    from PIL import Image, ImageChops
    im = Image.open(png).convert("RGB"); w, h = im.size
    box = ImageChops.difference(im, Image.new("RGB", im.size, im.getpixel((w - 1, h - 1)))).getbbox()
    if box: im = im.crop((0, 0, w, min(h, box[3] + 40)))
    im.save(png)
    if top: im.crop((0, 0, w, min(im.size[1], 1600))).save(top)

def shots(page=None):
    """NN.png (1280px) and NN-m.png (390px phone), blank space trimmed, plus NN-top.png, the first desktop screen."""
    import tempfile
    d = os.path.join(BOOK, "production", "shots"); os.makedirs(d, exist_ok=True)
    if page and not page.endswith(".html"): page += ".html"  # `shots 07` means 07.html
    pages = [os.path.join(BOOK, page)] if page else sorted(p for p in glob.glob(os.path.join(BOOK, "*.html")) if not p.endswith("social.html"))
    for p in pages:
        out = os.path.join(d, os.path.basename(p).replace(".html", ".png"))
        with tempfile.TemporaryDirectory() as tmp:  # own Chrome profile per run, so parallel runs don't collide
            # Desktop at 1280px; phone at 390px through an iframe (headless Chrome won't lay out a window that narrow).
            phone = os.path.join(tmp, "phone.html")
            open(phone, "w").write('<body style="margin:0"><iframe src="file://%s" style="width:390px;height:14000px;border:0"></iframe>' % p)
            for url, size, o in [("file://" + p, "1280,14000", out), ("file://" + phone, "390,14000", out[:-4] + "-m.png")]:
                subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--virtual-time-budget=4000",
                                "--allow-file-access-from-files", f"--user-data-dir={tmp}/profile", f"--window-size={size}",
                                f"--screenshot={o}", url], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                _trim(o, out[:-4] + "-top.png" if o == out else None)
                print("shot", o)

LEGEND = """这是给 agent 读的文本版，由网页版逐页转出，内容和网页版一致。每行开头的方括号说明这段文字是什么：

- [正文]：主角的第一人称自述，书的主线。[正文·要点] 是一节里那句「原来如此」。
- [台词]：主角在正文旁的插话，管情绪和笑点；[吐槽] 是台词下面的小字。
- [场景]、[场景台词 · 谁]：夜色场景里的交代，和别的角色说的话。
- [图]：插图的文字描述；[图中台词]、[图注] 是插图上的字。[示意图]：示意图里的文字。
- [卡片] 问题（出处）……[卡片完]：网页上默认收起的卡片。机制、数字和报告细节在这里，出处写明报告的节、图和页码。
- [前情提要]、[对照表]：章首的回顾，对照表是书里的说法和真实概念的对应。
- [页尾出处]：本章的出处、虚构声明和署名。[下一章]：章末预告。

只要主线，取 [正文] 和 [正文·要点] 两种行。事实以卡片为准，数字是报告方自报的；角色、对手和台词是虚构的。"""

LEGEND_EN = """This is the agent-readable edition, converted page by page from the web edition; the content is the same. The bracket at the start of each line says what the text is:

- [Narration]: the narrator's first-person account, the main line of the book. [Narration·Key] is a section's "aha" sentence.
- [Aside]: the narrator's remark beside the text, for feeling and jokes; [Quip] is the small print under it.
- [Scene], [Line · who]: what happens in a night scene, and what another character says.
- [Picture]: a description of an illustration; [Picture line] and [Caption] are words on it. [Diagram]: the text in a diagram.
- [Card] question (source) … [End card]: a card folded shut on the web page. Mechanisms, numbers and report details are here, with the report's section, figure and page.
- [Recap], [Glossary]: the chapter opening; the glossary maps the book's words to the real concepts.
- [Notes]: the chapter's sources, fiction notice and credits. [Next]: the teaser for the next chapter.

For the main line only, take the [Narration] and [Narration·Key] lines. Facts follow the cards; the numbers are the publisher's own; the characters, the antagonist and their lines are fiction."""

# labels as written by _walk, and their English
LABELS_EN = [("[正文·要点]", "[Narration·Key]"), ("[正文]", "[Narration]"), ("[台词]", "[Aside]"), ("[吐槽]", "[Quip]"),
             ("[场景台词", "[Line"), ("[场景]", "[Scene]"), ("[图中台词]", "[Picture line]"), ("[图注]", "[Caption]"),
             ("[示意图]", "[Diagram]"), ("[图]", "[Picture]"), ("[卡片完]", "[End card]"), ("[卡片]", "[Card]"),
             ("[前情提要]", "[Recap]"), ("[对照表]", "[Glossary]"), ("[页尾出处]", "[Notes]"), ("[下一章]", "[Next]"),
             ("[其他]", "[Other]"), ("（出处：", " (source: "), ("（说明）", "(Note) "), ("  要点：", "  Key: ")]

def _english(line):
    for a, b in LABELS_EN:
        if a in line: line = line.replace(a, b)
    return line.replace("）", ")") if "(source: " in line else line

def _tree(src):
    from html.parser import HTMLParser
    class N:
        def __init__(s, tag, attrs, up): s.tag, s.a, s.up, s.kids = tag, dict(attrs), up, []
        def has(s, c): return c in (s.a.get("class") or "").split()
    class P(HTMLParser):
        def __init__(s): super().__init__(convert_charrefs=True); s.root = s.cur = N("root", {}, None)
        def handle_starttag(s, t, a):
            n = N(t, a, s.cur); s.cur.kids.append(n)
            if t not in ("img", "br", "meta", "link", "hr", "input", "source", "wbr"): s.cur = n
        def handle_endtag(s, t):
            n = s.cur
            while n is not None and n.tag != t: n = n.up
            if n is not None and n.up is not None: s.cur = n.up
        def handle_data(s, d): s.cur.kids.append(d)
    p = P(); p.feed(src); return p.root

def _txt(n, spaced=False):
    """Visible text. spaced puts a space between element children (lists, diagrams), not inside running prose."""
    if isinstance(n, str): return n
    if n.tag in ("script", "style") or n.has("open"): return ""
    if n.tag == "br": return "" if LANG == "zh" else " "  # a line break inside a Chinese title joins, an English one spaces
    if n.tag == "sup": return "^" + "".join(_txt(k) for k in n.kids)
    j = " " if spaced else ""
    return j.join(_txt(k, spaced) for k in n.kids)

def _clean(t): return re.sub(r"\s+", " ", t).strip()

def _find(n, pred):
    out = []
    def go(x):
        if isinstance(x, str): return
        if pred(x): out.append(x)
        for k in x.kids: go(k)
    go(n); return out

WARN = []

def _main_and_small(n):
    """A line with its small-print aside split off: ('main', ['aside', ...])."""
    asides = [_clean(_txt(x)) for x in _find(n, lambda x: x.tag == "small")]
    main = _clean("".join(_txt(k) for k in n.kids if isinstance(k, str) or k.tag != "small"))
    if asides and main and main[-1] in L[LANG]["split"] and not n.has("q"):  # the small print should be a sentence of its own
        WARN.append("one sentence split into <small>: %s|%s" % (main[-20:], asides[0][:20]))
    return main, [a for a in asides if a]

def _known(x):
    """Elements _walk has a label for; a plain container holding none of them is printed as [其他] so nothing is lost."""
    return (x.tag in ("p", "details", "figure", "section", "header", "ol", "ul", "img") or x.a.get("role") == "img"
            or any(x.has(c) for c in ("sec", "say", "panel", "scene-wrap", "next")))

def _walk(n, out):
    if isinstance(n, str):
        if n.strip(): out.append("[其他] " + _clean(n))
        return
    if n.tag in ("script", "style", "head", "nav") or n.has("foot") or n.has("open"): return
    if n.tag == "header" and n.has("cover"):
        chap = _clean(" ".join(_txt(x) for x in _find(n, lambda x: x.has("chap"))))
        h1 = _clean(" ".join(_txt(x) for x in _find(n, lambda x: x.tag == "h1")))
        out.append("## " + (chap + ("：" if LANG == "zh" else ": ") if chap else "") + h1)
        out += ["[图] " + im.a.get("alt", "") for im in _find(n, lambda x: x.tag == "img") if im.a.get("alt")]
    elif n.tag == "details" and n.has("recap"):
        ps = [_clean(_txt(x)) for x in _find(n, lambda x: x.tag == "p")]
        if any(ps): out.append("[前情提要] " + " ".join(ps))
        rows = [[_clean(_txt(td)) for td in _find(tr, lambda x: x.tag == "td")] for tr in _find(n, lambda x: x.tag == "tr")]
        rows = [r for r in rows if len(r) >= 2 and r[0]]
        if rows: out.append("[对照表] " + ("；" if LANG == "zh" else "; ").join(("%s＝%s" if LANG == "zh" else "%s = %s") % (r[0], r[1]) for r in rows))
    elif n.tag == "details" and n.has("note"):
        q = _find(n, lambda x: x.has("q"))
        question, src = _main_and_small(q[0]) if q else ("", [])
        out.append("[卡片] " + question + ("（出处：%s）" % ("；" if LANG == "zh" else "; ").join(src) if src else ""))
        for b in _find(n, lambda x: x.has("body")):
            for k in b.kids:
                if isinstance(k, str):
                    if k.strip(): out.append("  " + _clean(k))
                elif k.tag == "h4": out.append("  · " + _clean(_txt(k)))
                elif k.tag in ("ul", "ol"): out += ["  - " + _clean(_txt(li, True)) for li in _find(k, lambda x: x.tag == "li")]
                elif k.tag == "table": out += ["  | " + " | ".join(_clean(_txt(c)) for c in tr.kids if not isinstance(c, str)) + " |" for tr in _find(k, lambda x: x.tag == "tr")]
                elif k.has("src"): out.append("  （说明）" + _clean(_txt(k)))
                elif _clean(_txt(k)): out.append("  " + _clean(_txt(k, k.tag != "p")))
        out.append("[卡片完]")
    elif n.tag == "details" and n.has("refs"):
        out.append("[页尾出处]")
        out += ["  - " + _clean(_txt(li)) for li in _find(n, lambda x: x.tag == "li")]
    elif n.has("sec"):
        num = _clean(" ".join(_txt(x) for x in _find(n, lambda x: x.has("n"))))
        h = _clean(" ".join(_txt(x) for x in _find(n, lambda x: x.tag == "h2")))
        out.append("### " + (num + " " if num else "") + h)
    elif n.tag == "section" and n.has("night"):
        out += ["[图] " + im.a.get("alt", "") for im in _find(n, lambda x: x.tag == "img") if im.a.get("alt")]
        for p in _find(n, lambda x: x.tag == "p"): out.append("[场景] " + _clean(_txt(p)))
        who = _clean(" ".join(_txt(x) for x in _find(n, lambda x: x.has("who"))))
        for q in _find(n, lambda x: x.has("q")): out.append("[场景台词%s] %s" % (" · " + who if who else "", _clean(_txt(q))))
    elif n.has("say"):
        for l in _find(n, lambda x: x.has("line")):
            main, asides = _main_and_small(l)
            out.append("[台词] " + main); out += ["[吐槽] " + a for a in asides]
    elif n.has("panel") or n.has("scene-wrap"):
        out += ["[图] " + im.a.get("alt", "") for im in _find(n, lambda x: x.tag == "img") if im.a.get("alt")]
        for l in _find(n, lambda x: x.has("line") or x.has("cap")):
            main, asides = _main_and_small(l)
            if main: out.append(("[图中台词] " if l.has("line") else "[图注] ") + main)
            out += ["[吐槽] " + a for a in asides]
    elif n.tag == "figure" or n.a.get("role") == "img":
        parts = [x.a["aria-label"] for x in _find(n, lambda x: "aria-label" in x.a)]
        parts += [_clean(_txt(k, True)) for k in n.kids if not isinstance(k, str)]
        out.append("[示意图] " + "｜".join(x for x in parts if x))
    elif n.tag == "p":
        t = _clean(_txt(n))
        if t:
            hl = [_clean(_txt(x)) for x in _find(n, lambda x: x.has("hl"))]
            out.append(("[正文·要点] " if hl and hl[0] == t else "[正文] ") + t)
            if hl and hl[0] != t: out.append("  要点：" + " ".join(hl))
    elif n.tag in ("ol", "ul"):
        out += ["[正文] - " + _clean(_txt(li, True)) for li in _find(n, lambda x: x.tag == "li")]
    elif n.has("next"):
        main, asides = _main_and_small(n)
        out.append("[下一章] " + main + (("：" if LANG == "zh" else ": ") + " ".join(asides) if asides else ""))
    elif n.tag == "img":
        if n.a.get("alt"): out.append("[图] " + n.a["alt"])
    elif n.tag in ("div", "span") and not _find(n, _known):
        t = _clean(_txt(n, True))
        if t: out.append("[其他] " + t)
    else:
        for k in n.kids: _walk(k, out)

def text():
    """The book as labelled plain text for agents (book.md), and the site's llms.txt listing every book that has one."""
    import json
    cfg = json.load(open(os.path.join(BOOK, "source.json"), encoding="utf-8"))
    chapters, series = [], ""
    for p in sorted(glob.glob(os.path.join(BOOK, "[0-9][0-9].html"))):
        s = open(p, encoding="utf-8").read()
        series = series or re.search(r"<title>(.*?)</title>", s).group(1).split(" · ")[-1].strip()
        out = []; _walk(_tree(s[s.index("<body>"):]), out)
        if LANG == "en": out = [_english(x) for x in out]
        chapters.append("\n".join(out))
    head = ["# " + series, ""]
    if cfg.get("description"): head += ["> " + cfg["description"], ""]
    if LANG == "en":
        head += ["- Report: " + cfg["report"]] + (["- Web edition: " + cfg["site"]] if cfg.get("site") else []) + ["", LEGEND_EN, ""]
    else:
        head += ["- 依据的报告：" + cfg["report"]] + (["- 网页版：" + cfg["site"]] if cfg.get("site") else []) + ["", LEGEND, ""]
    open(os.path.join(BOOK, "book.md"), "w", encoding="utf-8").write("\n".join(head) + "\n" + "\n\n".join(chapters) + "\n")
    odd = sum(c.count("[其他]") + c.count("[Other]") for c in chapters)
    print("text", os.path.join(BOOK, "book.md"), "%d characters" % sum(map(len, chapters)) + (", %d unlabelled lines" % odd if odd else ""))
    for w in WARN: print("check:", w)
    llms()

def llms():
    """llms.txt at the repository root: what the site is and where each book's text version is."""
    import json
    root = os.path.dirname(TOOLS); lines = []
    for d in sorted(glob.glob(os.path.join(root, "books", "*", "book.md")) + glob.glob(os.path.join(root, "books", "*", "*", "book.md"))):
        b = os.path.dirname(d); cfg = json.load(open(os.path.join(b, "source.json"), encoding="utf-8"))
        title = open(d, encoding="utf-8").readline().lstrip("# ").strip()
        url = (cfg["site"] + "book.md") if cfg.get("site") else os.path.relpath(d, root)
        lines.append("- [%s](%s): %s" % (title, url, cfg.get("description", "")))
    open(os.path.join(root, "llms.txt"), "w", encoding="utf-8").write(
        "# moe-reports\n\n> 把前沿模型的技术报告做成二次元科普小书，由模型自己讲述。每本书有网页版和给 agent 读的文本版（book.md，带标注，开头说明各种标注的意思）。\n\n## 书\n\n"
        + "\n".join(lines) + "\n")

if __name__ == "__main__":
    if len(sys.argv) < 3: sys.exit(__doc__)
    BOOK = os.path.abspath(sys.argv[1]); OUT = os.path.join(BOOK, "production", "out"); LANG = _lang_of(BOOK)
    a = sys.argv[2:]
    if a[0] == "fonts": fonts()
    elif a[0] == "gloss": gloss()
    elif a[0] == "book": book()
    elif a[0] == "art": art(a[1], "--cutout" in a)
    elif a[0] == "faces": faces()
    elif a[0] == "shots": shots(a[1] if len(a) > 1 else None)
    elif a[0] == "single": single()
    elif a[0] == "cite": cite()
    elif a[0] == "meta": meta()
    elif a[0] == "social": social()
    elif a[0] == "text": text()
    else: sys.exit(__doc__)
