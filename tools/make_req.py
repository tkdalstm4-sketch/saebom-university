# 새봄대학교 사진·영상 요청 누적 zip 만들기. 실행: python3 tools/make_req.py
# 사이트를 훑어서 아직 비어 있는 자리(.ph)만 담아요. 사진이 들어간 자리는 자동으로 빠져요.
import re, os, csv, io, zipfile, datetime, collections
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TODAY = datetime.date.today().strftime("%Y%m%d")
NAME = f"SAEBOM-UNIV_사진영상요청_누적_{TODAY}"
URL = "https://saebom-university.pages.dev/"
R = {"16:9": "1920×1080", "21:9": "2520×1080", "16:10": "1600×1000", "4:3": "1600×1200", "3:2": "1800×1200", "4:5": "1200×1500", "1:1": "1200×1200", "3:4": "1200×1600"}

PRE = ("Photorealistic editorial photograph of a modern Korean university campus in Sejong City, South Korea, "
       "warm natural light, clean contemporary architecture with light stone, glass and warm wood, calm and hopeful mood, "
       "shot on a full-frame camera, 35mm lens, soft depth of field, no text, no logos")
NEG = ("text, letters, signage words, logo, emblem, watermark, real university names, Yonsei, Seoul National University, "
       "crowd faces close-up, distorted hands, extra fingers, cartoon, illustration, 3d render, oversaturated, harsh flash, night club lighting")

