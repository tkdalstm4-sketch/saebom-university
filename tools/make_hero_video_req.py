# 새봄대학교 히어로 영상 요청 zip (v2, 연세대 메인 히어로를 다시 분석해 만든 판). 실행: python3 tools/make_hero_video_req.py
# 슬라이드마다: 사이트에 얹을 글자, 컷 표(초), 카메라, 피사체, 장소, 빛·색, 글자 안전 영역, 컷별 기준이미지 프롬프트, 그 이미지로 만드는 영상 프롬프트
import os, io, csv, glob, zipfile, datetime
from PIL import Image, ImageDraw, ImageFont
TODAY = datetime.date.today().strftime("%Y%m%d")
NAME = f"SAEBOM-UNIV_히어로영상요청_v2_{TODAY}"
YS = "/home/claude/ys"           # 연세대 캡처 (참고용)
HV1 = "/home/claude/refs"        # HV-01 장면

LOOK = ("photorealistic cinematic still, shot on a full-frame cinema camera, 35mm lens, f/2.8, natural soft light, "
        "gentle film-like contrast, slightly muted colors with cool neutral shadows and warm skin tones, fine grain, "
        "Korean university campus in Sejong City, spring, 16:9")
BIBLE = ("campus: light-gray gothic stone main hall with a square central tower and an arched entrance, ivy on the walls, "
         "a straight stone path across a wide green lawn, young zelkova trees and pale cherry blossoms; "
         "students wear dark-green and cream varsity jackets with a small round sprout badge on the chest (no letters); "
         "dark-mint #2B7470 and robin-mint #8FCFCB appear only in props, scrubs, banners and screens")
NEG = ("text, letters, captions, subtitles, signage with readable words, logos, watermarks, Yonsei, real university names, "
       "celebrity likeness, deformed hands, extra fingers, warped faces, plastic skin, oversaturated, HDR look, cartoon, 3d render, "
       "fast camera shake, motion blur smear, flicker, morphing")

# 컷: (번호, 시작, 끝, 사이트 글자(그 시간에 보이는 것), 샷 크기·앵글, 카메라 움직임, 피사체, 장소, 빛·색, 안전 영역 메모, 기준이미지 프롬프트, 영상 프롬프트)
V = []

