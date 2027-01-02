# -*- coding: utf-8 -*-
"""텍스트 웹 주보 → 단독 HTML 한 파일 만들기.

교회 홈페이지 게시판 첨부(합산 10MB)에 올릴 수 있도록 그림을 WebP 로 다시 넣어
한 파일로 묶는다. 글꼴은 기기 글꼴을 그대로 쓰므로 파일에 넣지 않는다.
"""
import base64
import io
import os
import re
import subprocess
import sys

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "index.html")
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "standalone.html")

MAXW = 1100          # 휴대폰 2배 화면(≈390pt×2)까지 또렷한 폭
QUALITY = 78


def data_uri(rel):
    p = os.path.join(HERE, rel)
    if rel.lower().endswith((".mp4", ".webm", ".mov")):
        # 동영상(가정 다짐 영상 등)은 그대로 data URI 로 넣는다
        mime = "video/mp4" if rel.lower().endswith(".mp4") else "video/webm"
        return "data:%s;base64,%s" % (mime, base64.b64encode(open(p, "rb").read()).decode())
    im = Image.open(p)
    keep_alpha = im.mode in ("RGBA", "LA", "P")
    im = im.convert("RGBA" if keep_alpha else "RGB")
    if im.width > MAXW:
        im = im.resize((MAXW, round(im.height * MAXW / im.width)), Image.LANCZOS)
    # 악보는 가사·음표가 또렷해야 하므로 품질을 높게 둔다
    q = 90 if ("scores/" in rel or rel.endswith("score_advent.png")) else QUALITY
    buf = io.BytesIO()
    if keep_alpha:
        im.save(buf, "WEBP", quality=q, method=6, exact=False)
    else:
        im.save(buf, "WEBP", quality=q, method=6)
    b = buf.getvalue()
    if len(b) > os.path.getsize(p):            # WebP 가 더 크면 원본 그대로
        b = open(p, "rb").read()
        mime = "image/png" if p.endswith(".png") else "image/jpeg"
        return "data:%s;base64,%s" % (mime, base64.b64encode(b).decode())
    return "data:image/webp;base64," + base64.b64encode(b).decode()


def inline_font(html):
    """@font-face 의 로컬 TTF(assets/fonts/...)를 본문 글자만 서브셋해 data URI 로 넣는다.
    단독 HTML 은 홈페이지 게시판 첨부로 열리므로 상대 경로 글꼴이 404 가 되지 않게 한다."""
    m = re.search(r'url\("(assets/fonts/[^"]+\.ttf)"\)', html)
    if not m:
        return html
    rel = m.group(1)
    src = os.path.join(HERE, rel)
    text = re.sub(r"<script.*?</script>|<style.*?</style>|<[^>]+>", " ", html, flags=re.S)
    chars = "".join(sorted(set(text + " abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
                                "·–—‘’“”《》()[].,:;!?/%+=<>@#&*'\\\"~")))
    txt = os.path.join(HERE, ".standalone_chars.txt")
    sub = os.path.join(HERE, ".standalone_font_subset.ttf")
    open(txt, "w", encoding="utf-8").write(chars)
    try:
        subprocess.run(["pyftsubset", src, "--text-file=" + txt, "--output-file=" + sub,
                        "--layout-features=*", "--glyph-names", "--symbol-cmap", "--legacy-cmap",
                        "--notdef-glyph", "--notdef-outline", "--recommended-glyphs"], check=True)
        b = open(sub, "rb").read()
    finally:
        for f in (txt, sub):
            if os.path.exists(f):
                os.unlink(f)
    uri = "data:font/ttf;base64," + base64.b64encode(b).decode()
    html = html.replace('url("%s")' % rel, 'url("%s")' % uri)
    print("  %-42s %6.1f KB (subset)" % (rel, len(uri) / 1024))
    return html


def main():
    html = open(SRC, encoding="utf-8").read()
    cache = {}
    for rel in sorted(set(re.findall(r'(?:src|poster)="(assets/[^"]+)"', html))):
        cache[rel] = data_uri(rel)
        print("  %-42s %6.1f KB" % (rel, len(cache[rel]) / 1024))
    for rel, uri in cache.items():
        html = html.replace('src="%s"' % rel, 'src="%s"' % uri)
        html = html.replace('poster="%s"' % rel, 'poster="%s"' % uri)
    # CSS 배경 그림(교회 로고 워터마크 등) url("assets/...")도 함께 넣는다
    for rel in sorted(set(re.findall(r'url\("(assets/[^"]+)"\)', html))):
        if not rel.startswith("assets/fonts/"):
            uri = data_uri(rel)
            html = html.replace('url("%s")' % rel, 'url("%s")' % uri)
            print("  %-42s %6.1f KB (css)" % (rel, len(uri) / 1024))
    html = inline_font(html)
    # 단독 파일에서는 카드 보기 링크 대신 안내 문구로 바꾼다(오프라인에서 404 방지)
    html = html.replace('href="cards/"', 'href="#top"')
    open(OUT, "w", encoding="utf-8").write(html)
    print("saved", OUT, round(os.path.getsize(OUT) / 1e6, 2), "MB")


if __name__ == "__main__":
    main()