PAGE_NAME = {}
F_VID, F_MAIN, F_STORY, F_NEWS, F_ETC = "1_히어로_영상", "2_메인_큰사진", "3_칼럼_썸네일", "4_새봄소식_썸네일", "5_SNS_팝업_서브"
# 코드: (폴더, 제목, 비율, 장면, 꼭 넣을 것, 피할 것, 영문 프롬프트, 메모)
D = {
 "UV-01": (F_VID, "히어로 영상 1 · 새봄의 아침", "16:9", "이른 봄 아침, 캠퍼스 본관과 중앙 잔디광장. 천천히 앞으로 미끄러지듯 움직이는 드론 컷. 첫 햇살이 건물 유리에 비침.",
           "본관 전경, 잔디광장, 멀리 걸어가는 학생 몇 명(작게), 연한 연둣빛 나무", "건물 간판 글자, 실존 대학 건물과 똑같은 모양",
           PRE + ", slow cinematic aerial drone push-in over a central green lawn toward the main hall at sunrise in early spring, fresh pale green trees, a few small students walking, gentle lens flare",
           "영상 10~15초, 1920×1080 이상, 무음 루프(처음과 끝이 자연스럽게 이어지게). 첫 프레임이 포스터로 쓰여요. 화면 왼쪽 아래에 큰 제목 글자가 올라가니 그쪽은 너무 밝거나 복잡하지 않게."),
 "UV-02": (F_VID, "히어로 영상 2 · 하루의 모든 순간이 배움", "16:9", "강의실 → 도서관 → 잔디밭으로 이어지는 학생들의 하루. 짧은 컷 3~4개를 이어 붙인 몽타주.",
           "밝은 강의실 뒷모습, 도서관 열람실 손·책, 잔디밭에서 웃는 학생들(멀리)", "얼굴 정면 클로즈업, 화면 속 읽히는 글자",
           PRE + ", cinematic montage of student life: students seen from behind in a bright lecture hall, hands turning pages in a sunlit library, friends laughing on the lawn in the distance, smooth gimbal motion",
           "영상 10~15초 무음 루프. 컷이 바뀔 때 부드럽게 디졸브. 왼쪽 아래 제목 자리 비우기."),
 "UV-03": (F_VID, "히어로 영상 3 · 아이와 가족의 내일을 연구", "16:9", "연구실에서 일하는 연구원의 손, 유리창 너머 보이는 새봄대학교병원 건물(민트 포인트). 연구와 병원이 이어지는 느낌.",
           "실험대·현미경·노트에 쓰는 손, 창밖 병원 건물, 흰 가운", "주사 바늘, 피, 아픈 아이, 병원 로고 글자",
           PRE + ", inside a bright research laboratory, close-up of a researcher's gloved hands adjusting a microscope, white lab coat, through the large window a modern children's university hospital building with soft mint accents, slow dolly",
           "영상 10~15초 무음 루프. 창밖 병원은 새봄대학교병원 사이트 톤(로빈 민트 #8FCFCB 포인트)과 맞추면 좋아요."),
 "FC-01": (F_MAIN, "포커스 · 2027학년도 신입생 모집", "16:10", "입학 안내 데스크 앞에서 상담받는 예비 신입생과 보호자 뒷모습.", "밝은 로비, 브로슈어", "읽히는 글자", PRE + ", admissions information desk in a bright university lobby, a prospective student and parent seen from behind talking with a staff member, brochures on the desk", ""),
 "FC-02": (F_MAIN, "포커스 · 캠퍼스 정기 견학", "16:10", "학생홍보대사가 방문객 무리에게 캠퍼스를 안내하는 장면.", "안내하는 학생(옆모습), 방문객 뒷모습, 캠퍼스 길", "얼굴 정면", PRE + ", a student ambassador guiding a small group of visitors along a tree-lined campus path, seen from the side and behind", ""),
 "FC-03": (F_MAIN, "포커스 · 온마루 그룹과 함께하는 새봄", "16:10", "새 학교법인 출범을 상징하는 장면. 본관 앞 계단, 정장 차림 사람들이 작게.", "본관 계단, 맑은 하늘, 은은한 초록 포인트(온마루 그린 #137A54 계열 화분·나무)", "로고, 현수막 글자", PRE + ", wide shot of the main hall front steps under a clear sky, a few people in business attire small in frame, potted green trees", "그룹 대표색 온마루 그린이 살짝 보이면 좋아요."),
 "FC-04": (F_MAIN, "포커스 · 새봄 리서치 매거진 겨울호", "16:10", "책상 위에 놓인 연구 매거진과 커피, 겨울 햇살.", "잡지 표지(글자 없이 이미지만), 머그컵, 창가 빛", "읽히는 표지 글자", "Photorealistic still life of a research magazine with a blank abstract cover on a wooden desk beside a coffee mug, soft winter window light, no text", ""),
 "FC-05": (F_MAIN, "포커스 · 겨울 음악회", "16:10", "대강당 무대 위 현악 앙상블 리허설, 객석 쪽에서 본 넓은 컷.", "따뜻한 무대 조명, 악기", "관객 얼굴", PRE + ", university auditorium stage with a student string ensemble rehearsing, warm stage lights, seen from the empty audience seats", ""),
 "CD-01": (F_MAIN, "History 카드", "4:5", "오래된 벽돌 본관과 담쟁이, 세월이 느껴지는 첫 건물.", "벽돌, 아치형 창, 담쟁이", "실존 대학 건물 모양", PRE + ", vertical shot of a historic red-brick university building with arched windows and ivy, late afternoon light", "카드 아래쪽에 흰 글자가 올라가요 — 아래 1/3은 어둡고 단순하게."),
 "CD-02": (F_MAIN, "Research 카드", "4:5", "연구실 창가에서 데이터를 보는 연구자 뒷모습.", "모니터(글자 흐리게), 흰 가운", "읽히는 화면 글자", PRE + ", vertical shot of a researcher seen from behind looking at blurred data on monitors in a modern lab by a window", "아래 1/3 단순하게."),
 "CD-03": (F_MAIN, "Giving to 카드", "4:5", "캠퍼스 벤치에 놓인 손글씨 카드와 꽃 한 송이, 나눔의 느낌.", "벤치, 꽃, 봄빛", "읽히는 글씨", PRE + ", vertical shot of a single spring flower and a small handwritten card with illegible writing resting on a wooden campus bench, bokeh background", "아래 1/3 단순하게."),
 "HS-00": (F_MAIN, "새봄의 발자취 배경", "21:9", "해 질 녘 캠퍼스 전경, 옛 건물과 새 건물이 함께 보이는 넓은 컷.", "옛 벽돌 건물 + 새 유리 건물, 노을", "글자", PRE + ", ultra-wide panoramic view of the campus at dusk, old brick buildings and new glass buildings side by side, golden hour sky", "위에 흰 글자와 연표가 올라가고 어둡게 덮여요. 전체적으로 차분하게."),
 "NB-00": (F_MAIN, "숫자로 보는 새봄 배경", "21:9", "도서관 큰 열람실을 위에서 내려다본 넓은 컷.", "긴 책상, 책장, 작은 사람들", "글자", PRE + ", ultra-wide high-angle view of a grand university library reading room with long desks and tall bookshelves, small students studying", "어둡게 덮여 숫자가 올라가요."),
 "SV-00": (F_MAIN, "서브 페이지 상단 배경", "21:9", "캠퍼스 가로수길 또는 건물 외벽 디테일, 너무 복잡하지 않은 넓은 컷.", "가로수길, 하늘", "글자", PRE + ", ultra-wide calm shot of a tree-lined campus avenue with soft sky, minimal composition", "모든 서브 페이지 상단에 공통으로 쓰여요. 높이가 낮게 잘려요(가운데 띠 위주)."),
 "SB-01": (F_ETC, "서브 본문 사진 1", "3:2", "강의실 수업 장면(뒷모습).", "칠판·스크린(글자 흐리게)", "얼굴 정면", PRE + ", students in a lecture seen from behind, professor at a blurred screen", "서브 페이지 틀 견본용."),
 "SB-02": (F_ETC, "서브 본문 사진 2", "3:2", "캠퍼스 카페 또는 라운지.", "창가, 노트북", "글자", PRE + ", bright student lounge with large windows, laptops and coffee on tables", "서브 페이지 틀 견본용."),
 "PU-01": (F_ETC, "팝업존 이미지", "4:5", "입학 안내 팝업 배경. 봄꽃 가지와 캠퍼스, 글자를 넣을 여백.", "위쪽 여백(나중에 글자를 올려요)", "글자", PRE + ", vertical shot of cherry blossom branches framing a campus building, generous empty sky at the top", "글자는 사진에 넣지 말고, 나중에 사이트에서 올려요."),
}
COL = ["아이의 놀이가 곧 공부가 되는 이유|블록 놀이하는 아이 손, 유아교육 교구|children's hands playing with wooden blocks on a classroom table",
       "AI 시대, 질문하는 힘|노트북과 손으로 쓴 메모, 물음표 느낌|a laptop and handwritten notes on a desk, soft light",
       "겨울철 아이 면역|따뜻한 차와 귤, 목도리|a cup of warm tea, tangerines and a knitted scarf on a table",
       "작은 도시 세종이 배우는 법|세종 호수공원 같은 도시 풍경(실제 랜드마크 그대로는 피하기)|a calm lakeside modern Korean city skyline at morning",
       "마음의 이름을 불러 주는 연습|창가 의자와 노트, 차분한 상담실|a quiet counseling room with an armchair, notebook and window light",
       "돌봄 노동의 가치|맞잡은 어른과 아이의 손|an adult's hand holding a child's hand, warm tones",
       "한 장의 그림책이 바꾸는 하루|펼쳐진 그림책(그림만, 글자 흐리게)|an open picture book with blurred illustrations on a rug",
       "간호, 기술과 마음 사이|청진기와 간호사의 손|a nurse's hands holding a stethoscope, soft mint background"]
