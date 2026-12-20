# 서브 페이지 본문 조각을 만드는 도우미. 각 섹션 파일(tools/content/s*.py)이 이걸 써서 PAGES에 본문을 담아요.
# 페이지 열쇠: "대메뉴-중메뉴-소메뉴" (소메뉴가 없으면 "대메뉴-중메뉴")  → pages/열쇠.html
import html as _h

# 정해진 설정 (질문지 답을 받으면 여기만 고쳐요)
S = {
  "TEL": "044-000-",          # 부서 번호 앞자리 (뒤 4자리는 1xxx)
  "MAIN_TEL": "044-000-1000", # 대표전화 (확정 전 임시)
  "HOSP_TEL": "1500-0000",
  "UPDATED": "2026.12.20",
}
def tel(n): return S["TEL"] + str(n)

PAGES = {}
def page(key, *parts, dept=None, phone=None):
    body = "\n".join(x for x in parts if x)
    if dept:
        body += manager(dept, phone)
    PAGES[key] = body

def esc(s): return _h.escape(str(s), quote=True)

def lead(t): return f'<p class="lead">{t}</p>'
def h(t, en=None):
    return f'<h4 class="h-sub">{t}' + (f' <small>{en}</small>' if en else '') + '</h4>'
def h5(t): return f'<h5 class="h-min">{t}</h5>'
def p(*ts): return "".join(f"<p>{t}</p>" for t in ts)
def note(*ts): return '<ul class="note">' + "".join(f"<li>{t}</li>" for t in ts) + "</ul>"
def bul(items): return '<ul class="bul">' + "".join(f"<li>{t}</li>" for t in items) + "</ul>"
def box(*ts, kind=""):
    return f'<div class="box{(" " + kind) if kind else ""}">' + "".join(t if t.startswith("<") else f"<p>{t}</p>" for t in ts) + "</div>"
def quote(t, who=""): return f'<blockquote class="quote"><p>{t}</p>' + (f"<cite>{who}</cite>" if who else "") + "</blockquote>"

def ph(code, label, ratio, scene, en, must="", avoid="", note_="", cls=""):
    a, b = ratio.split(":")
    return (f'<div class="ph{(" " + cls) if cls else ""}" data-slot="{code}" data-label="{esc(label)}" data-ratio="{ratio}"'
            f' data-scene="{esc(scene)}" data-en="{esc(en)}" data-must="{esc(must)}" data-avoid="{esc(avoid)}" data-note="{esc(note_)}"'
            f' style="aspect-ratio:{a}/{b}"></div>')

def cards(items, cols=3, kind=""):
    """items: (제목, 본문) | (제목, 본문, 사진html) | (제목, 본문, 사진html, 작은글)"""
    out = []
    for it in items:
        t, d = it[0], it[1]
        img = it[2] if len(it) > 2 and it[2] else ""
        tag = f'<span class="c-tag">{it[3]}</span>' if len(it) > 3 and it[3] else ""
        out.append(f'<div class="card">{img}<div class="c-body">{tag}<strong>{t}</strong><p>{d}</p></div></div>')
    return f'<div class="cards c{cols}{(" " + kind) if kind else ""}">' + "".join(out) + "</div>"

def steps(items):
    return '<ol class="steps">' + "".join(f'<li><b>{i+1:02d}</b><strong>{t}</strong><p>{d}</p></li>' for i, (t, d) in enumerate(items)) + "</ol>"

def table(head, rows, cls="", cap=""):
    th = "".join(f"<th>{x}</th>" for x in head)
    tb = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return (f'<div class="tbl-wrap"><table class="tbl{(" " + cls) if cls else ""}">' + (f"<caption>{cap}</caption>" if cap else "")
            + f"<thead><tr>{th}</tr></thead><tbody>{tb}</tbody></table></div>")

def dl(items):
    return '<dl class="dl">' + "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in items) + "</dl>"

def faq(items):
    return '<div class="faq">' + "".join(f'<details><summary><i>Q</i>{q}</summary><div class="a"><i>A</i><p>{a}</p></div></details>' for q, a in items) + "</div>"

