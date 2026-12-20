# 서브 페이지 본문 만들기. 실행: python3 tools/build_pages.py
# tools/content/s0~s6.py 의 PAGES → pages/열쇠.html (sub.html 이 주소의 m·s·t 번호로 불러와요)
import os, sys, json, re, importlib
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import sublib, fillslots
for f in sorted(os.listdir(os.path.join(ROOT, "tools", "content"))):
    if f.startswith("s") and f.endswith(".py"):
        importlib.import_module("content." + f[:-3])
menu = json.loads(re.search(r"window\.MENU = (\[.*?\]);\s*\n", open(os.path.join(ROOT, "js/menu.js"), encoding="utf-8").read(), re.S).group(1))
keys = []
for i, (top, mids) in enumerate(menu):
    for j, (mid, subs) in enumerate(mids):
        if i == 6 and j == 0: continue          # 사이트맵은 따로 있는 페이지
        keys += [f"{i}-{j}-{k}" for k in range(len(subs))] if subs else [f"{i}-{j}"]
out = os.path.join(ROOT, "pages"); os.makedirs(out, exist_ok=True)
for f in os.listdir(out):
    if f.endswith(".html"): os.remove(os.path.join(out, f))
done = 0
for k in keys:
    if k in sublib.PAGES:
        open(os.path.join(out, k + ".html"), "w", encoding="utf-8").write(fillslots.fill(sublib.PAGES[k]) + "\n"); done += 1
extra = [k for k in sublib.PAGES if k not in keys]
assert not extra, f"메뉴에 없는 열쇠: {extra}"
todo = [k for k in keys if k not in sublib.PAGES]
print(f"✓ 본문 {done} / {len(keys)}쪽", "· 남은 쪽:", " ".join(todo) if todo else "없음")

# 게시글 상세: pages/post/열쇠-번호.html (sub.html 이 주소에 p 번호가 있으면 불러와요)
from content import posts as PO
from sublib import esc
sublib.POSTS["5-2"] = PO.NEWS_ROWS + PO.COL_ROWS
sublib.HEADS["5-2"] = ("번호", "분류", "제목", "작성", "등록일")
sublib.PHONES.setdefault("5-2", sublib.tel(1125))
pdir = os.path.join(out, "post"); os.makedirs(pdir, exist_ok=True)
for f in os.listdir(pdir):
    if f.endswith(".html"): os.remove(os.path.join(pdir, f))
DEPT_TEL = {}
for f_ in os.listdir(os.path.join(ROOT, "tools", "content")):
    if f_.endswith(".py"):
        for d_, n_ in re.findall(r'dept="([^"]+)", phone=tel\((\d+)\)', open(os.path.join(ROOT, "tools", "content", f_), encoding="utf-8").read()):
            DEPT_TEL.setdefault(d_, sublib.tel(int(n_)))
DEPT_TEL.update({"입학처": sublib.tel(1600), "연구지원팀": sublib.tel(1901), "산학협력팀": sublib.tel(1901), "새봄 기자단": sublib.tel(1125)})
n_post = 0; missing = []
for key, rows in sublib.POSTS.items():
    head = sublib.HEADS.get(key) or ("번호", "분류", "제목", "작성부서", "등록일")
    for i, (cat, title, dept, date) in enumerate(rows, 1):
        body = PO.BODY.get((key, i))
        if not body: missing.append(f"{key}#{i}"); continue
        prev_ = f'<a href="{sublib.post_href(key, i - 1)}"><span>이전글</span>{rows[i - 2][1]}</a>' if i > 1 else '<span class="none"><span>이전글</span>이전 글이 없어요</span>'
        next_ = f'<a href="{sublib.post_href(key, i + 1)}"><span>다음글</span>{rows[i][1]}</a>' if i < len(rows) else '<span class="none"><span>다음글</span>다음 글이 없어요</span>'
        tel = DEPT_TEL.get(dept)
        html = (f'<article class="post" data-post-title="{esc(title)}">'
                f'<div class="post-hd"><span class="badge">{cat}</span><h4>{title}</h4>'
                f'<dl class="post-meta"><div><dt>{head[3]}</dt><dd>{dept}</dd></div><div><dt>{head[4]}</dt><dd>{date}</dd></div>'
                + (f'<div><dt>문의</dt><dd>{tel}</dd></div>' if tel else "") + '</dl></div>'
                f'<div class="post-body">' + "".join(f"<p>{x}</p>" for x in body) + '</div>'
                f'<nav class="post-nav" aria-label="이전글 다음글">{prev_}{next_}</nav>'
                f'<div class="post-btns"><a class="btn" href="{sublib.list_href(key)}">목록으로</a></div></article>')
        open(os.path.join(pdir, f"{key}-{i}.html"), "w", encoding="utf-8").write(html + "\n"); n_post += 1
assert not missing, f"본문 없는 글: {missing}"
print(f"✓ 게시글 상세 {n_post}편")