for i, c in enumerate(COL):
    t, sc, en = c.split("|")
    D["CL-%02d" % (i + 1)] = (F_STORY, f"칼럼 · {t}", "4:3", sc, "주제를 한눈에 보여 주는 사물·손", "교수 얼굴, 글자", "Photorealistic editorial still life, " + en + ", natural light, no text", "")
NEWS = ["겨울 음악회 공연 장면", "창업경진대회 시상(뒷모습·트로피)", "학교법인 출범 기념 본관 앞", "겨울 도서관 내부", "종강 나눔장터 부스",
        "소아 수면 연구(잠든 아이 침대 디테일, 얼굴 없음)", "공동연구팀 실험실", "유아 언어발달 연구 교구", "돌봄 로봇 시제품", "리서치 매거진 지면",
        "교생 실습 유치원 교실(빈 교실)", "유학생 뒷모습과 캠퍼스", "시설관리 선생님 손과 공구", "홍보대사 단체 뒷모습", "졸업 가운 뒷모습"]
NEWS_EN = ["a student orchestra performing a winter concert on stage", "students on stage receiving a trophy at a startup competition, seen from behind", "ceremony guests gathered in front of the main hall steps", "a cozy university library interior in winter", "student booths at a campus charity flea market",
        "detail of a neatly made child's bed with a soft night light, no person", "researchers working together in a bright laboratory", "colorful language-learning picture cards and toys on a research table", "a small friendly care-robot prototype on a lab bench", "an open research magazine spread with blurred photos",
        "an empty bright kindergarten classroom with small chairs", "an international student walking across campus, seen from behind", "a facility manager's hands holding tools by a campus building", "a group of student ambassadors in matching jackets seen from behind", "graduates in gowns seen from behind on the lawn"]