V.append(dict(code="HV-02", slide="02", name="OUR VISION 비전 영상", layout="VISION", total=46,
  site_text="가운데 한 줄: OUR VISION —— CARE / EDUCATION / HEALTH / COMMUNITY (10초마다 바뀜), 40~46초: 가운데 로고 '새봄대학교 / SAEBOM UNIVERSITY'. 오른쪽 아래 제목·설명은 없어요.",
  why="연세대 메인 2번 슬라이드(OUR VISION —— EDUCATION·RESEARCH·GLOBAL·GOVERNANCE, 끝에 교명 로고)와 같은 구조예요. 새봄 키워드는 설정(돌봄·교육·의료 중심, 지역과 함께)에서 가져왔어요.",
  shots=[
   ("S01", 0, 5, "CARE", "미디엄 · 눈높이", "아주 느린 푸시인(5초에 5%)",
    "아동가족학과 학생 A(여)가 바닥에 앉아 4~5살 아이와 그림책을 함께 봄. 아이는 뒷모습·옆모습만",
    "아동가족 실습실, 낮은 원목 책장, 민트색 쿠션", "창가 자연광, 따뜻한 오후, 살짝 어두운 노출",
    "두 사람은 화면 왼쪽 1/3에. 가운데 띠는 흐린 벽과 창",
    "female Korean university student in her early 20s with shoulder-length black hair, cream knit sweater and dark-green varsity jacket, sitting on a light wooden floor and reading a picture book with a 5-year-old child seen from behind, in a bright child-family studies practice room with low oak bookshelves and robin-mint cushions, both figures in the left third of the frame, soft blurred window wall across the center, warm afternoon window light, slightly underexposed",
    "very slow push-in toward the student and child, the student turns a page and smiles, the child points at the book, curtains move slightly, no cuts, 5 seconds"),
   ("S02", 5, 10, "CARE", "미디엄 와이드 · 살짝 낮게", "느린 옆 이동(왼→오)",
    "학생 B(남)가 지역 돌봄센터에서 어르신 두 분과 차를 마시며 이야기",
    "밝은 지역 돌봄센터 거실, 둥근 탁자, 화분", "부드러운 낮 조명, 따뜻한 톤",
    "인물은 오른쪽 1/3, 가운데 띠는 흐린 배경",
    "male Korean university student in his early 20s with short black hair, white shirt under a dark-green varsity jacket, sitting at a round table and talking warmly with two elderly Korean women over cups of tea, in a bright community care center living room with potted plants, figures placed in the right third of the frame, softly blurred room in the center, gentle daylight, warm tones",
    "slow lateral dolly from left to right, the elderly woman laughs and the student pours tea, steam rises from the cups, no cuts, 5 seconds"),
   ("S03", 10, 15, "EDUCATION", "와이드 · 발표자 뒤에서", "느린 푸시인",
    "유아교육과 학생 C가 계단식 강의실에서 동료들 앞에서 모의수업 시연(뒷모습). 객석 학생 15명 정도",
    "나무 계단식 세미나실, 천장 줄조명", "밝고 깨끗한 실내광, 중간 노출",
    "발표자 뒷모습이 가운데 아래쪽(가운데 글자 줄보다 아래), 객석은 양옆",
    "wide shot from behind a female education student standing at the front of a tiered wooden seminar room, presenting a mock kindergarten lesson with colorful wooden blocks on a low table, about fifteen classmates in dark-green varsity jackets sitting on the wooden tiers and watching, linear ceiling lights, the presenter's back in the lower center of the frame below the middle band, clean bright interior light",
    "slow push-in from behind the presenter, classmates raise their hands and nod, no cuts, 5 seconds"),
   ("S04", 15, 20, "EDUCATION", "미디엄 · 어깨 너머", "느린 왼쪽 호(arc)",
    "도서관 긴 책상에서 학생 4명이 노트북·책을 펼치고 토론",
    "중앙도서관 열람실, 큰 창 너머 초록 나무", "창 역광, 살짝 어두운 실내",
    "얼굴은 왼쪽·오른쪽 끝, 가운데는 창 역광",
    "over-the-shoulder medium shot of four Korean university students discussing around a long library table with open laptops, books and a robin-mint pencil case, large windows behind them showing green trees, backlit by the windows with a slightly darker interior, faces at the left and right edges, soft bright window glow across the center",
    "slow arc to the left around the table, a student points at a laptop screen and others lean in, no cuts, 5 seconds"),
   ("S05", 20, 25, "HEALTH", "와이드 · 눈높이", "느린 푸시인",
    "간호대학 시뮬레이션실: 민트 스크럽 학생 5명이 실습 환자 인형을 둘러싸고, 교수(50대)가 청진기 시연",
    "간호 시뮬레이션센터, 모니터 2대(그래프만), 무영등", "차갑고 깨끗한 실내광, 살짝 청록",
    "모니터·무영등은 위쪽, 가운데 띠는 교수 어깨·배경",
    "wide eye-level shot inside a nursing simulation center, five Korean nursing students in robin-mint scrubs and white coats standing around a patient simulation mannequin on a hospital bed, a Korean professor in his 50s demonstrating a stethoscope, two wall monitors showing only abstract vital-sign graphs, a surgical light at the top, cool clean light with a slight teal tint",
    "slow push-in, students take notes on clipboards, the professor moves the stethoscope, monitor lines move, no cuts, 5 seconds"),
   ("S06", 25, 30, "HEALTH", "미디엄 · 뒤에서", "아주 느린 초점 이동(앞 유리병→연구자)",
    "의과대학 연구실, 흰 가운 연구자가 클린벤치 앞에서 피펫 작업(뒷모습)",
    "어두운 실험실, 클린벤치만 밝게 빛남", "어두운 실내 + 벤치의 차가운 흰빛",
    "연구자는 가운데보다 왼쪽, 가운데 띠는 클린벤치 빛",
    "medium shot from behind a researcher in a white lab coat working at a glowing biosafety cabinet with a pipette, in a dark medical research laboratory, glass flasks in soft focus in the foreground on the left, the cabinet's cool white light filling the center, the researcher slightly left of center, low-key lighting",
    "very slow rack focus from the glass flasks in the foreground to the researcher, the researcher moves the pipette carefully, no cuts, 5 seconds"),
   ("S07", 30, 35, "COMMUNITY", "로우앵글 · 미디엄", "느린 크레인 업",
    "세종 지역 아이들 3명과 학생 2명이 캠퍼스 잔디에서 작은 화분에 새싹을 심는 손",
    "본관 앞 잔디, 멀리 본관 탑이 흐리게", "맑은 봄 낮, 부드러운 역광",
    "손과 화분은 아래 1/3, 가운데 띠는 흐린 잔디·하늘",
    "low-angle medium shot of three young children and two Korean university students in dark-green varsity jackets kneeling on a spring campus lawn and planting sprouts in small terracotta pots, hands and pots in the lower third, the blurred gothic stone main hall tower far in the background, clear spring daylight with gentle backlight",
    "slow crane up from the hands to reveal the group and the distant main hall, a child pats the soil, petals drift in the air, no cuts, 5 seconds"),
   ("S08", 35, 40, "COMMUNITY", "미디엄 와이드", "느린 오른쪽 호",
    "국제학생 포함 학생 4명이 학생회관 라운지 소파에서 태블릿을 보며 이야기",
    "밝은 학생 라운지, 유리벽, 민트 소파 쿠션", "부드러운 확산광",
    "얼굴은 양옆, 가운데는 탁자·태블릿",
    "medium wide shot of four university students of different backgrounds, including Korean and international students, sitting on a lounge sofa and talking over a tablet and notebooks, in a bright student union lounge with glass walls and robin-mint cushions, faces toward the left and right, a low table with tablets in the center, soft diffused light",
    "slow arc to the right, one student laughs and another gestures while explaining, no cuts, 5 seconds"),
   ("S09", 40, 46, "로고: 새봄대학교 / SAEBOM UNIVERSITY", "와이드 · 측면", "따라가는 트래킹(오른쪽으로)",
    "졸업 가운(짙은 초록, 민트 후드) 학생 3명이 꽃다발을 들고 본관 앞 잔디를 웃으며 달림",
    "본관 앞 잔디밭과 돌길", "맑은 봄 오후, 밝지만 살짝 흐린 하늘",
    "가운데 로고 자리(가로 35~65%, 세로 40~60%)는 하늘·건물 벽처럼 단순하게",
    "wide side shot of three Korean graduates in dark-green graduation gowns with robin-mint hoods running and laughing across the campus lawn with bouquets of flowers, the gothic stone main hall behind them, the center of the frame behind them is a simple building wall and soft sky, clear spring afternoon",
    "tracking shot moving right alongside the running graduates, gowns flutter, flowers bounce, no cuts, 6 seconds"),
  ]))

