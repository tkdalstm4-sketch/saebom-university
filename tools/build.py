# 새봄대학교 페이지 만들기. 실행: python3 tools/build.py
# 머리(헤더)·꼬리(푸터)·퀵메뉴는 여기 한 곳에서 고치면 세 페이지에 모두 들어가요.
import os, json
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HOSPITAL = "https://saebom-hospital.pages.dev/"

I = {
 "search": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>',
 "menu": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 7h16M4 12h16M4 17h16"/></svg>',
 "close": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M6 6l12 12M18 6 6 18"/></svg>',
 "pop": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="4" y="4" width="16" height="16" rx="2"/><path d="M4 9h16"/></svg>',
 "prev": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="m15 5-7 7 7 7"/></svg>',
 "next": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="m9 5 7 7-7 7"/></svg>',
 "pause": '<svg viewBox="0 0 24 24" fill="currentColor"><rect x="6" y="5" width="4" height="14"/><rect x="14" y="5" width="4" height="14"/></svg>',
 "play": '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M7 5v14l12-7z"/></svg>',
 "bell": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M6 16V11a6 6 0 1 1 12 0v5l2 2H4z"/><path d="M10 20a2 2 0 0 0 4 0"/></svg>',
 "globe": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/></svg>',
 "vol": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 9v6h4l5 4V5L8 9z"/><path d="m17 9 4 6M21 9l-4 6"/></svg>',
 "volon": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 9v6h4l5 4V5L8 9z"/><path d="M17 8a5 5 0 0 1 0 8M19.5 5.5a9 9 0 0 1 0 13"/></svg>',
}
LOGO = '<img class="logo-img" src="images/brand/saebom-univ_horizontal_ko_color.svg" alt="새봄대학교" width="173" height="45">'
LOGO_W = '<img class="logo-img" src="images/brand/saebom-univ_horizontal_ko_white.svg" alt="새봄대학교" width="154" height="40">'

def head(title, css, cls=""):
    links = "".join(f'<link rel="stylesheet" href="css/{c}.css">' for c in css)
    return f"""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="세종의 새봄대학교 — 온마루 그룹 학교법인이 운영하는 가상의 대학 사이트 뼈대입니다.">
<meta name="robots" content="noindex">
<link rel="icon" href="images/brand/saebom-univ_symbol_color.svg" type="image/svg+xml">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Serif+KR:wght@700&display=swap">
{links}
</head>
<body{(' class="' + cls + '"') if cls else ""}>
"""

HEADER = f"""<div class="skip"><a href="#main">본문 바로가기</a><a href="#allmenu">메뉴 바로가기</a><a href="#footer">하단 바로가기</a></div>
<!-- 헤더: 연세대처럼 대메뉴 줄 없이 로고 · 언어 · 바로가기 · MENU. 홈에서는 히어로 위에 투명하게 얹혀요 -->
<header class="hd">
  <div class="hd-bar">
    <h1 class="logo"><a href="index.html" aria-label="새봄대학교 홈">{LOGO}{LOGO_W}</a></h1>
    <div class="lang-sel"><button type="button" aria-expanded="false" data-lang>{I['globe']}Language</button>
      <ul><li><a href="index.html" aria-current="true">한국어</a></li><li><a href="#">English</a></li><li><a href="#">中文</a></li></ul></div>
    <ul class="hd-links"><li><a href="{HOSPITAL}">새봄대학교병원 ↗</a></li><li><a href="#">총동문회 ↗</a></li><li><a href="#">발전기금 ↗</a></li><li><a href="#">ENG ↗</a></li><li><a href="#" class="login">로그인</a></li></ul>
    <div class="hd-tools">
      <button type="button" class="ic-btn" data-open-search aria-label="통합검색 열기" aria-expanded="false">{I['search']}</button>
      <button type="button" class="menu-btn" data-open-all aria-expanded="false">{I['menu']}MENU</button>
      <button type="button" class="ic-btn mob-btn" data-open-mob aria-label="메뉴 열기" aria-expanded="false">{I['menu']}</button>
    </div>
  </div>
</header>
<div class="search-layer" role="dialog" aria-label="통합검색">
  <button type="button" class="layer-close" data-open-search aria-label="검색 닫기">{I['close']}</button>
  <div class="inner">
    <form role="search" data-srch><input type="search" placeholder="검색어를 입력해 주세요" aria-label="통합검색"><button type="submit" class="ic-btn" aria-label="검색">{I['search']}</button></form>
    <div class="srch-res" data-srch-res hidden></div>
    <div class="kw"><a href="sub.html?m=4&amp;s=0&amp;t=0">학사일정</a><a href="sub.html?m=4&amp;s=3">장학금</a><a href="sub.html?m=4&amp;s=4">증명서 발급</a><a href="sub.html?m=4&amp;s=1&amp;t=1">수강신청</a><a href="sub.html?m=3&amp;s=3&amp;t=1">셔틀버스</a><a href="{HOSPITAL}" target="_blank" rel="noopener">새봄대학교병원</a></div>
  </div>
</div>
<div class="allmenu" id="allmenu" role="dialog" aria-label="전체 메뉴">
  <div class="inner allmenu-hd"><a href="index.html">{LOGO}</a><button type="button" class="layer-close" data-open-all aria-label="전체 메뉴 닫기">{I['close']}</button></div>
  <div class="inner"><div class="fullmenu" data-fullmenu></div></div>
</div>
<div class="mobmenu" role="dialog" aria-label="모바일 메뉴">
  <div class="dim" data-open-mob></div>
  <div class="drawer">
    <div class="drawer-hd">{LOGO}<button type="button" class="layer-close" data-open-mob aria-label="메뉴 닫기">{I['close']}</button></div>
    <div class="drawer-util"><a href="#">로그인</a><a href="{HOSPITAL}">새봄대학교병원</a><a href="#">총동문회</a><a href="#">발전기금</a><a href="#">ENG</a></div>
    <ul data-mobmenu></ul>
  </div>
</div>
"""

