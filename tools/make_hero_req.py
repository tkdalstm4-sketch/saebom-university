# 새봄대학교 히어로(메인 비주얼) 제작 요청 zip. 실행: python3 tools/make_hero_req.py
# 연세대 메인 비주얼 구조: 화면 꽉 찬 슬라이드 5장(영상 2 + 사진 3), 투명 헤더가 위에 얹힘, 하단 띠에 번호·조작 버튼.
import os, io, csv, zipfile, datetime
from PIL import Image, ImageDraw, ImageFont
TODAY = datetime.date.today().strftime("%Y%m%d")
NAME = f"SAEBOM-UNIV_히어로요청_{TODAY}"

PRE = ("Photorealistic cinematic photograph, modern Korean university campus in Sejong City, South Korea, "
       "natural light, clean contemporary architecture of light stone, glass and warm wood, subtle dark-mint (#2B7470) and robin-mint (#8FCFCB) accents in props only, "
       "full-frame camera, 35mm lens, no readable text, no logos")
NEG = ("readable text, letters, garbled text, logo, emblem, watermark, real university names, Yonsei, real people likeness, "
       "faces in sharp close-up, distorted hands, extra fingers, cartoon, illustration, 3d render, oversaturated, heavy vignette")

# 코드, 종류, 제목, 사이트에 올라갈 글자(임시), 장면, 꼭 넣을 것, 피할 것, 영문 프롬프트, 메모
S = [
 ("HV-01", "영상", "새봄 홍보영상 '새봄다움'",
  "새봄대학교 홍보영상 '새봄다움' / 다시 오는 봄처럼, 누구나 새로 시작할 수 있는 배움을 엽니다.",
  "새봄의 하루를 담은 브랜드 필름. 이른 아침 본관과 잔디광장 드론 컷 → 강의실 뒷모습 → 도서관 창가의 손과 책 → 해 질 녘 캠퍼스를 걷는 학생들. 4~5컷을 부드럽게 이어 붙여요.",
  "본관 전경 드론 컷, 연둣빛 봄 나무, 학생 뒷모습·옆모습, 마지막 컷은 노을",
  "얼굴 정면 클로즈업, 읽히는 간판 글자, 빠른 컷 전환",
  PRE + ", cinematic brand film montage: slow aerial drone push-in over a green lawn toward the main hall at sunrise in spring, students seen from behind in a bright lecture hall, hands turning pages by a sunlit library window, students walking across campus at golden hour, smooth gimbal motion",
  "20~30초 무음 루프(첫 프레임과 마지막 프레임이 비슷하게). 첫 프레임이 영상 로딩 전 포스터로 쓰여요."),
 ("HV-02", "사진", "행사 현장 · 온마루 학교법인 출범 선포식",
  "새봄대학교 학교법인 출범 선포식 / 온마루 그룹과 함께 새로운 봄을 시작합니다.",
  "대강당 무대. 큰 화면 앞에서 연설하는 사람(작게, 멀리), 객석을 가득 채운 사람들의 뒷모습. 무대 양옆 대형 화면. 연세대 히어로 2번처럼 '행사 기록 사진' 느낌.",
  "무대 조명, 큰 스크린(진한 민트 바탕에 새싹 같은 추상 그래픽만), 객석 뒷모습, 강연대",
  "스크린·현수막 속 글자(생성하면 글자가 깨져요), 실존 인물 얼굴, 실존 학교 로고",
  PRE + ", wide event photograph inside a university auditorium during a foundation ceremony, a speaker small on a stage in front of a huge screen showing an abstract dark-mint graphic with a sprout motif, two side screens, rows of audience seen from behind, warm stage spotlights, documentary style",
  "스크린은 비워 두거나 추상 그래픽만 넣어 주세요. 행사 이름은 사이트에서 글자로 올려요."),
 ("HV-03", "사진", "성과 소식 · 포스터형 배경",
  "새봄대학교 2026 교육 성과 / (성과 문구 미정: 수치는 정해지면 넣어요)",
  "성과·평가 소식을 알리는 포스터형 슬라이드의 배경. 위에서 내려다본 캠퍼스 전경 또는 하늘이 넓은 본관 컷. 가운데에 큰 숫자·제목이 올라갈 빈 공간이 넉넉해야 해요.",
  "넓은 하늘이나 단순한 면, 은은한 민트 빛, 고급스럽고 차분한 톤",
  "복잡한 배경, 사람 많은 장면, 글자",
  PRE + ", majestic wide shot of a modern university main hall under a vast clear sky with soft mint-tinted morning haze, large clean negative space in the center for a headline, calm premium mood",
  "연세대 3번(세계대학평가 순위 포스터)처럼 글자가 주인공인 슬라이드예요. 사진은 배경 역할이라 단순할수록 좋아요."),
 ("HV-04", "영상", "정기기부 캠페인 'SB 서포터즈'",
  "새봄대학교 정기기부 캠페인 / 작은 정기기부가 만드는 새봄의 큰 변화, SB 서포터즈가 되어 주세요!",
  "기부가 바꾸는 장면을 잇는 짧은 캠페인 영상. 장학 증서를 받는 학생의 손 → 새로 바뀐 실험실 → 새봄대학교병원 소아 병동 창가의 그림책 → 봄 잔디밭에서 웃는 학생들(멀리).",
  "손 클로즈업, 새것 느낌의 공간, 병원 창밖 민트 포인트, 따뜻한 빛",
  "돈·지폐·숫자, 우는 아이, 주사 바늘, 얼굴 정면",
  PRE + ", heartwarming campaign film: close-up of a student's hands receiving a scholarship certificate with illegible writing, a newly renovated bright laboratory, a picture book on a sunny window sill in a children's hospital ward with mint accents, students laughing on a spring lawn in the distance, gentle slow motion",
  "15~20초 무음 루프. 새봄대학교병원 사이트 톤(로빈 민트)과 이어지게."),
 ("HV-05", "사진", "학생 생활 · 함께 공부하는 학생들",
  "OUR VISION — PARTNERSHIP / 함께 배우고 함께 자라는 새봄",
  "도서관 앞 계단이나 라운지 바닥에 앉아 책을 함께 보는 학생 3명. 뒤쪽 벽은 새봄 컬러의 추상 그래픽 벽면(글자 없이). 연세대 5번 슬라이드처럼 학생이 주인공인 따뜻한 컷.",
  "학생 3명(옆모습·살짝 고개 숙인 각도), 책·태블릿, 민트 계열 벽 그래픽, 자연스러운 웃음",
  "카메라 정면 응시, 벽의 글자(연세대 벽처럼 단어가 가득한 벽은 글자가 깨지니 추상 무늬로), 교복",
  PRE + ", three university students sitting together on library steps reading a book and a tablet, seen in three-quarter profile with natural smiles, behind them a wall with an abstract mint and white geometric mural without letters, warm afternoon light, shallow depth of field",
  "가운데 위쪽에 영문 제목이 올라가요. 인물은 화면 아래쪽 2/3에 두세요."),
]