V.append(dict(code="HV-03", slide="03", name="온마루 학교법인 출범", layout="BR", total=10,
  site_text="오른쪽 아래: 온마루 학교법인 출범 / 새봄대학교가 온마루 그룹과 함께 새 학교법인 체제로 새롭게 출발합니다.",
  why="연세대 메인 1번 슬라이드(비전 선포식 행사 사진, 오른쪽 아래 제목·설명)와 같은 구조예요. 연세대는 사진이지만 새봄은 짧은 영상으로 만들어요.",
  shots=[
   ("S01", 0, 5, "(오른쪽 아래 제목·설명)", "와이드 · 객석 뒤 높게", "아주 느린 푸시인",
    "대강당 무대 위 연사(작게)와 원탁에 앉은 청중 뒷모습",
    "호텔식 대강당, 가운데 대형 LED(민트 새싹 그래픽, 글자 없음), 양옆 화면", "무대 조명 + 객석 어두움",
    "오른쪽 아래(가로 55~100%, 세로 62~88%)는 어두운 객석 뒷모습만",
    "wide high-angle shot from the back of a large auditorium during a university foundation ceremony, a small speaker on a stage in front of a huge LED wall showing an abstract dark-mint and robin-mint sprout graphic with no text, two side screens with the same graphic, an audience seated at round tables seen from behind, stage spotlights and a darker audience area, the lower-right of the frame is calm dark audience",
    "very slow push-in toward the stage, the speaker gestures, a few audience members take photos with phones, the LED graphic slowly blooms, no cuts, 5 seconds"),
   ("S02", 5, 10, "(오른쪽 아래 제목·설명)", "미디엄 · 측면", "느린 옆 이동",
    "무대 위에서 두 사람(양복, 얼굴은 화면 밖이거나 옆모습)이 상징 새싹 화분에 함께 물을 줌. 뒤에서 박수",
    "무대 위 작은 원목 받침대, 민트 리본", "따뜻한 스포트라이트",
    "화분은 가운데 왼쪽, 오른쪽 아래는 어두운 무대 바닥",
    "medium side shot on a stage, two people in dark suits seen in profile pouring water together from a silver watering can onto a symbolic young sapling in a wooden planter tied with a robin-mint ribbon, applauding audience blurred in the background, warm spotlight on the planter left of center, the lower-right is dark stage floor",
    "slow lateral dolly, water pours gently, the sapling leaves tremble, confetti drifts down softly, no cuts, 5 seconds"),
  ]))

V.append(dict(code="HV-04", slide="04", name="돌봄·교육·의료를 잇는 7개 단과대학", layout="BR", total=10,
  site_text="오른쪽 아래: 돌봄·교육·의료를 잇는 7개 단과대학 / 30개 학과가 사람을 돌보고 가르치는 일을 함께 배웁니다.",
  why="연세대 메인 3번 슬라이드(해 질 녘 본관과 동상, 바닥에 빛나는 세계 지도 연결선 + 대학평가 순위 글자)와 같은 '포스터형' 구조예요. 새봄은 순위 대신 7개 단과대학을 잇는 빛의 길로 보여 줘요.",
  shots=[
   ("S01", 0, 5, "(오른쪽 아래 제목·설명)", "로우앵글 와이드 · 광장 바닥 가까이", "느린 푸시인",
    "해 질 녘 본관 앞 돌 광장 바닥에서 민트 빛줄기 7개가 가운데에서 퍼져 나감",
    "본관 정면, 젖은 듯 반짝이는 돌 광장", "블루아워, 창문마다 따뜻한 불빛, 하늘 짙은 파랑→분홍",
    "오른쪽 아래는 반짝이는 바닥만, 본관은 가운데 위",
    "low-angle wide shot at blue hour of the gothic stone main hall with a central tower and warm glowing windows, a polished wet-looking stone plaza in the foreground where seven thin glowing robin-mint light lines spread from a central point toward the buildings, deep blue to soft pink sky, the lower-right is calm reflective plaza",
    "slow push-in across the plaza, the light lines pulse and travel outward toward the buildings, lamps flicker on, no cuts, 5 seconds"),
   ("S02", 5, 10, "(오른쪽 아래 제목·설명)", "드론 · 높이 올라가며", "느린 상승 + 뒤로 빠짐",
    "캠퍼스 전체가 보이며 7개 건물(단과대학)이 빛의 길로 이어짐, 멀리 새봄대학교병원 불빛",
    "캠퍼스 전경, 세종의 낮은 산", "블루아워",
    "빛의 길이 모이는 가운데는 화면 가운데, 오른쪽 아래는 어두운 숲",
    "aerial drone shot at blue hour rising and pulling back over a Korean university campus, seven buildings connected by glowing robin-mint paths that meet at the gothic stone main hall in the center, a modern hospital building with warm lights in the distance, low mountains of Sejong City on the horizon, the lower-right is dark trees",
    "slow drone rise and pull-back revealing the whole campus, the glowing paths light up one by one, no cuts, 5 seconds"),
  ]))