for i, t in enumerate(NEWS):
    D["NW-%02d" % (i + 1)] = (F_NEWS, f"새봄소식 · {t}", "16:10", t + ".", "기사 내용이 짐작되는 장면", "얼굴 정면, 글자", PRE + ", news photo of " + NEWS_EN[i], "NW-01·06·11은 탭의 큰 첫 카드라 더 공들인 컷으로.")
FEED = ["첫눈 내린 본관 앞", "도서관 열람실의 밤", "겨울 음악회 리허설", "잔디광장", "학생식당 오늘의 메뉴(식판 위)", "졸업 사진 촬영 날(학사모 던지기)"]
FEED_EN = ["the main hall after the first snowfall", "a library reading room glowing at night", "a winter concert rehearsal backstage", "a sunny green campus lawn", "a cafeteria meal tray with Korean dishes", "graduates throwing caps into the sky, seen from behind"]
for i, t in enumerate(FEED):
    D["SN-%02d" % (i + 1)] = (F_ETC, f"SNS · {t}", "1:1", t + ". 인스타그램 피드 느낌.", "정사각형 구도", "글자", PRE + ", square instagram-style photo of " + FEED_EN[i], "")

pat = re.compile(r'<div(?=[^>]*class="ph[ "])(?=[^>]*data-slot="([^"]+)")[^>]*></div>')
empty = {}
for f in sorted(os.listdir(ROOT)):
    if f.endswith(".html"):
        t = open(os.path.join(ROOT, f), encoding="utf-8").read()
        for m in pat.finditer(t):
            empty.setdefault(m.group(1), f)
empty = {c: f for c, f in empty.items() if not c.startswith("HV-")}   # 히어로는 make_hero_req.py

# 서브 페이지 본문(pages/열쇠.html)의 빈 자리 — 요청 내용은 자리의 data-* 에 함께 적혀 있어요
import html.parser, json as _json
_menu = _json.loads(re.search(r"window\.MENU = (\[.*?\]);\s*\n", open(os.path.join(ROOT, "js/menu.js"), encoding="utf-8").read(), re.S).group(1))
F_SUBS = ["6_서브_새봄소개", "7_서브_연구산학", "8_서브_입학교육", "9_서브_대학생활", "10_서브_학사지원", "11_서브_홍보아카이브", "12_서브_기타안내"]
class _P(html.parser.HTMLParser):
    def __init__(s): super().__init__(); s.found = []
    def handle_starttag(s, tag, a):
        a = dict(a)
        if tag == "div" and "ph" in (a.get("class") or "").split() and a.get("data-slot"): s.found.append(a)