QK = {"증명서 발급": "4&s=4", "장학금": "4&s=3", "학사일정": "4&s=0&t=0", "학사행정": "4&s=0&t=1", "온라인 도우미": "4&s=5", "브로슈어": "5&s=1",
      "학부 입학안내": "2&s=0&t=0", "대학원 입학안내": "2&s=0&t=1", "캠퍼스 가이드": "0&s=6&t=1", "견학 신청": "0&s=5&t=2", "채용공고": "6&s=2",
      "교내 전화번호": "0&s=6&t=4", "대관 예약": "3&s=3&t=4", "오시는 길": "0&s=6&t=6"}
QI = {'증명서 발급': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="5" y="3" width="14" height="18" rx="2"/><path d="M9 8h6M9 12h6M9 16h3"/></svg>', '장학금': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="8"/><path d="M9.5 9.5c0-1 1-1.8 2.5-1.8s2.5.8 2.5 1.8-1 1.5-2.5 1.8-2.5.8-2.5 1.9 1 1.8 2.5 1.8 2.5-.8 2.5-1.8M12 6.5v11"/></svg>', '학사일정': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="4" y="5" width="16" height="15" rx="2"/><path d="M4 10h16M8 3v4M16 3v4M8 14h2M14 14h2"/></svg>', '학사행정': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 20h16M5 20V10l7-5 7 5v10M9 20v-6h6v6"/></svg>', '온라인 도우미': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 17V6a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2H9l-4 3z"/><path d="M10 9a2 2 0 1 1 3 1.7c-.6.4-1 .8-1 1.3M12 14.2v.1"/></svg>', '브로슈어': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 6l6-2 6 2 6-2v14l-6 2-6-2-6 2z"/><path d="M9 4v14M15 6v14"/></svg>', '학부 입학안내': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M2 9l10-5 10 5-10 5z"/><path d="M6 11v5c0 1.5 2.7 3 6 3s6-1.5 6-3v-5M21 9v6"/></svg>', '대학원 입학안내': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 5h6a2 2 0 0 1 2 2v13a2 2 0 0 0-2-2H4zM20 5h-6a2 2 0 0 0-2 2v13a2 2 0 0 1 2-2h6z"/></svg>', '캠퍼스 가이드': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 21s-7-6.2-7-11a7 7 0 0 1 14 0c0 4.8-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/></svg>', '견학 신청': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="9" cy="8" r="3"/><path d="M3 20c0-3.3 2.7-6 6-6s6 2.7 6 6"/><circle cx="17" cy="9" r="2.4"/><path d="M16 14.2c2.9.2 5 2.5 5 5.8"/></svg>', '채용공고': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="7" width="18" height="13" rx="2"/><path d="M9 7V5a2 2 0 0 1 2-2h2a2 2 0 0 1 2 2v2M3 12h18"/></svg>', '교내 전화번호': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 3h3l2 5-2.5 1.5a11 11 0 0 0 6 6L16 13l5 2v3a2 2 0 0 1-2 2A16 16 0 0 1 4 5a2 2 0 0 1 2-2z"/></svg>', '대관 예약': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="4" y="5" width="16" height="15" rx="2"/><path d="M4 10h16M8 3v4M16 3v4M9 15l2 2 4-4"/></svg>', '오시는 길': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 11l18-8-8 18-2-8z"/></svg>'}
SN = {'유튜브': ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="6" width="18" height="12" rx="4"/><path d="M10.5 9.5v5l4-2.5z" fill="currentColor"/></svg>', 'YouTube'), '인스타그램': ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="4" y="4" width="16" height="16" rx="5"/><circle cx="12" cy="12" r="3.6"/><circle cx="16.8" cy="7.2" r=".6" fill="currentColor"/></svg>', 'Instagram'), '페이스북': ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 21v-8h3l.5-3.5H14V7.7c0-1 .3-1.7 1.8-1.7H18V3h-2.8C12.4 3 10.5 4.6 10.5 7.6v1.9H7.5V13h3v8"/></svg>', 'Facebook'), '블로그': ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 5h16v11H9l-5 4z"/><path d="M8 9h8M8 12h5"/></svg>', 'Blog'), '링크드인': ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="3"/><path d="M8 10v7M8 7v.1M12 17v-7M12 13c0-1.7 1-3 2.5-3S17 11 17 13v4"/></svg>', 'LinkedIn')}
def qk(items): return "<ul>" + "".join(f'<li><a href="sub.html?m={QK[t]}"><i>{QI[t]}</i>{t}</a></li>' for t in items) + "</ul>"
FOOTER = f"""<div class="quick" data-quick>
  <div class="qk-box" role="dialog" aria-label="퀵 서비스">
    <div class="qk-tabs"><button type="button" class="qk-tab" aria-selected="true">새봄인</button><button type="button" class="qk-tab" aria-selected="false">예비 새봄인</button><button type="button" class="qk-tab" aria-selected="false">일반인</button></div>
    <div class="qk-panel">{qk(["증명서 발급","장학금","학사일정","학사행정","온라인 도우미"])}</div>
    <div class="qk-panel" hidden>{qk(["브로슈어","학부 입학안내","대학원 입학안내","캠퍼스 가이드","견학 신청"])}</div>
    <div class="qk-panel" hidden>{qk(["채용공고","교내 전화번호","대관 예약","오시는 길"])}</div>
  </div>
  <button type="button" class="qk-btn">QUICK<br>MENU</button>
</div>
<button type="button" class="top-btn" data-top>TOP</button>
<footer class="ft" id="footer">
  <div class="ft-links"><div class="inner">
    <ul><li><a href="sub.html?m=6&s=2">채용공고</a></li><li><a href="sub.html?m=6&s=3">입찰공고</a></li><li><a href="sub.html?m=6&s=5&t=1" class="em">개인정보처리방침</a></li><li><a href="sub.html?m=6&s=4&t=3">대학정보공시</a></li><li><a href="sub.html?m=6&s=4&t=0">정보공개</a></li><li><a href="sub.html?m=6&s=6">법적고지</a></li><li><a href="sitemap.html">사이트맵</a></li></ul>
    <div class="family" data-family><button type="button">관련 사이트</button>
      <ul><li><a href="sub.html?m=0&s=3&t=3">온마루 학교법인</a></li><li><a href="{HOSPITAL}">새봄대학교병원</a></li><li><a href="#">온마루 의료재단</a></li><li><a href="#">온마루 그룹</a></li><li><a href="#">새봄대학교 총동문회</a></li><li><a href="#">새봄 동문회관</a></li></ul>
    </div>
  </div></div>
  <div class="ft-body"><div class="inner">
    <div>
      {LOGO_W}
      <address>세종특별자치시 새봄대학로 1<br>
      <span class="tel"><b>대표전화</b>044-000-1000</span> &nbsp; <span class="tel"><b>새봄대학교병원</b>1500-0000</span></address>
      <p class="copy">© SAEBOM UNIVERSITY. 이 사이트는 가상의 대학을 소개하는 창작물이에요. 온마루 그룹 학교법인 운영.</p>
    </div>
    <div class="sns" aria-label="소셜미디어">{"".join(f'<a href="sub.html?m=5&amp;s=5" aria-label="{k}">{v[0]}</a>' for k,v in SN.items())}</div>
  </div></div>
</footer>
<script>window.ICON={json.dumps({k: I[k] for k in ("pause", "play", "vol", "volon")})};</script>
<script src="js/menu.js"></script>
"""