V.append(dict(code="HV-05", slide="05", name="정기기부 캠페인 'SB 서포터즈'", layout="BIG", total=15,
  site_text="큰 타이포 1(1~6.5초, 왼쪽 아래 두 줄): '새봄을 향한 / 마음을 가진' (새봄만 민트). 큰 타이포 2(7~13초, 가운데): '기부자의 이름' + 아주 크게 'SB 서포터즈'(민트). 내내 오른쪽 아래: 새봄대학교 정기기부 캠페인 / 작은 정기기부가 만드는 새봄의 큰 변화, SB 서포터즈가 되어 주세요!",
  why="연세대 메인 4번 슬라이드(응원석 영상 위에 '연세를 향한 마음을 가진' → '기부자의 이름 Y-MAKER'가 화면을 채우는 큰 글자로 바뀜, 오른쪽 아래 제목·설명도 함께)와 같은 구조예요. 연세대는 글자를 영상에 구웠지만 새봄은 사이트 글자로 얹어요.",
  shots=[
   ("S01", 0, 7, "큰 타이포 1: 새봄을 향한 / 마음을 가진", "와이드 · 관중석 앞에서", "느린 옆 이동 + 살짝 손떨림 느낌",
    "봄 축제 응원석: 초록 응원복 학생 수십 명이 손을 흔들며 응원, 민트 무늬 현수막(글자 없음)",
    "야외 경기장 관중석", "맑은 낮, 밝고 생기 있는 톤",
    "왼쪽 아래 45%는 글자가 덮어요. 그곳은 관중석이 흐려도 괜찮지만 밝은 하늘은 피하세요",
    "wide shot of a packed outdoor stadium stand during a spring university festival, dozens of Korean students in dark-green and cream cheering jerseys and varsity jackets waving and cheering, long fabric banners with only an abstract robin-mint pattern and no letters, bright clear daylight, lively but natural colors, no sky in the lower-left area",
    "slow lateral move with a subtle handheld feel, students jump and wave, banners ripple, no cuts, 7 seconds"),
   ("S02", 7, 15, "큰 타이포 2: 기부자의 이름 / SB 서포터즈", "로우앵글 미디엄", "아주 느린 푸시인",
    "난간에 기댄 학생 4명이 하늘을 올려다보며 크게 웃음, 한 명은 민트 종이부채",
    "관중석 앞 흰 난간, 뒤로 맑은 하늘과 현수막", "밝은 낮, 역광 살짝",
    "가운데 큰 글자(세로 35~70%)가 얼굴을 가리지 않게 얼굴은 위쪽 1/3에",
    "low-angle medium shot of four Korean university students in cheering jerseys leaning on a white railing in a stadium stand and laughing while looking up at the sky, one holding a robin-mint paper fan, clear blue sky and a soft banner behind them, faces in the upper third of the frame, bright daylight with slight backlight",
    "very slow push-in, the students laugh and wave the fan, hair moves in the wind, no cuts, 8 seconds"),
  ]))

SAFE = {
 "BR": "오른쪽 아래(가로 55~100%, 세로 62~88%)에 제목·설명과 01/05 버튼이 올라가요. 그 자리는 어둡고 단순하게, 얼굴·중요한 물건은 두지 마세요.",
 "VISION": "가운데 띠(가로 25~75%, 세로 40~60%)에 'OUR VISION —— 키워드'가 올라가요. 그 띠에는 얼굴을 두지 말고, 흐린 배경이나 중간 밝기 면으로 두세요. 인물은 왼쪽·오른쪽 1/3 또는 띠 아래로.",
 "BIG": "왼쪽 아래 45%(1번 큰 글자)와 가운데(세로 35~70%, 2번 큰 글자)를 글자가 덮어요. 오른쪽 아래 제목·설명도 내내 있어요. 얼굴은 위쪽 1/3에.",
}

def font(sz):
    p = "/usr/share/fonts/truetype/freefont/FreeSansBold.ttf"
    return ImageFont.truetype(p, sz) if os.path.exists(p) else ImageFont.load_default()