SIZES = {"PC": ("16:10", "2560×1600 (최소 1920×1200)"), "MO": ("9:16", "1080×1920")}

COMMON = f"""# 히어로 공통 설정

## 연세대 히어로에서 가져온 구조
- 화면을 **꽉 채우는** 슬라이드 5장: 영상 2 + 사진 3 (01 영상 → 02 사진 → 03 사진 → 04 영상 → 05 사진)
- 헤더(로고·메뉴)는 **투명하게 사진 위에 얹혀요** → 사진 맨 위 10%는 너무 밝거나 복잡하지 않게
- 맨 아래에 번호(01 / 05)·이전·정지·다음·소리 버튼 띠가 깔려요 → 아래 12%에 중요한 것을 두지 마세요
- 행사·성과 소식처럼 **'그 슬라이드가 무슨 소식인지'**가 사진만 봐도 보이게 해요
- 슬라이드 제목·설명 글자는 사진에 넣지 않고 사이트에서 올려요 (생성 이미지 속 글자는 깨지니까)

## 파일 규칙
| 항목 | PC | 모바일 |
|---|---|---|
| 파일 이름 | `HV-01_PC.mp4`, `HV-02_PC.png` … | `HV-01_MO.mp4`, `HV-02_MO.png` … |
| 비율 · 크기 | {SIZES['PC'][0]} · {SIZES['PC'][1]} | {SIZES['MO'][0]} · {SIZES['MO'][1]} |
| 영상 | mp4(H.264), 무음, 루프 | 같은 영상을 세로로 다시 잘라도 돼요 (주인공이 가운데) |

모바일은 PC 컷을 세로로 다시 만든 버전이에요. 같은 장면, 같은 사람, 같은 빛으로 맞춰 주세요.
안전 영역은 `0_가이드/안전영역_PC.png`, `안전영역_MO.png`를 봐 주세요.

## 톤
- 실사, 맑은 날 자연광. 캠퍼스 색(흰 돌·유리·우드·초록) 속에 **진한 민트 #2B7470 · 로빈 민트 #8FCFCB**가 소품·벽·화면에 살짝 보이게.
- 사람은 뒷모습·옆모습 위주. 실존 인물·실존 학교와 닮지 않게.

## 공통 프롬프트 접두어
```
{PRE}
```
## 공통 부정 프롬프트
```
{NEG}
```
"""