def page(name, title, css, body, js=(), cls=""):
    out = head(title, css, cls) + HEADER + body + FOOTER + "".join(f'<script src="js/{j}.js"></script>\n' for j in js) + "</body>\n</html>\n"
    import fillslots
    open(os.path.join(ROOT, name), "w", encoding="utf-8").write(fillslots.fill(out))
    print("✓", name)

def ph(code, label, cls=""):
    return f'<div class="ph{(" " + cls) if cls else ""}" data-slot="{code}" data-label="{label}"></div>'

# ---------------- 홈 ----------------
# 히어로: 연세대 메인 비주얼 구조 (2026-12-20 다시 확인)
#  - 사진·영상 위에 오른쪽 아래 제목 1줄 + 설명 1줄 (01·03·04·05)
#  - 02 비전 영상: 가운데 큰 영문 'OUR VISION —— 키워드'가 장면마다 바뀜, 오른쪽 아래 글자 없음, 끝에 교명 로고
#  - 05 기부 영상: 화면을 채우는 큰 한글 타이포가 장면마다 바뀜 + 오른쪽 아래 제목·설명
# 연세대는 글자를 영상에 구워 넣었지만, 새봄은 사이트 글자로 얹어요(모바일에서 잘리지 않고, 나중에 고치기 쉬움).
# 영상 속 시간(초)에 맞춰 글자가 바뀌므로 영상은 요청 zip의 초 단위 컷 표를 따라 만들어요.
# cues: (시작초, 끝초, 글자), len: 영상이 없을 때 미리보기 길이(초)
HERO = [
 dict(c="HV-01", layout="br", title="새봄대학교 홍보영상", sub="'새봄다움'을 바탕으로, 다시 오는 봄처럼 누구나 새로 시작할 수 있는 배움을 엽니다.", href="sub.html?m=5&s=0"),
 dict(c="HV-02", layout="vision", href="sub.html?m=0&s=1&t=2", len=46,
      cues=[(0, 10, "CARE"), (10, 20, "EDUCATION"), (20, 30, "HEALTH"), (30, 40, "COMMUNITY")], end=(40, 46)),
 dict(c="HV-03", layout="br", title="온마루 학교법인 출범", sub="새봄대학교가 온마루 그룹과 함께 새 학교법인 체제로 새롭게 출발합니다.", href="sub.html?m=0&s=3&t=3", len=10),
 dict(c="HV-04", layout="br", title="돌봄·교육·의료를 잇는 7개 단과대학", sub="30개 학과가 사람을 돌보고 가르치는 일을 함께 배웁니다.", href="sub.html?m=0&s=3&t=0", len=10),
 dict(c="HV-05", layout="br", title="새봄대학교 정기기부 캠페인", sub="작은 정기기부가 만드는 새봄의 큰 변화, SB 서포터즈가 되어 주세요!", href="sub.html?m=0&s=3&t=2", len=15,
      big=[(1, 6.5, "bl", "<em>새봄</em>을 향한<br>마음을 가진"), (7, 13, "c", "<span>기부자의 이름</span><b>SB 서포터즈</b>")]),
]
def hero_slide(i, d):
    c = d["c"]
    pre = "auto" if i == 0 else "metadata"
    ap = " autoplay" if i == 0 else ""  # 첫 장만 미리 받고, 나머지는 차례가 오면 받아요
    if os.path.exists(os.path.join(ROOT, "video", c + ".mp4")):
        poster = f' poster="images/{c}-poster.webp"' if os.path.exists(os.path.join(ROOT, "images", c + "-poster.webp")) else ""
        mo = os.path.exists(os.path.join(ROOT, "video", c + "-MO.mp4"))
        if mo:
            # 모바일(640px 이하)은 세로 영상, 그 위는 가로 영상. 포스터는 js/main.js가 화면에 맞춰 바꿔요.
            mop = f' data-mo-poster="images/{c}-MO-poster.webp"' if os.path.exists(os.path.join(ROOT, "images", c + "-MO-poster.webp")) else ""
            src = (f'<source src="video/{c}-MO.mp4" type="video/mp4" media="(max-width: 640px)">'
                   f'<source src="video/{c}.mp4" type="video/mp4">')
            media = f'<div class="ph dark is-video" data-slot="{c}" data-label="히어로 영상"><video{poster}{mop} data-pc="video/{c}.mp4" data-mo="video/{c}-MO.mp4" muted{ap} loop playsinline preload="{pre}" aria-hidden="true">{src}</video></div>'
        else:
            media = f'<div class="ph dark is-video" data-slot="{c}" data-label="히어로 영상"><video src="video/{c}.mp4"{poster} muted{ap} loop playsinline preload="{pre}" aria-hidden="true"></video></div>'
    else:
        media = f'<div class="ph dark is-video" data-slot="{c}" data-label="히어로 영상 (제작 전)"></div>'
    lay = d["layout"]; extra = ""
    if lay == "vision":
        kws = d["cues"]; longest = max(kws, key=lambda k: len(k[2]))[2]
        words = "".join(f'<span class="kw" data-t0="{a}" data-t1="{b}">{w}</span>' for a, b, w in kws)
        e0, e1 = d["end"]
        extra = (f'<div class="hero-vision" aria-hidden="true"><div class="vline"><b>OUR VISION</b><i class="dash"></i>'
                 f'<span class="kws"><span class="sizer">{longest}</span>{words}</span></div>'
                 f'<div class="vend kw" data-t0="{e0}" data-t1="{e1}"><b>새봄대학교</b><small>SAEBOM UNIVERSITY</small></div></div>')
        label = "OUR VISION: " + ", ".join(k[2] for k in kws)
    else:
        label = d["title"]
        if d.get("big"):
            extra = '<div class="hero-big" aria-hidden="true">' + "".join(
                f'<p class="kw big-{pos}" data-t0="{a}" data-t1="{b}">{h}</p>' for a, b, pos, h in d["big"]) + "</div>"
        extra += f'<div class="hero-copy"><div class="inner"><strong>{d["title"]}</strong><p>{d["sub"]}</p></div></div>'
    ln = f' data-len="{d["len"]}"' if d.get("len") else ""
    return (f'<div class="hero-slide{" on" if i == 0 else ""}" data-layout="{lay}"{ln} role="group" aria-roledescription="slide" aria-label="{i+1} / {len(HERO)}">'
            f'<a class="hero-link" href="{d["href"]}" aria-label="{label}">{media}{extra}</a></div>')