def guide(kind, base=None):
    w, h = 1920, 1080
    im = Image.open(base).convert("RGB").resize((w, h)) if base and os.path.exists(base) else Image.new("RGB", (w, h), "#24524f")
    ov = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(ov); f = font(30); fs = font(22)
    d.rectangle([0, 0, w, 96], fill=(23, 60, 58, 150)); d.text((30, 30), "HEADER (logo / menu)", fill="#8FCFCB", font=f)
    mx0, mx1 = (w - 600) // 2, (w + 600) // 2
    d.rectangle([mx0, 96, mx1, h], outline="#8FCFCB", width=4); d.text((mx0 + 12, 110), "MOBILE shows only this band", fill="#8FCFCB", font=fs)
    d.rectangle([int(w*.62), int(h*.86), w-90, int(h*.93)], outline="#ffffff", width=3); d.text((int(w*.62)+14, int(h*.87)), "01 / 05   <  ||  >", fill="#fff", font=fs)
    if kind == "BR":
        d.rectangle([int(w*.55), int(h*.62), w-90, int(h*.84)], fill=(0,0,0,110), outline="#fff", width=4)
        d.text((int(w*.57), int(h*.65)), "TITLE + 1 LINE (right aligned) - keep calm/dark", fill="#fff", font=f)
    if kind == "VISION":
        d.rectangle([int(w*.25), int(h*.40), int(w*.75), int(h*.60)], fill=(0,0,0,110), outline="#fff", width=4)
        d.text((int(w*.28), int(h*.47)), "OUR VISION  ———  KEYWORD   (no faces here)", fill="#fff", font=f)
    if kind == "BIG":
        d.rectangle([0, int(h*.50), int(w*.48), int(h*.92)], fill=(0,0,0,90), outline="#fff", width=4)
        d.text((30, int(h*.53)), "BIG TYPE 1 (sec 1-6.5)", fill="#fff", font=f)
        d.rectangle([int(w*.08), int(h*.35), int(w*.92), int(h*.70)], outline="#8FCFCB", width=4)
        d.text((int(w*.10), int(h*.37)), "BIG TYPE 2 (sec 7-13) - faces above this box", fill="#8FCFCB", font=f)
        d.rectangle([int(w*.55), int(h*.66), w-90, int(h*.84)], outline="#fff", width=3)
        d.text((int(w*.57), int(h*.68)), "TITLE + 1 LINE", fill="#fff", font=fs)
    im = Image.alpha_composite(im.convert("RGBA"), ov).convert("RGB")
    b = io.BytesIO(); im.save(b, "PNG"); return b.getvalue()

def video_md(v):
    o = [f"# {v['code']} · 슬라이드 {v['slide']} · {v['name']}\n",
         f"- **화면 구조**: {v['layout']} ({ {'BR':'오른쪽 아래 제목·설명','VISION':'가운데 영문 키워드 한 줄','BIG':'큰 한글 타이포 + 오른쪽 아래 제목·설명'}[v['layout']] })",
         f"- **총 길이**: {v['total']}초 · 16:9 · 1920×1080 · 24fps · 무음 · 첫 장면과 끝 장면이 이어져도 어색하지 않게",
         f"- **사이트가 얹는 글자**: {v['site_text']}",
         f"- **연세대에서 가져온 것**: {v['why']}",
         f"- **글자 안전 영역**: {SAFE[v['layout']]} 가이드 그림 `0_가이드/안전영역_{v['layout']}.png`",
         "- **글자는 영상에 넣지 마세요.** 사이트가 영상 시간(초)에 맞춰 글자를 바꿔요. 컷 길이를 표대로 맞춰 주세요.\n",
         "## 컷 표\n", "| 컷 | 시간 | 그때 보이는 글자 | 샷·앵글 | 카메라 | 피사체 | 장소 | 빛·색 |", "|---|---|---|---|---|---|---|---|"]
    for s in v["shots"]:
        n, a, b, txt, ang, cam, subj, place, light = s[:9]
        o.append(f"| {n} | {a}~{b}초 ({b-a}초) | {txt} | {ang} | {cam} | {subj} | {place} | {light} |")
    o.append("\n## 컷별 프롬프트\n순서: ① 기준이미지(키 이미지)를 먼저 만들고 → ② 그 이미지를 시작 프레임으로 넣어 영상을 만들어요 → ③ 컷을 이어 붙여요(컷 사이 0.4초 디졸브).\n")
    for s in v["shots"]:
        n, a, b, txt, ang, cam, subj, place, light, safe, key, mot = s
        o += [f"### {v['code']}_{n} · {a}~{b}초 · {txt}",
              f"- 파일: 기준이미지 `{v['code']}_{n}_key.png` · 영상 `{v['code']}_{n}.mp4`",
              f"- 장면: {subj} / {place} / {light}",
              f"- 카메라: {ang}, {cam}",
              f"- 안전 영역: {safe}",
              "- **기준이미지 프롬프트 (영문)**", "```", f"{key}, {BIBLE}, {LOOK}", "```",
              "- **영상 프롬프트 (기준이미지 → 영상, 영문)**", "```", f"{mot}, keep the same people, clothes, lighting and composition as the start frame, smooth cinematic motion, photorealistic", "```",
              f"- 부정 프롬프트: `{NEG}`", ""]
    return "\n".join(o)