PDIR = os.path.join(ROOT, "pages")
for f in sorted(os.listdir(PDIR)) if os.path.isdir(PDIR) else []:
    if not f.endswith(".html"): continue
    key = f[:-5]; n = [int(x) for x in key.split("-")]
    top, mid = _menu[n[0]][0], _menu[n[0]][1][n[1]]
    title = mid[1][n[2]] if len(n) > 2 else mid[0]
    url = "sub.html?m=%d&s=%d" % (n[0], n[1]) + ("&t=%d" % n[2] if len(n) > 2 else "")
    pp = _P(); pp.feed(open(os.path.join(PDIR, f), encoding="utf-8").read())
    for a in pp.found:
        c = a["data-slot"]
        if c in D or c in empty: continue
        D[c] = (F_SUBS[n[0]], f"{title} · {a.get('data-label','')}", a.get("data-ratio", "3:2"), a.get("data-scene", ""), a.get("data-must", ""),
                a.get("data-avoid", "") or "읽히는 글자, 얼굴 정면 클로즈업", PRE + ", " + a.get("data-en", ""), a.get("data-note", ""))
        empty[c] = url
        PAGE_NAME[c] = f"{top} › {mid[0]}" + (f" › {title}" if len(n) > 2 else "")
missing = [c for c in empty if c not in D]
assert not missing, f"요청 데이터가 없는 자리: {missing}"
codes = [c for c in D if c in empty]
groups = collections.OrderedDict((fo, [c for c in codes if D[c][0] == fo]) for fo in (F_VID, F_MAIN, F_STORY, F_NEWS, F_ETC, *F_SUBS))

def item(c):
    fo, title, ratio, scene, must, avoid, prompt, note = D[c]
    vid = fo == F_VID
    out = f"""### {c} · {title}

| 항목 | 내용 |
|---|---|
| 파일 이름 | `{c}.{'mp4' if vid else 'png'}` {'(mp4 · H.264)' if vid else '(또는 jpg · webp)'} |
| 비율 · 권장 크기 | {ratio} · {R[ratio]} |
| 쓰이는 곳 | {PAGE_NAME.get(c, empty[c].replace('.html', '') + ' 페이지')} ({URL}{empty[c]}) |

- **장면**: {scene}
- **꼭 넣을 것**: {must}
- **피할 것**: {avoid}
- **프롬프트(영문)**:
```
{prompt}
```
- **부정 프롬프트**: `{NEG}`
"""
    if note: out += f"- **메모**: {note}\n"
    return out + "\n---\n\n"

def csv_text(rows):
    b = io.StringIO(); w = csv.writer(b); w.writerow(["코드", "파일명", "제목", "비율", "권장 크기", "페이지", "메모"]); w.writerows(rows)
    return "\ufeff" + b.getvalue()