hero = "".join(hero_slide(i, x) for i, x in enumerate(HERO))

FOCUS = [("FC-01", "NOTICE", "2027학년도 신입생 모집 안내"), ("FC-02", "CAMPUS", "새봄 캠퍼스 정기 견학 신청"), ("FC-03", "GROUP", "온마루 그룹과 함께하는 새봄"),
         ("FC-04", "RESEARCH", "새봄 리서치 매거진 겨울호"), ("FC-05", "EVENT", "2026 새봄 겨울 음악회")]
FOCUS_HREF = ["sub.html?m=2&amp;s=0&amp;t=0", "sub.html?m=0&amp;s=5&amp;t=2", "sub.html?m=0&amp;s=3&amp;t=3", "sub.html?m=1&amp;s=0&amp;t=2", "sub.html?m=5&amp;s=7&amp;t=0&amp;p=3"]
focus = "".join(f'<a class="focus-card" href="{FOCUS_HREF[i]}">{ph(c, "포커스")}<span class="tag">{t}</span><h3>{h}</h3></a>' for i, (c, t, h) in enumerate(FOCUS))

TRIO = [("CD-01", "History", "새봄이 걸어온 길", "브로슈어 보기"), ("CD-02", "Research", "아이와 가족을 위한 연구", "연구 보기"), ("CD-03", "Giving to", "새봄의 내일에 함께해 주세요", "발전기금 안내")]
TRIO_HREF = ["sub.html?m=0&amp;s=2&amp;t=0", "sub.html?m=1&amp;s=0&amp;t=0", "#"]
trio = "".join(f'<a class="trio-card" href="{TRIO_HREF[i]}">{ph(c, en, "dark")}<div><span class="en">{en}</span><p>{p}</p><span class="more">{m} →</span></div></a>' for i, (c, en, p, m) in enumerate(TRIO))

