# 사진이 들어온 자리 채우기: images/코드.webp 가 있으면 빈 .ph 자리에 <img>를 넣어요.
import os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAT = re.compile(r'(<div(?=[^>]*class="ph[ "])(?=[^>]*data-slot="([^"]+)")(?=[^>]*data-label="([^"]*)")[^>]*>)</div>')
def has(code): return os.path.exists(os.path.join(ROOT, "images", code + ".webp"))
def fill(html, prefix=""):
    def rep(m):
        code, label = m.group(2), m.group(3)
        if code.startswith("HV-") or not has(code): return m.group(0)
        return f'{m.group(1)}<img src="{prefix}images/{code}.webp" alt="{label}" loading="lazy" decoding="async"></div>'
    return PAT.sub(rep, html)