COMMON = f"""# 공통 설정 (모든 사진·영상에 적용)

## 학교 한 줄 소개
새봄대학교는 세종에 있는 가상의 대학이에요. 1955년 연기군의 교원양성학교로 시작해 지금은 7개 단과대학(교육·아동가족·사회과학·보건과학·IT공학·간호·의과)이 있고, 2026년 하반기 온마루 그룹에 합류해 그룹이 세운 학교법인이 운영하고, 새봄대학교병원(소아 중점 대학병원)과 한 가족이에요.
대학 키 컬러는 병원과 같은 **진한 민트 #2B7470 · 로빈 민트 #8FCFCB**예요. 사진 전체를 민트로 물들이지 말고, 흰 돌·유리·우드·초록 캠퍼스 색 속에 민트가 소품·의자·유리 반사로 살짝 보이게 해 주세요.

## 사진 톤
- 실사. 밝고 따뜻한 자연광, 봄~초겨울 사이의 맑은 날.
- 깨끗한 현대식 캠퍼스 + 일부 오래된 벽돌 건물. 실존 대학(연세대 등) 건물과 똑같아 보이지 않게.
- 사람은 작게, 뒷모습·옆모습·손 위주. 얼굴 정면 클로즈업은 피해요.
- 간판·현수막·화면 글자는 읽히지 않게. 실존 로고·학교 이름은 넣지 않아요.
- 큰 글자가 올라가는 자리(히어로, 카드, 배경)는 메모에 적어 두었어요. 그쪽은 단순하게.

## 공통 프롬프트 접두어
```
{PRE}
```

## 공통 부정 프롬프트
```
{NEG}
```

## 파일 규칙
| 항목 | 기준 |
|---|---|
| 파일 이름 | **코드 그대로** (예: `FC-01.png`, `UV-01.mp4`) |
| 사진 | png · jpg · webp, 각 항목의 권장 크기 이상 |
| 영상 | mp4(H.264), 1920×1080 이상, 10~15초, 무음, 처음과 끝이 이어지는 루프 |

## 보내실 때
1. 코드 이름으로 저장해 채팅에 올려 주세요. 일부만 먼저 줘도 돼요.
2. 제가 하는 일: 크기 맞추기 · WebP(영상은 용량 줄이기) 변환 → 코드 자리에 연결 → PC·모바일 확인 → 올리기
3. 받은 것은 다음 누적 zip에서 자동으로 빠져요.
"""
DESC = {F_VID: "히어로 영상 3편 (무음 루프)", F_MAIN: "포커스 5 · 카드 3 · 큰 배경 3 (발자취·숫자·서브 상단)", F_STORY: "새봄의 시선 교수 칼럼 썸네일 8", F_NEWS: "새봄소식 탭 3개 × 5장", F_ETC: "SNS 피드 6 · 팝업 1", **{f: "서브 페이지 본문 사진 (페이지별)" for f in F_SUBS}}
nv = len(groups[F_VID]); ni = len(codes) - nv
readme = f"""# 새봄대학교 사진·영상 요청 (누적 {TODAY})

사이트에서 비어 있는 자리를 모두 모았어요. **사진 {ni}장 + 영상 {nv}편**이에요.

| 폴더 | 개수 | 내용 |
|---|---|---|
""" + "".join(f"| {fo} | {len(cs)} | {DESC[fo]} |\n" for fo, cs in groups.items() if cs) + """
## 들어 있는 것
- `공통설정.md` — 톤, 금지 사항, 접두어·부정 프롬프트, 파일 규칙
- `요청목록_전체.csv` — 전체 목록 (엑셀로 열어 체크하며 쓰기)
- 각 폴더의 `프롬프트.md` / `요청목록.csv`

히어로 슬라이드(HV-01~05)는 따로 만든 히어로 요청 zip에 있어요.

## 우선순위 추천
1. `CD-01~03` · `HS-00` · `SV-00` — 홈과 모든 서브 페이지 상단 인상을 정하는 것들
2. `AB-01`(총장) · `AB-14`(이사장) · `AB-28`(캠퍼스 전경) · `AB-32`·`AB-34`(안내도·약도 일러스트) — 새봄소개의 얼굴
3. `FC-01~05` · `NW-01 · NW-06 · NW-11` (탭 큰 카드)
4. 나머지 서브 페이지 사진 (폴더 6~11)

## 서브 페이지 사진 넣는 법
서브 페이지 본문은 `pages/열쇠.html` 조각이에요. 사진을 보내 주시면 제가 `images/코드.webp`로 바꿔 해당 자리에 넣어요.
"""
os.makedirs("/home/claude/pack", exist_ok=True)
zp = f"/home/claude/pack/{NAME}.zip"
rows_all = []
with zipfile.ZipFile(zp, "w", zipfile.ZIP_DEFLATED) as z:
    z.writestr(f"{NAME}/README.md", readme); z.writestr(f"{NAME}/공통설정.md", COMMON)
    for fo, cs in groups.items():
        if not cs: continue
        rows = [[c, c + (".mp4" if fo == F_VID else ".png"), D[c][1], D[c][2], R[D[c][2]], PAGE_NAME.get(c, empty[c]), D[c][7]] for c in cs]
        rows_all += rows
        z.writestr(f"{NAME}/{fo}/프롬프트.md", f"# {fo}\n\n{len(cs)}개. 공통 설정은 `../공통설정.md` 를 먼저 봐 주세요.\n\n" + "".join(item(c) for c in cs))
        z.writestr(f"{NAME}/{fo}/요청목록.csv", csv_text(rows))
    z.writestr(f"{NAME}/요청목록_전체.csv", csv_text(rows_all))
print(zp, "사진", ni, "영상", nv)