TL = [("1955", "연기군 교원양성학교 개교"), ("1979", "4년제 새봄대학 인가"), ("1988", "종합대학 새봄대학교 승격"), ("1996", "교육대학원 개원"), ("2005", "의과대학 신설"), ("2012", "세종 캠퍼스 이전 · 새봄대학교병원 개원"), ("2025", "개교 70주년 · 새봄 비전 2035"), ("2026", "온마루 그룹 합류 · 온마루 학교법인 출범")]
tl = "".join(f'<div class="tl-item"><b>{y}</b><p>{t}</p></div>' for y, t in TL)

COLS = [("CL-%02d" % (i + 1), t, w) for i, (t, w) in enumerate([
  ("아이의 놀이가 곧 공부가 되는 이유", "유아교육과 송하윤 교수"), ("AI 시대, 질문하는 힘을 기르는 법", "컴퓨터공학과 임재훈 교수"),
  ("겨울철 아이 면역, 무엇을 챙길까", "의과대학 오세린 교수"), ("작은 도시 세종이 배우는 법", "행정학과 최현석 교수"),
  ("마음의 이름을 불러 주는 연습", "심리학과 배수아 교수"), ("돌봄 노동의 가치를 다시 계산하다", "사회복지학과 강태오 교수"),
  ("한 장의 그림책이 바꾸는 하루", "아동학과 김나린 교수"), ("간호, 기술과 마음 사이", "간호대학 정은재 교수")])]
cols = "".join(f'<a class="col-card" href="sub.html?m=5&amp;s=2&amp;p={16 + i}">{ph(c, "칼럼 썸네일")}<div><h3>{t}</h3><p>{w}</p></div></a>' for i, (c, t, w) in enumerate(COLS))

NEWS = [("새봄은 지금", [("행사", "2026 새봄 겨울 음악회, 세종 시민과 함께"), ("수상", "새봄 학생팀, 전국 대학생 창업경진대회 대상"), ("소식", "새봄대학교, 온마루 그룹 학교법인 출범"), ("소식", "겨울방학 중 도서관 운영 시간 안내"), ("행사", "2학기 종강 나눔장터 열려")]),
        ("연구프론티어", [("연구", "소아 수면과 학습의 관계, 5년 추적 연구 발표"), ("연구", "새봄대학교병원 공동연구팀, 소아 희귀질환 진단법 개발"), ("연구", "유아 언어발달 데이터셋 공개"), ("산학", "세종 지역 기업과 돌봄 로봇 공동 개발"), ("연구", "새봄 리서치 매거진 겨울호 발간")]),
        ("새봄 사람들", [("인물", "교생 실습에서 배운 것 — 유아교육과 4학년"), ("인물", "세종에서 꿈을 키우는 유학생 이야기"), ("인물", "30년 교정을 지킨 시설관리팀 선생님"), ("인물", "새봄 홍보대사 '봄길' 12기 인터뷰"), ("인물", "간호대학 졸업생, 새봄대학교병원으로")])]