ANALYSIS = """# 연세대학교 메인 히어로 분석 (2026-12-20, PC 1440×900 · 모바일 500×900에서 직접 캡처)

캡처는 `1_연세대_참고/`에 있어요. 레이아웃 참고용이고 사이트에는 쓰지 않아요.

## 전체 구조
- 슬라이드 5장, 오른쪽 아래에 `01 / 05` · 이전 · 정지 · 다음. 진행 막대·소리 버튼은 없어요.
- 히어로 높이는 PC에서 화면보다 약 100px 짧아요(900px 화면에서 약 800px). 모바일은 화면 가득.
- 영상·사진 위에 고운 망점(도트) 무늬가 깔려 있어요. 새봄 사이트가 같은 망점을 얹으니 **영상에는 넣지 마세요.**
- 글자 자리는 두 종류예요.
  1. **오른쪽 아래 제목 1줄 + 설명 1줄** (사이트 글자): 01·03·04·05번
  2. **영상에 구운 큰 글자**: 02번(가운데 영문 한 줄), 04번(화면을 채우는 한글 타이포)

## 장별
| 장 | 연세대 | 종류 | 글자 | 새봄에서 |
|---|---|---|---|---|
| 01 | 사람 중심 AI 캠퍼스 비전 선포식 | 행사 사진 | 오른쪽 아래 제목 + 짧은 세로선 뒤 설명 | 03 온마루 학교법인 출범 (영상) |
| 02 | OUR VISION | 약 60초 영상 | 가운데 'OUR VISION —— EDUCATION / RESEARCH / GLOBAL / GOVERNANCE', 끝에 교명 로고 | 02 OUR VISION (영상) |
| 03 | QS 세계대학평가 42위 | 포스터형 사진(해 질 녘 본관·동상, 바닥에 빛나는 세계 지도 선) | 오른쪽 아래 제목·설명, 오른쪽 위 작은 로고 | 04 7개 단과대학 (영상) |
| 04 | 정기기부 Y-MAKER | 응원석 영상 | 영상에 구운 큰 한글 '연세를 향한 / 마음을 가진' → '기부자의 이름 / Y-MAKER'(형광 하늘색) + 오른쪽 아래 제목·설명 | 05 SB 서포터즈 (영상) |
| 05 | 홍보영상 | 학생 인물 사진(담쟁이 창가, 바시티 재킷) | 오른쪽 아래 제목·설명, 누르면 유튜브 | 01 HV-01 홍보영상 (완성) |

## 02번 비전 영상, 자세히
- 'OUR VISION'과 가운데 선(약 80px)은 그대로 있고, **키워드만 장면에 맞춰 바뀌어요.** 한 키워드에 2~3컷(약 12~15초).
  - EDUCATION: 노트북 앞 학생들(역광 창가), 도서관 책장 앞 학생 뒷모습
  - RESEARCH: 의대 시뮬레이션실(교수가 청진기 시연, 가운 학생들), 실험실 클린벤치 앞 연구자 뒷모습
  - GLOBAL: 라운지 국제학생들, 실험실 국제 연구자들
  - GOVERNANCE: 계단식 강의실, 발표자 뒤에서 본 객석
  - 끝: 졸업 가운 학생들이 잔디밭을 달리고, 가운데에 교명 로고(한글 + 영문)
- 글자: 굵은 산세리프 대문자, 흰색, 약 42px(PC). 줄 전체는 가장 긴 키워드 기준으로 가운데, 세로는 히어로 가운데보다 살짝 위.
- 움직임: 처음에 선이 왼쪽부터 그려지고, 키워드는 흐릿하게(블러) 아래에서 살짝 올라오며 나타나요.
- 화면: 인물은 양옆이나 아래, 가운데 띠는 흐린 배경. 노출은 살짝 어둡고, 색은 차분하고 자연스러워요(약간 차가운 그늘).
- 카메라: 컷마다 아주 느린 푸시인·옆 이동·초점 이동. 빠른 컷이나 흔들림이 없어요.
- 모바일: 같은 영상을 가운데만 잘라서 'R VISION'처럼 글자가 잘려요(`MO_02_vision_text_cut_off.jpg`). **새봄은 글자를 사이트에서 얹어서 모바일에서도 잘리지 않아요.**

## 04번 기부 영상, 자세히
- 응원석 영상 위에 아주 굵은 한글(화면 높이의 약 1/6)이 왼쪽 아래 두 줄로, 다음엔 가운데에 크게 나와요. 강조 단어만 형광 하늘색.
- 오른쪽 아래 제목·설명은 큰 글자와 함께 내내 있어요.
- 모바일에서는 큰 글자가 왼쪽으로 잘려요(`MO_04_giving_bigtype_cropped.jpg`). 새봄은 모바일에 맞게 다시 배치해요.

## 03번 포스터 사진
- 모바일은 PC와 다른 세로 사진을 따로 써요(`MO_03_qs_separate_mobile_crop.jpg`, 동상이 가운데). 새봄은 영상 1개를 가운데로 잘라 쓰니, 주인공을 가운데 세로 띠에 두세요.
"""

CHAR = """# 반복 등장 인물 (기준이미지에서 같은 사람으로 맞춰 주세요)
실존 인물과 닮지 않게, 이름 없이 A~D로 불러요.
- **학생 A** (여, 20대 초): 어깨 길이 흑발 단발, 크림 니트 + 짙은 초록 바시티 재킷. HV-02 S01 등
- **학생 B** (남, 20대 초): 짧은 흑발, 흰 셔츠 + 바시티 재킷. HV-02 S02, HV-05
- **학생 C** (여, 20대 초): 긴 머리를 낮게 묶음, 간호대 민트 스크럽 + 흰 가운. HV-02 S05
- **학생 D** (남, 국제학생): 곱슬머리, 바시티 재킷. HV-02 S08, HV-05
- 바시티 재킷: 짙은 초록 몸판 + 크림 소매, 가슴에 작은 동그란 새싹 배지(글자 없음). HV-01에 나온 재킷과 같은 옷이에요. 연세대처럼 큰 학교 이름 글자는 넣지 마세요.
- 졸업 가운: 짙은 초록, 민트 후드.
"""

