# 새봄대학교 히어로 2~5번 짧은 영상 요청 zip. 실행: python3 tools/make_hero_video_req.py
# HV-01(홍보영상)은 완성. 나머지 슬라이드 4장(HV-02~05)을 같은 톤의 짧은 무음 루프 영상으로 만들기 위한 기획 묶음.
import os, io, csv, glob, zipfile, datetime, subprocess
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TODAY = datetime.date.today().strftime("%Y%m%d")
NAME = f"SAEBOM-UNIV_히어로영상요청_HV02-05_{TODAY}"
REF = "/home/claude/refs"

PRE = ("Photorealistic cinematic video, Korean university campus in spring, light-gray gothic stone main hall with a central square tower, "
       "fresh green trees and pale cherry blossoms, soft natural light, students in dark-green and cream varsity jackets with a sprout badge, "
       "subtle dark-mint (#2B7470) and robin-mint (#8FCFCB) accents in props only, smooth slow gimbal or drone motion, 24fps, no readable text, no logos")
NEG = ("readable text, letters, subtitles, garbled signage, logo, watermark, real university names, Yonsei, celebrity likeness, "
       "faces in sharp close-up looking at camera, distorted hands, extra fingers, cartoon, 3d render, fast cuts, shaky camera, flicker, oversaturated")

# 코드, 순서, 제목, 사이트 글자(제목 / 설명), 길이, 컷 구성, 꼭 넣을 것, 피할 것, 영문 프롬프트, 메모
S = [
 ("HV-02", "02", "온마루 학교법인 출범",
  "온마루 학교법인 출범 / 새봄대학교가 온마루 그룹과 함께 새 학교법인 체제로 새롭게 출발합니다.",
  "10~12초",
  "① 이른 아침 본관 정문 앞, 새 깃발(무늬만, 글자 없이)이 바람에 천천히 흔들리는 컷 → ② 대강당 무대 위 큰 화면에 민트 새싹 그래픽이 퍼지는 컷, 객석 뒷모습 → ③ 다시 본관 전경으로 천천히 뒤로 빠지며 끝.",
  "본관(HV-01과 같은 돌 건물·가운데 탑), 무늬만 있는 민트 깃발, 강당 무대 조명, 객석 뒷모습",
  "깃발·현수막·화면 속 글자, 연설하는 사람 얼굴 클로즈업, 실존 그룹 로고",
  "slow push-in on the university main hall entrance at sunrise, plain dark-mint banners with an abstract sprout pattern gently waving in the breeze, then a wide shot inside an auditorium where a large stage screen blooms with an abstract mint sprout graphic while the audience is seen from behind, ending with a slow pull-back wide shot of the main hall",
  "행사 '기록'보다 새 출발의 분위기가 보이면 돼요. 마지막 프레임이 첫 프레임과 비슷하면 반복될 때 자연스러워요."),
 ("HV-03", "03", "돌봄·교육·의료를 잇는 대학",
  "돌봄·교육·의료를 잇는 대학 / 7개 단과대학 30개 학과가 사람을 돌보고 가르치는 일을 함께 배웁니다.",
  "12~15초",
  "세 장면을 부드럽게 잇는 몽타주. ① 교육: 유아교육 실습실에서 대학생이 블록 놀이를 준비하는 손 → ② 돌봄: 아동가족 상담실의 따뜻한 창가, 그림책과 장난감 → ③ 의료: 간호 시뮬레이션실에서 실습 인형 옆 학생들의 뒷모습 → 끝에 잔디광장을 걷는 학생들(멀리).",
  "세 분야가 한눈에 보이는 컷, 손·뒷모습 위주, 밝은 실습실, 민트 소품",
  "실제 아이 얼굴, 주사 바늘·피, 수술 장면(HV-01과 겹쳐요), 글자",
  "gentle montage: hands of a university student arranging wooden blocks in a bright early-childhood education practice room, a warm counseling room window with picture books and soft toys, nursing students seen from behind beside a simulation mannequin in a clean training lab, ending with students walking across a green campus lawn in the distance",
  "HV-01에 수술실 컷이 있으니 여기서는 실습·교육 쪽으로 가요. 이 슬라이드는 '숫자(7개 단과대학 30개 학과)'가 글자로 올라가요."),
 ("HV-04", "04", "새봄대학교 정기기부 캠페인",
  "새봄대학교 정기기부 캠페인 / 작은 정기기부가 만드는 새봄의 큰 변화, 새봄 메이커가 되어 주세요!",
  "10~12초",
  "① 장학 증서(글자 흐리게)를 두 손으로 받는 학생의 손 → ② 새로 꾸민 밝은 실험실에 들어서는 학생들 뒷모습 → ③ 새봄대학교병원 소아 병동 창가에 놓인 그림책과 민트 색연필 → ④ 봄 잔디밭에서 웃으며 걷는 학생들(멀리).",
  "손 클로즈업, 새것 느낌의 공간, 병원 창가의 민트 포인트, 따뜻한 오후 빛",
  "돈·지폐·숫자, 우는 아이, 주사 바늘, 얼굴 정면",
  "heartwarming campaign film: close-up of a student's hands receiving a scholarship certificate with illegible blurred writing, students seen from behind stepping into a newly renovated bright laboratory, a picture book and mint colored pencils on a sunny window sill in a children's hospital ward, students laughing as they walk across a spring lawn in the distance, gentle slow motion",
  "새봄대학교병원 사이트의 로빈 민트 톤과 이어지게 해 주세요."),
 ("HV-05", "05", "함께 배우고 함께 자라는 새봄",
  "함께 배우고 함께 자라는 새봄 / 세종에서 지역과 함께 자라는 대학, 새봄대학교의 비전을 소개합니다.",
  "10~12초",
  "① 도서관 앞 계단에 앉아 책과 태블릿을 함께 보는 학생 3명(옆모습) → ② 지역 아이들과 대학생이 캠퍼스 잔디에서 화분에 새싹을 심는 손 → ③ 해 질 녘 불이 켜진 본관을 멀리서 비추며 끝(HV-01 마지막 컷과 같은 건물).",
  "HV-01과 같은 바시티 재킷 학생들, 새싹·화분, 노을 본관",
  "카메라 정면 응시, 벽의 글자, 교복",
  "three university students in dark-green and cream varsity jackets sitting together on library steps sharing a book and a tablet, seen in three-quarter profile with natural smiles, then close-up of university students and local children planting sprouts in small pots on a campus lawn, ending with a slow wide shot of the gothic main hall glowing with warm lights at dusk",
  "비전 슬라이드라 따뜻하고 차분하게 끝나면 좋아요."),
]