def split(img, *inner, rev=False):
    return f'<div class="split{" rev" if rev else ""}">{img}<div>' + "".join(inner) + "</div></div>"

def timeline(items):
    return '<ol class="tline">' + "".join(f'<li><b>{y}</b><div>' + "".join(f"<p>{x}</p>" for x in (t if isinstance(t, (list, tuple)) else [t])) + "</div></li>" for y, t in items) + "</ol>"

def board(rows, head=("번호", "분류", "제목", "작성부서", "등록일"), pager=True):
    trs = ""
    n = len(rows)
    for i, r in enumerate(rows):
        cat, t, dept, d = r[:4]
        pin = len(r) > 4 and r[4]
        num = '<span class="pin">공지</span>' if pin else str(n - i + 120)
        trs += f'<tr{" class=\"is-pin\"" if pin else ""}><td class="num">{num}</td><td><span class="badge">{cat}</span></td><td class="t"><a href="#">{t}</a></td><td>{dept}</td><td>{d}</td></tr>'
    th = "".join(f"<th>{x}</th>" for x in head)
    pg = '<div class="pager"><a href="#" aria-label="이전">‹</a><a href="#" aria-current="page">1</a><a href="#">2</a><a href="#">3</a><a href="#">4</a><a href="#">5</a><a href="#" aria-label="다음">›</a></div>' if pager else ""
    return f'<div class="tbl-wrap"><table class="tbl board"><thead><tr>{th}</tr></thead><tbody>{trs}</tbody></table></div>{pg}'

def search_bar(opts=("전체", "제목", "내용")):
    o = "".join(f"<option>{x}</option>" for x in opts)
    return f'<form class="s-bar" onsubmit="return false"><select aria-label="검색 범위">{o}</select><input type="search" placeholder="검색어를 입력해 주세요" aria-label="검색어"><button type="submit">검색</button></form>'

def people(items, cols=4):
    """items: (사진html, 이름, 직함, 소개)"""
    return f'<div class="people c{cols}">' + "".join(f'<div class="person">{im}<strong>{n}</strong><span>{r}</span><p>{t}</p></div>' for im, n, r, t in items) + "</div>"

def stats(items):
    return '<div class="stats">' + "".join(f'<div><small>{a}</small><b>{b}<em>{c}</em></b>' + (f'<p>{d}</p>' if d else "") + "</div>" for a, b, c, d in items) + "</div>"

def gallery(phs, cols=3): return f'<div class="gallery c{cols}">' + "".join(phs) + "</div>"

def btns(items):
    return '<div class="btns">' + "".join(f'<a class="btn{" line" if not pri else ""}" href="{href}">{t}</a>' for t, href, pri in items) + "</div>"

def link(t, m, s, k=None):
    return f'<a class="in-link" href="sub.html?m={m}&s={s}' + (f'&t={k}' if k is not None else '') + f'">{t} →</a>'
def href(m, s, k=None): return f"sub.html?m={m}&s={s}" + (f"&t={k}" if k is not None else "")

def contact(items):
    """items: (부서, 하는 일, 전화)"""
    return table(("부서", "이런 일을 도와드려요", "전화"), [(a, b, c) for a, b, c in items], "left-2")

def manager(dept, phone=None):
    return (f'<div class="manager"><span>담당부서 : {dept}</span>' + (f'<span>연락처 : {phone}</span>' if phone else "")
            + f'<span>최종 수정일 : {S["UPDATED"]}</span></div>')

def tabbox(items):
    bs = "".join(f'<button type="button" role="tab" aria-selected="{"true" if i == 0 else "false"}">{t}</button>' for i, (t, _) in enumerate(items))
    ps = "".join(f'<div class="tb-panel"{" hidden" if i else ""}>{c}</div>' for i, (_, c) in enumerate(items))
    return f'<div class="tabbox"><div class="tb-tabs" role="tablist">{bs}</div>{ps}</div>'

def icards(items, cols=4):
    """번호·아이콘 없이 짧은 제목 + 2줄 이상 설명이 들어가는 칸"""
    return f'<div class="icards c{cols}">' + "".join(f'<div><b>{t}</b><p>{d}</p></div>' for t, d in items) + "</div>"