def common_md():
    return f"""# 공통 설정

## 파일
| 항목 | 값 |
|---|---|
| 비율·크기 | 16:9 · 1920×1080 (최소 1280×720, HV-01과 같은 크기) |
| 프레임 | 24fps |
| 소리 | 없음 |
| 형식 | mp4(H.264). 용량은 제가 줄여요 |
| 컷 이어 붙이기 | 컷 사이 0.4초 디졸브, 총 길이는 각 문서의 초를 정확히 맞춰 주세요(글자가 그 초에 바뀌어요) |
| 모바일 | 따로 안 만들어도 돼요. 화면 가운데 세로 띠(1920 중 가운데 600px)만 보여요 |

## 작업 순서
1. 컷마다 **기준이미지**를 먼저 만들어요 (`HV-02_S01_key.png` …). 인물·옷·빛을 `02_인물과의상.md`대로 맞춰요.
2. 기준이미지를 시작 프레임으로 넣고 **영상 프롬프트**로 5~8초 영상을 만들어요.
3. 컷 표 순서대로 이어 붙여 `HV-02.mp4`처럼 한 편으로 보내 주세요. 기준이미지도 함께 주시면 포스터(영상 뜨기 전 첫 화면)로 써요.

## 화면 톤 (연세대 히어로에서 읽은 것)
- 실사, 자연광, 살짝 어두운 노출(흰 글자가 잘 보이게), 차분한 색, 그늘은 약간 차갑게, 피부는 따뜻하게.
- 카메라는 아주 느리게: 푸시인, 옆 이동, 호, 초점 이동, 드론 상승. 빠른 컷·흔들림 없이.
- 망점 무늬·위아래 어둡게 하는 그러데이션은 **사이트가 얹어요.** 영상에 넣지 마세요.
- 영상 속 글자·간판·로고는 생성하면 깨지니 모두 빼요. 화면·현수막은 무늬만.

## 새봄 캠퍼스 고정 요소 (모든 프롬프트 뒤에 붙어 있어요)
```
{BIBLE}
```
## 공통 화질 문구
```
{LOOK}
```
## 공통 부정 프롬프트
```
{NEG}
```
"""

readme_rows = "".join(f"| {v['slide']} | {v['code']} | {v['name']} | {v['layout']} | {v['total']}초 | {len(v['shots'])}컷 |\n" for v in V)
README = f"""# 새봄대학교 히어로 영상 요청 v2 ({TODAY})

연세대학교 메인 히어로를 PC·모바일에서 다시 캡처해 분석하고, 새봄 히어로를 같은 구조로 다시 짰어요. **이 묶음이 앞서 보낸 HV-02~05 요청을 대신해요.** (슬라이드 순서와 내용이 바뀌었어요)

## 슬라이드 구성
| 장 | 코드 | 내용 | 글자 구조 | 길이 | 컷 |
|---|---|---|---|---|---|
| 01 | HV-01 | 새봄대학교 홍보영상 | BR | 40초 | 완성 |
{readme_rows}
- **BR**: 오른쪽 아래 제목 1줄 + 설명 1줄
- **VISION**: 가운데 'OUR VISION —— 키워드' (연세대 02번 구조)
- **BIG**: 화면을 채우는 큰 한글 타이포 + 오른쪽 아래 제목·설명 (연세대 04번 구조)

## HV-01은 그대로 써요
HV-01은 글자가 들어가지 않은 홍보 몽타주라, 연세대 05번(홍보영상, 오른쪽 아래 글자)과 같은 자리에 맞아요. 오른쪽 아래가 잔디·나무라 글자도 잘 읽혀요. 다시 만들 필요는 없어요. 다만 다른 영상들이 HV-01의 본관·바시티 재킷·봄빛을 따라가도록 `3_HV-01_참고/`에 장면을 넣었어요.

## 들어 있는 것
- `00_연세대_분석.md`: 장별 구조, 비전 영상의 키워드·장면·글자 움직임, 모바일 차이
- `01_공통설정.md`: 파일 규격, 작업 순서(기준이미지 → 영상 → 이어 붙이기), 톤, 고정 요소, 공통 프롬프트
- `02_인물과의상.md`: 여러 컷에 반복되는 학생 A~D, 재킷·가운
- `HV-02_비전.md` · `HV-03_법인출범.md` · `HV-04_7개단과대학.md` · `HV-05_SB서포터즈.md`: 컷 표(초), 카메라·피사체·장소·빛, 안전 영역, **컷별 기준이미지 프롬프트와 영상 프롬프트**
- `요청목록.csv`: 컷 하나에 한 줄(기준이미지·영상 파일 이름, 시간)
- `0_가이드/`: 글자 안전 영역 그림 3종(BR · VISION · BIG)
- `1_연세대_참고/`: 연세대 캡처(PC·모바일)와 설명. 레이아웃 참고용이고 사이트에는 쓰지 않아요
- `3_HV-01_참고/`: HV-01 장면 6장과 모아 보기

## 사이트는 이미 준비됐어요
02번 가운데 키워드 줄과 05번 큰 타이포는 사이트에 들어가 있고, 영상이 없어도 지금 시간표대로 바뀌어요. `HV-02.mp4`처럼 이름만 맞춰 보내 주시면 넣을게요.

## 우선순위
1. HV-02 비전 (가장 눈에 띄는 장) 2. HV-05 SB 서포터즈 3. HV-03 법인 출범 4. HV-04 7개 단과대학
"""