NC = 0
def news_panel(i, items):
    global NC
    cards = ""
    for j, (cat, t) in enumerate(items):
        NC += 1
        cards += f'<a class="news-card" href="sub.html?m=5&amp;s=2&amp;p={NC}">{ph("NW-%02d" % NC, "소식 썸네일")}<span class="cat">{cat}</span><h3>{t}</h3><time>2026.12.{20 - j * 3:02d}</time></a>'
    return f'<div class="news-panel" data-panel="news"{" hidden" if i else ""}><div class="news-grid">{cards}</div><div class="foot"><a class="more" href="sub.html?m=5&amp;s=2">View More →</a></div></div>'
news_tabs = "".join(f'<button type="button" class="tab" role="tab" aria-selected="{"true" if i == 0 else "false"}">{n}</button>' for i, (n, _) in enumerate(NEWS))
news = "".join(news_panel(i, it) for i, (_, it) in enumerate(NEWS))

NOTICE = [("학사", "2027학년도 1학기 휴학·복학 신청 안내", "2026.12.18"), ("장학", "2027학년도 1학기 교내 장학금 신청 안내", "2026.12.16"),
          ("일반", "겨울방학 중 셔틀버스 운행 시간 변경", "2026.12.15"), ("채용", "2027년 상반기 직원(일반직) 채용 공고", "2026.12.12"),
          ("학사", "2학기 성적 이의신청 기간 안내", "2026.12.10"), ("일반", "캠퍼스 정기 견학 1월 일정 안내", "2026.12.08")]
def notice_list(cat=None): return "".join(f'<li><a href="sub.html?m=3&amp;s=0&amp;p={i + 1}"><span class="badge">{b}</span><span class="t">{t}</span><time>{d}</time></a></li>' for i, (b, t, d) in enumerate(NOTICE) if cat in (None, b))
notice = notice_list()

SVC = ["포털", "도서관", "LMS", "웹메일", "증명서", "학사일정", "셔틀버스", "오늘의 식단", "대관 예약", "교내 전화번호"]
SI = {'포털': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="4" width="18" height="13" rx="2"/><path d="M8 21h8M12 17v4M3 9h18"/></svg>', '도서관': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 5h6a2 2 0 0 1 2 2v13a2 2 0 0 0-2-2H4zM20 5h-6a2 2 0 0 0-2 2v13a2 2 0 0 1 2-2h6z"/></svg>', 'LMS': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="4" width="18" height="12" rx="2"/><path d="M10 8v4l3.5-2zM7 20h10"/></svg>', '웹메일': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg>', '증명서': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="5" y="3" width="14" height="18" rx="2"/><path d="M9 8h6M9 12h6M9 16h3"/></svg>', '학사일정': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="4" y="5" width="16" height="15" rx="2"/><path d="M4 10h16M8 3v4M16 3v4M8 14h2M14 14h2"/></svg>', '셔틀버스': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="4" y="3" width="16" height="15" rx="3"/><path d="M4 11h16M8 18v3M16 18v3"/><circle cx="8.5" cy="14.5" r=".8" fill="currentColor"/><circle cx="15.5" cy="14.5" r=".8" fill="currentColor"/></svg>', '오늘의 식단': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 3v8a2 2 0 0 0 2 2h0a2 2 0 0 0 2-2V3M7 13v8M17 3c-2 1-3 3.5-3 7h3v11"/></svg>', '대관 예약': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="4" y="5" width="16" height="15" rx="2"/><path d="M4 10h16M8 3v4M16 3v4M9 15l2 2 4-4"/></svg>', '교내 전화번호': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 3h3l2 5-2.5 1.5a11 11 0 0 0 6 6L16 13l5 2v3a2 2 0 0 1-2 2A16 16 0 0 1 4 5a2 2 0 0 1 2-2z"/></svg>'}
SVC_HREF = {"포털": "#", "도서관": "sub.html?m=3&amp;s=2&amp;t=1", "LMS": "#", "웹메일": "#", "증명서": "sub.html?m=4&amp;s=4", "학사일정": "sub.html?m=4&amp;s=0&amp;t=0", "셔틀버스": "sub.html?m=3&amp;s=3&amp;t=1", "오늘의 식단": "sub.html?m=3&amp;s=3&amp;t=2", "대관 예약": "sub.html?m=3&amp;s=3&amp;t=4", "교내 전화번호": "sub.html?m=0&amp;s=6&amp;t=4"}
svc = "".join(f'<a href="{SVC_HREF[s]}"><i>{SI[s]}</i>{s}</a>' for s in SVC)

NUMS = [("단과대학", "7", "개"), ("학과·전공", "30", "개"), ("재학생", "약 9,000", "명"), ("전임교원", "438", "명"), ("새봄대학교병원 병상", "약 300", "병상"), ("국제 협력 대학", "46", "곳"), ("연구소", "18", "곳"), ("개교", "1955", "년")]
nums = "".join(f'<div><small>{a}</small><b>{b}<em>{c}</em></b></div>' for a, b, c in NUMS)