COMMON = f"""# 히어로 영상 공통 설정 (HV-02 ~ HV-05)

## 왜 4편인가요
메인 히어로 슬라이드는 모두 **5장**이에요. 1번 `HV-01` 홍보영상은 완성됐고, 남은 슬라이드는 **2~5번, 4장**이라 이 묶음에는 4편이 들어 있어요.

## 파일 규칙
| 항목 | 내용 |
|---|---|
| 파일 이름 | `HV-02.mp4`, `HV-03.mp4`, `HV-04.mp4`, `HV-05.mp4` |
| 비율 · 크기 | **16:9**, 1920×1080 권장 (최소 1280×720, HV-01과 같은 크기) |
| 길이 | 10~15초. 짧게, 무음, 첫·마지막 프레임이 비슷한 루프 |
| 형식 | mp4(H.264). 용량은 상관없어요, 사이트에 올릴 때 제가 줄여요 |
| 모바일 | 따로 안 만들어도 돼요. 모바일은 같은 영상의 **가운데**를 세로로 잘라서 보여 줘요 |

## 글자가 올라가는 자리 (지금 사이트 배치, 연세대 메인과 같은 구조)
`0_가이드/안전영역_PC.png`를 같이 봐 주세요.
- **맨 위 10%**: 투명 헤더(로고·메뉴). 너무 밝거나 복잡하지 않게.
- **오른쪽 아래(가로 오른쪽 55%, 세로 65~84%)**: 굵은 제목 1줄 + 설명 1줄이 **오른쪽 정렬**로 올라가요. 여기에 얼굴이나 중요한 물건을 두지 마세요.
- **오른쪽 맨 아래(세로 86~94%)**: 01 / 05 · 이전 · 정지 · 다음 버튼.
- **주인공은 가운데 세로 띠(가로 34~66%)에.** 모바일에서는 이 띠만 보여요.
- 슬라이드 글자는 영상에 넣지 않아요. 사이트에서 올려요.

## HV-01과 맞출 것 (`1_참고_HV-01/` 장면들)
- 같은 **본관**: 밝은 회색 돌, 가운데 네모난 탑, 아치 정문
- 같은 **학생 옷**: 짙은 초록·크림 바시티 재킷, 새싹 배지
- 같은 **계절·빛**: 봄, 연둣빛 나무와 연한 벚꽃, 부드러운 자연광
- 같은 **움직임**: 느린 드론·짐벌, 부드러운 장면 전환
- 소품에만 진한 민트 #2B7470 · 로빈 민트 #8FCFCB

## 공통 프롬프트 접두어
```
{PRE}
```
## 공통 부정 프롬프트
```
{NEG}
```
"""

def item(c, no, title, cap, dur, shots, must, avoid, prompt, note):
    return f"""## {c} · 슬라이드 {no} · {title}

| 항목 | 내용 |
|---|---|
| 파일 | `{c}.mp4` · 16:9 · {dur} · 무음 루프 |
| 사이트에 올라갈 글자 | {cap} |

- **컷 구성**: {shots}
- **꼭 넣을 것**: {must}
- **피할 것**: {avoid}
- **프롬프트 (영문)**:
```
{PRE}, {prompt}, wide 16:9 composition, main subject in the center vertical third, keep the lower right area calm and uncluttered for text overlay
```
- **부정 프롬프트**: `{NEG}`
- **메모**: {note}

---

"""

def font(sz):
    for p in ["/usr/share/fonts/truetype/freefont/FreeSansBold.ttf"]:
        if os.path.exists(p): return ImageFont.truetype(p, sz)
    return ImageFont.load_default()

