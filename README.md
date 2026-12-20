# 새봄대학교 (SAEBOM UNIVERSITY)

온마루 그룹 계열 가상의 대학 사이트. 정적 HTML이라 빌드 없이 그대로 배포돼요.
뼈대 레퍼런스: 연세대학교 메인(yonsei.ac.kr/sc) 구조 — 글·사진·로고는 모두 새봄 것으로 따로 만들어요.

## 폴더
| 경로 | 내용 |
|---|---|
| `index.html` | 홈 (14개 섹션) |
| `pages/` | 서브 페이지 본문 104쪽 (`tools/content/s*.py` 에서 `python3 tools/build_pages.py` 로 만들어요) |
| `sub.html` | 서브 페이지 틀 — `?m=대메뉴&s=중메뉴&t=소메뉴` 번호로 제목·왼쪽 메뉴가 바뀜 |
| `sitemap.html` | 사이트맵 |
| `js/menu.js` | **메뉴 데이터 한 곳** (상단·전체·모바일·사이트맵·서브 메뉴 모두 여기서 그림) |
| `css/common.css` | 키 컬러(진한 민트 #2B7470 · 로빈 민트 #8FCFCB) · 헤더 · 푸터 |
| `images/brand/` | 대학 로고(심볼 · 가로형 국문, 컬러·흰색·검정) — 임시본, 원본 SVG 받으면 교체 |
| `tools/build.py` | 헤더·푸터·홈 내용 → html 3장 생성 (`python3 tools/build.py`) |
| `tools/make_req.py` | 빈 사진·영상 자리만 모아 요청 zip 생성 |

## 홈 섹션 순서
1 히어로 영상 슬라이드 → 2 새봄 포커스 → 3 새봄다움 소개 → 4 History·Research·Giving → 5 새봄의 발자취(연표)
→ 6 지속가능성·품질 → 7 새봄의 시선(칼럼) → 8 새봄소식(탭 3) → 9 공지사항 + 10 캘린더 → 11 주요 서비스
→ 12 숫자로 보는 새봄 → 13 커뮤니티 → 14 의견 게시판 / 고정: 퀵메뉴 · TOP · 팝업존

## 사진·영상 넣기
`<div class="ph" data-slot="코드">` 자리에 `images/코드.webp` (영상은 `video/코드.mp4`)를 넣어요.

## Cloudflare Pages
Workers & Pages → Create → Pages → Connect to Git → `saebom-university` 저장소
- 프로덕션 브랜치 `main` · 프레임워크 없음 · 빌드 명령 비움 · 출력 폴더 `/`
- 주소: https://saebom-university.pages.dev/