FEED = ["첫눈 내린 본관 앞", "도서관 열람실의 밤", "겨울 음악회 리허설", "새봄 잔디광장", "학생식당 오늘의 메뉴", "졸업 사진 촬영 날"]
feed = "".join(f'<a class="feed-card" href="sub.html?m=5&amp;s=5">{ph("SN-%02d" % (i + 1), "SNS")}<p>{t}</p></a>' for i, t in enumerate(FEED))

def ctrl(): return f'<div class="ctrl"><button type="button" data-dir="-1" aria-label="이전">{I["prev"]}</button><button type="button" data-dir="1" aria-label="다음">{I["next"]}</button></div>'

INDEX = f"""<main id="main">
<!-- 1. 비주얼(히어로) — 영상 배경 슬라이드 -->
<section class="hero" aria-label="메인 비주얼" aria-roledescription="carousel">
  {hero}
  <div class="hero-util"><div class="inner">
    <span class="num"><b>01</b><i>/</i>{len(HERO):02d}</span>
    <span class="bar"><i></i></span>
    <button type="button" data-prev aria-label="이전 슬라이드">{I['prev']}</button>
    <button type="button" data-play aria-label="슬라이드 정지">{I['pause']}</button>
    <button type="button" data-next aria-label="다음 슬라이드">{I['next']}</button>
    <button type="button" data-sound aria-pressed="false" aria-label="영상 음성 재생">{I['vol']}</button>
  </div></div>
</section>

<!-- 2. 새봄 포커스 -->
<section class="sec focus" data-rail><div class="inner">
  <div class="sec-hd"><div><span class="eyebrow">Saebom Focus</span><h2>새봄 포커스</h2></div>{ctrl()}</div>
  <div class="rail">{focus}</div>
</div></section>

<!-- 3. 새봄다움 소개 -->
<section class="intro"><div class="inner">
  <small>WHO WE ARE</small>
  <h2>미래를 여는 새봄다움</h2>
  <p>새봄대학교는 '다시 오는 봄'처럼 누구에게나 새로 시작할 수 있는 배움을 엽니다. 사람을 아끼는 마음으로 가르치고, 지역과 함께 연구하며, 다음 세대의 하루를 더 기분 좋게 만드는 대학이 되겠습니다.</p>
  <p class="intro-vision">새봄 비전 2035 · 사람의 하루를 돌보는 배움, 다시 오는 봄을 여는 대학</p>
  <a class="intro-more" href="sub.html?m=0&amp;s=1">새봄비전 자세히 보기</a>
</div></section>

<!-- 4. History · Research · Giving -->
<section class="trio"><div class="inner"><div class="trio-grid">{trio}</div></div></section>

<!-- 5. 새봄의 발자취 (연표) -->
<section class="history" data-rail>
  {ph("HS-00", "발자취 배경", "dark")}
  <div class="inner">
    <div class="sec-hd"><div><span class="eyebrow">Our History</span><h2>새봄의 발자취</h2></div><div style="display:flex;gap:20px;align-items:center">{ctrl()}<a class="more" href="sub.html?m=0&amp;s=2&amp;t=1">새봄의 발자취 →</a></div></div>
    <div class="rail tl">{tl}</div>
  </div>
</section>

<!-- 6. 지속가능성 · 품질 -->
<section class="sec sustain"><div class="inner"><div class="grid">
  <h2>지속 가능한 대학,<br>믿을 수 있는 교육</h2>
  <div>
    <p>새봄대학교는 안전 · 투명함 · 배려라는 온마루 그룹의 공통 가치를 대학 운영의 기준으로 삼습니다. 교육의 질을 꾸준히 점검하고, 그 결과를 구성원과 지역에 투명하게 공개합니다.</p>
    <p>캠퍼스의 에너지와 자원을 아끼고, 지역 사회와 함께 나누는 활동을 이어 갑니다.</p>
    <div class="chips"><span>교육 품질 인증</span><span>대학정보공시</span><span>탄소중립 캠퍼스</span><span>지역 나눔</span><span>안전·보건 방침</span></div>
  </div>
</div></div></section>

<!-- 7. 새봄의 시선 (교수 칼럼) -->
<section class="sec column" data-rail><div class="inner">
  <div class="sec-hd"><div><span class="eyebrow">Saebom Insight</span><h2>새봄의 시선</h2></div><div style="display:flex;gap:20px;align-items:center">{ctrl()}<a class="more" href="sub.html?m=5&amp;s=2">View More →</a></div></div>
  <div class="rail">{cols}</div>
</div></section>

<!-- 8. 새봄소식 (탭 3개) -->
<section class="sec news"><div class="inner">
  <div class="sec-hd"><div><span class="eyebrow">Saebom News</span><h2>새봄소식</h2></div><div class="tabs" role="tablist" data-tabs="news">{news_tabs}</div></div>
  {news}
</div></section>

<!-- 9·10. 공지사항 + 새봄 캘린더 -->
<section class="sec board" style="padding-top:0"><div class="inner"><div class="grid">
  <div>
    <div class="sec-hd"><h2>공지사항</h2><a class="more" href="sub.html?m=3&amp;s=0">View More →</a></div>
    <div class="tabs notice-tabs" role="tablist" data-tabs="notice"><button type="button" class="tab" role="tab" aria-selected="true">전체</button><button type="button" class="tab" role="tab" aria-selected="false">학사</button><button type="button" class="tab" role="tab" aria-selected="false">장학</button><button type="button" class="tab" role="tab" aria-selected="false">채용</button></div>
    <ul class="n-list" data-panel="notice">{notice}</ul>
    <ul class="n-list" data-panel="notice" hidden>{notice_list("학사")}</ul>
    <ul class="n-list" data-panel="notice" hidden>{notice_list("장학")}</ul>
    <ul class="n-list" data-panel="notice" hidden>{notice_list("채용")}</ul>
  </div>
  <div>
    <div class="sec-hd"><h2>새봄 캘린더</h2><a class="more" href="sub.html?m=4&amp;s=0&amp;t=0">학사일정 →</a></div>
    <div class="cal" data-cal>
      <div class="cal-hd"><strong></strong><div class="ctrl"><button type="button" data-cal-prev aria-label="이전 달">{I['prev']}</button><button type="button" data-cal-next aria-label="다음 달">{I['next']}</button></div></div>
      <table><thead><tr><th>일</th><th>월</th><th>화</th><th>수</th><th>목</th><th>금</th><th>토</th></tr></thead><tbody></tbody></table>
      <ul class="cal-ev"></ul>
    </div>
  </div>
</div></div></section>

<!-- 11. 주요 서비스 -->
<section class="services" data-rail><div class="inner">
  <div class="rail svc">{svc}</div>
</div></section>

<!-- 12. 숫자로 보는 새봄 -->
<section class="sec numbers">
  {ph("NB-00", "숫자 섹션 배경", "dark")}
  <div class="inner">
    <div class="sec-hd"><div><span class="eyebrow">Saebom in Numbers</span><h2>숫자로 보는 새봄</h2></div><span class="tmp" style="color:rgba(255,255,255,.6)">2026.04.01 대학정보공시 기준</span></div>
    <div class="num-grid">{nums}</div>
  </div>
</section>

<!-- 13. 커뮤니티 -->
<section class="sec community" data-rail><div class="inner">
  <div class="sec-hd"><div><span class="eyebrow">Community</span><h2>새봄과 연결되기</h2></div>{ctrl()}</div>
  <div class="sns-row" style="margin-bottom:30px">{"".join(f'<a href="sub.html?m=5&amp;s=5">{v[0]}{v[1]}</a>' for v in SN.values())}</div>
  <div class="rail">{feed}</div>
</div></section>

<!-- 14. 홈페이지 의견 게시판 -->
<section class="opinion"><div class="inner">
  <a href="#"><div><strong>홈페이지 의견 게시판</strong><span>새봄대학교 홈페이지에 바라는 점을 들려주세요.</span></div><span class="more">의견 남기기 →</span></a>
</div></section>
</main>

"""
page("index.html", "새봄대학교 | SAEBOM UNIVERSITY", ["common", "main"], INDEX, ["main"], "home")