YS_NOTES = {
 "PC_01_ai_campus_photo.jpg": "01 행사 사진. 오른쪽 아래 제목 + 세로선 뒤 설명",
 "PC_02_t00_library_keyword-in.jpg": "02 비전 시작. 선이 그려지고 키워드가 흐릿하게 들어오는 순간",
 "PC_02_education_laptops.jpg": "02 EDUCATION. 역광 창가, 인물은 양옆",
 "PC_02_t14_research_sim.jpg": "02 RESEARCH. 의대 시뮬레이션실",
 "PC_02_research_lab_keyword-rise.jpg": "02 RESEARCH 2컷. 클린벤치 뒷모습, 키워드가 아래에서 올라오는 중",
 "PC_02_global_lounge.jpg": "02 GLOBAL. 라운지 국제학생",
 "PC_02_t32_global_lab.jpg": "02 GLOBAL 2컷. 실험실 국제 연구자",
 "PC_02_t50_governance_lecture.jpg": "02 GOVERNANCE. 계단식 강의실, 발표자 뒤",
 "PC_02_t59_endcard_logo.jpg": "02 끝. 졸업생이 달리는 장면 위 가운데 교명 로고",
 "USER_screenshot_vision_research.png": "튜브님이 보낸 캡처: OUR VISION —— RESEARCH",
 "PC_03_qs_poster_photo.jpg": "03 포스터형 사진. 해 질 녘, 빛나는 지도 선",
 "PC_04_a_giving_bigtype.jpg": "04 기부. 큰 한글 두 줄(왼쪽 아래), 강조 단어만 하늘색",
 "PC_04_b_giving_ymaker.jpg": "04 기부. '기부자의 이름 / Y-MAKER' 가운데 큰 글자",
 "PC_05_promo_still.jpg": "05 홍보영상. 인물 사진, 오른쪽 아래 글자",
 "MO_02_vision_text_cut_off.jpg": "모바일 02. 영상을 가운데만 잘라 글자가 잘림",
 "MO_03_qs_separate_mobile_crop.jpg": "모바일 03. PC와 다른 세로 사진",
 "MO_03_qs_copy_bottom_right.jpg": "모바일 03. 오른쪽 아래 글자, 버튼은 아래 가운데",
 "MO_04_giving_bigtype_cropped.jpg": "모바일 04. 큰 글자가 왼쪽으로 잘림",
}

def csvt():
    b = io.StringIO(); w = csv.writer(b)
    w.writerow(["영상", "슬라이드", "컷", "시작(초)", "끝(초)", "그때 글자", "기준이미지 파일", "영상 파일", "카메라"])
    for v in V:
        for s in v["shots"]:
            w.writerow([v["code"], v["slide"], s[0], s[1], s[2], s[3], f"{v['code']}_{s[0]}_key.png", f"{v['code']}_{s[0]}.mp4", s[5]])
    return "\ufeff" + b.getvalue()

FN = {"HV-02": "HV-02_비전.md", "HV-03": "HV-03_법인출범.md", "HV-04": "HV-04_7개단과대학.md", "HV-05": "HV-05_SB서포터즈.md"}
os.makedirs("/home/claude/pack", exist_ok=True)
zp = f"/home/claude/pack/{NAME}.zip"
hv1 = sorted(glob.glob(os.path.join(HV1, "hv01_*.jpg")))
with zipfile.ZipFile(zp, "w", zipfile.ZIP_DEFLATED) as z:
    P = NAME + "/"
    z.writestr(P + "README.md", README)
    z.writestr(P + "00_연세대_분석.md", ANALYSIS)
    z.writestr(P + "01_공통설정.md", common_md())
    z.writestr(P + "02_인물과의상.md", CHAR)
    for v in V: z.writestr(P + FN[v["code"]], video_md(v))
    z.writestr(P + "요청목록.csv", csvt())
    z.writestr(P + "0_가이드/안전영역_BR.png", guide("BR", hv1[0] if hv1 else None))
    z.writestr(P + "0_가이드/안전영역_VISION.png", guide("VISION", os.path.join(YS, "PC_02_t14_research_sim.jpg")))
    z.writestr(P + "0_가이드/안전영역_BIG.png", guide("BIG", os.path.join(YS, "PC_04_b_giving_ymaker.jpg")))
    notes = ["# 연세대 캡처 설명 (참고용 · 사이트에 쓰지 않음)\n"]
    for fn, note in YS_NOTES.items():
        src = os.path.join(YS, fn)
        if os.path.exists(src):
            z.write(src, P + "1_연세대_참고/" + fn); notes.append(f"- `{fn}`: {note}")
    z.writestr(P + "1_연세대_참고/캡처설명.md", "\n".join(notes) + "\n")
    for r in hv1: z.write(r, P + "3_HV-01_참고/" + os.path.basename(r).replace("hv01_", "HV-01_"))
    if os.path.exists(os.path.join(HV1, "sheet.jpg")): z.write(os.path.join(HV1, "sheet.jpg"), P + "3_HV-01_참고/HV-01_모아보기.jpg")
print(zp)
