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