def item(c, kind, title, cap, scene, must, avoid, prompt, note):
    ext = "mp4" if kind == "영상" else "png"
    return f"""## {c} · {title}  ({kind})

| 항목 | 내용 |
|---|---|
| 파일 | `{c}_PC.{ext}` (16:10) · `{c}_MO.{ext}` (9:16) |
| 사이트에 올라갈 글자 (임시) | {cap} |

- **장면**: {scene}
- **꼭 넣을 것**: {must}
- **피할 것**: {avoid}
- **프롬프트 (PC, 영문)**:
```
{prompt}, wide 16:10 composition, subject in the middle third, calm top and bottom edges
```
- **프롬프트 (모바일, 영문)**:
```
{prompt}, vertical 9:16 composition, main subject centered in the middle, calm top and bottom areas
```
- **부정 프롬프트**: `{NEG}`
- **메모**: {note}

---

"""

def guide(w, h, tag):
    im = Image.new("RGB", (w, h), "#24524f"); d = ImageDraw.Draw(im)
    try: f = ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoSansCJK-Bold.ttc", max(18, w // 48))
    except Exception:
        try: f = ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc", max(18, w // 48))
        except Exception: f = ImageFont.load_default()
    top, bot = int(h * .10), int(h * (.88 if tag == "PC" else .86))
    d.rectangle([0, 0, w, top], fill="#173C3A"); d.rectangle([0, bot, w, h], fill="#173C3A")
    d.text((w * .03, top * .3), "투명 헤더 (로고 · 메뉴) — 단순하게", fill="#8FCFCB", font=f)
    d.text((w * .03, bot + (h - bot) * .3), "번호 01 / 05 · 이전 · 정지 · 다음 · 소리 — 중요한 것 두지 않기", fill="#8FCFCB", font=f)
    cy0, cy1 = (int(h * .55), int(h * .80)) if tag == "PC" else (int(h * .58), int(h * .82))
    d.rectangle([w * .04, cy0, w * (.62 if tag == "PC" else .96), cy1], outline="#ffffff", width=3)
    d.text((w * .06, cy0 + 12), "슬라이드 제목 · 설명 글자 자리 (사이트에서 올림)", fill="#ffffff", font=f)
    d.rectangle([w * .2, top + 20, w * .8, bot - 20], outline="#8FCFCB", width=2)
    d.text((w * .22, top + 34), "주인공(사람·건물)은 이 안에", fill="#8FCFCB", font=f)
    b = io.BytesIO(); im.save(b, "PNG"); return b.getvalue()

def csvt(rows):
    b = io.StringIO(); w = csv.writer(b); w.writerow(["코드", "종류", "제목", "PC 파일", "모바일 파일", "사이트 글자(임시)"]); w.writerows(rows); return "\ufeff" + b.getvalue()

readme = f"""# 새봄대학교 히어로 제작 요청 ({TODAY})

연세대학교 메인 비주얼 구조를 따라 **슬라이드 5장(영상 2편 + 사진 3장)**을 만들어요. 장마다 PC(16:10)와 모바일(9:16) 두 벌이라 **파일은 모두 10개**예요.

| 순서 | 코드 | 종류 | 내용 |
|---|---|---|---|
""" + "".join(f"| {i+1:02d} | {s[0]} | {s[1]} | {s[2]} |\n" for i, s in enumerate(S)) + """
## 들어 있는 것
- `공통설정.md` — 연세대 히어로 구조, 안전 영역, 파일 규칙, 톤, 접두어·부정 프롬프트
- `프롬프트.md` — 장별 장면 · 꼭 넣을 것 · 피할 것 · PC/모바일 영문 프롬프트
- `요청목록.csv` — 체크리스트
- `0_가이드/` — 안전 영역 그림 (PC · 모바일)

## 우선순위
1. `HV-01` 홍보영상 (첫 화면) 2. `HV-02` 행사 사진 3. `HV-05` 학생 사진 4. `HV-03` 포스터 배경 5. `HV-04` 기부 캠페인 영상

예전 요청 zip의 `UV-01~03`(히어로 영상 3편)은 이 요청으로 바뀌어요. 그건 만들지 않으셔도 돼요.
"""

os.makedirs("/home/claude/pack", exist_ok=True)
zp = f"/home/claude/pack/{NAME}.zip"
with zipfile.ZipFile(zp, "w", zipfile.ZIP_DEFLATED) as z:
    z.writestr(f"{NAME}/README.md", readme)
    z.writestr(f"{NAME}/공통설정.md", COMMON)
    z.writestr(f"{NAME}/프롬프트.md", "# 히어로 5장\n\n공통 설정은 `공통설정.md`를 먼저 봐 주세요.\n\n" + "".join(item(*s) for s in S))
    z.writestr(f"{NAME}/요청목록.csv", csvt([[s[0], s[1], s[2], f"{s[0]}_PC.{'mp4' if s[1]=='영상' else 'png'}", f"{s[0]}_MO.{'mp4' if s[1]=='영상' else 'png'}", s[3]] for s in S]))
    z.writestr(f"{NAME}/0_가이드/안전영역_PC.png", guide(1600, 1000, "PC"))
    z.writestr(f"{NAME}/0_가이드/안전영역_MO.png", guide(720, 1280, "MO"))
print(zp)