# ---------------- 서브 페이지 틀 ----------------
SUB = f"""<main id="main">
<section class="sub-vis">{ph("SV-00", "서브 상단 배경", "dark")}<div class="inner"><p class="sub-cat" data-sub-cat></p><h2 data-sub-title></h2></div></section>
<div class="loc"><div class="inner"><a href="index.html" class="home" aria-label="홈"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 11l8-7 8 7M6 9.5V20h12V9.5"/></svg></a><span data-sub-path></span><button type="button" class="share"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="6" cy="12" r="2.5"/><circle cx="18" cy="6" r="2.5"/><circle cx="18" cy="18" r="2.5"/><path d="M8.2 10.8l7.6-3.6M8.2 13.2l7.6 3.6"/></svg>공유</button></div></div>
<div class="inner sub-body">
  <aside class="lnb"><h3 data-sub-cat></h3><ul data-lnb></ul></aside>
  <article class="sub-content">
    <div class="tab3" data-tab3></div>
    <h3 class="h-title" data-sub-title></h3>
    <div class="page-body" data-page><p class="lead">내용을 불러오고 있어요.</p></div>
  </article>
</div>
</main>
"""
page("sub.html", "새봄대학교 | 서브 페이지", ["common", "sub"], SUB, ["sub"])

SITEMAP = """<main id="main">
<section class="sub-vis"><div class="ph dark" data-slot="SV-00" data-label="서브 상단 배경"></div><div class="inner"><p class="sub-cat">기타안내</p><h2>사이트맵</h2></div></section>
<div class="loc"><div class="inner"><a href="index.html">홈</a><span> › 기타안내 › 사이트맵</span></div></div>
<div class="inner"><div class="fullmenu sitemap" data-fullmenu></div></div>
</main>
"""
page("sitemap.html", "새봄대학교 | 사이트맵", ["common", "sub"], SITEMAP)