def guide(base=None):
    w, h = 1920, 1080
    im = Image.open(base).convert("RGB").resize((w, h)) if base else Image.new("RGB", (w, h), "#24524f")
    ov = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(ov); f = font(30); fs = font(24)
    d.rectangle([0, 0, w, int(h * .10)], fill=(23, 60, 58, 170))
    d.text((40, 30), "HEADER (logo / menu) - keep simple", fill="#8FCFCB", font=f)
    x0, x1 = int(w * .34), int(w * .66)
    d.rectangle([x0, int(h * .10), x1, h], outline="#8FCFCB", width=5)
    d.text((x0 + 16, int(h * .12)), "MAIN SUBJECT here", fill="#8FCFCB", font=f)
    d.text((x0 + 16, int(h * .12) + 40), "(mobile shows only this band)", fill="#8FCFCB", font=fs)
    tx0, ty0, ty1 = int(w * .45), int(h * .65), int(h * .84)
    d.rectangle([tx0, ty0, w - 40, ty1], fill=(0, 0, 0, 90), outline="#ffffff", width=4)
    d.text((tx0 + 20, ty0 + 20), "TITLE + 1 LINE TEXT (right aligned)", fill="#ffffff", font=f)
    d.text((tx0 + 20, ty0 + 64), "no faces or key objects here", fill="#ffffff", font=fs)
    d.rectangle([int(w * .62), int(h * .86), w - 40, int(h * .94)], fill=(0, 0, 0, 90), outline="#ffffff", width=3)
    d.text((int(w * .62) + 20, int(h * .875)), "01 / 05   <   ||   >", fill="#ffffff", font=f)
    im = Image.alpha_composite(im.convert("RGBA"), ov).convert("RGB")
    b = io.BytesIO(); im.save(b, "PNG"); return b.getvalue()

readme = f"""# 새봄대학교 히어로 영상 요청 · HV-02 ~ HV-05 ({TODAY})

메인 히어로 슬라이드 5장 중 1번 홍보영상(`HV-01`)은 완성됐어요. **남은 2~5번 4장을 짧은 영상으로** 만들기 위한 기획 묶음이에요.

| 슬라이드 | 코드 | 길이 | 내용 |
|---|---|---|---|
| 01 | HV-01 | 40초 | 새봄대학교 홍보영상 (완성) |
""" + "".join(f"| {s[1]} | {s[0]} | {s[4]} | {s[2]} |\n" for s in S) + """
## 들어 있는 것
- `공통설정.md`: 크기·길이, 글자 자리(안전 영역), HV-01과 맞출 것, 공통 프롬프트
- `프롬프트.md`: 장별 컷 구성 · 꼭 넣을 것 · 피할 것 · 영문 프롬프트
- `요청목록.csv`: 체크리스트
- `0_가이드/`: 안전 영역 그림 (빈 배경판 · HV-01 장면 위에 올린 판)
- `1_참고_HV-01/`: HV-01에서 뽑은 장면 6장과 모아 보기 (본관·학생 옷·빛을 맞추는 참고용)

## 만들고 나면
`HV-02.mp4`처럼 이름만 맞춰 보내 주세요. 용량을 줄이고 첫 장면을 포스터로 뽑아서 해당 슬라이드에 바로 넣을게요.

## 우선순위
1. `HV-02` 온마루 학교법인 출범 2. `HV-05` 비전 3. `HV-03` 돌봄·교육·의료 4. `HV-04` 정기기부
"""

def csvt():
    b = io.StringIO(); w = csv.writer(b)
    w.writerow(["슬라이드", "코드", "제목", "파일", "길이", "사이트 글자"])
    for s in S: w.writerow([s[1], s[0], s[2], f"{s[0]}.mp4", s[4], s[3]])
    return "\ufeff" + b.getvalue()

refs = sorted(glob.glob(os.path.join(REF, "hv01_*.jpg")))
os.makedirs("/home/claude/pack", exist_ok=True)
zp = f"/home/claude/pack/{NAME}.zip"
with zipfile.ZipFile(zp, "w", zipfile.ZIP_DEFLATED) as z:
    z.writestr(f"{NAME}/README.md", readme)
    z.writestr(f"{NAME}/공통설정.md", COMMON)
    z.writestr(f"{NAME}/프롬프트.md", "# 히어로 영상 4편 (HV-02 ~ HV-05)\n\n공통 설정은 `공통설정.md`를 먼저 봐 주세요.\n\n" + "".join(item(*s) for s in S))
    z.writestr(f"{NAME}/요청목록.csv", csvt())
    z.writestr(f"{NAME}/0_가이드/안전영역_PC_빈판.png", guide())
    if refs: z.writestr(f"{NAME}/0_가이드/안전영역_PC_HV-01위에.png", guide(refs[0]))
    for r in refs: z.write(r, f"{NAME}/1_참고_HV-01/{os.path.basename(r).replace('hv01_', 'HV-01_')}")
    if os.path.exists(os.path.join(REF, "sheet.jpg")): z.write(os.path.join(REF, "sheet.jpg"), f"{NAME}/1_참고_HV-01/HV-01_모아보기.jpg")
print(zp)
