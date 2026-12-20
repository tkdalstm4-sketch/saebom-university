/* 새봄대학교 메뉴 데이터 — 상단 메뉴·전체 메뉴·모바일 메뉴·사이트맵·서브 왼쪽 메뉴가 모두 여기서 그려져요.
   메뉴를 고칠 때는 이 배열만 고치면 돼요.  [대메뉴, [[중메뉴, [소메뉴...]], ...]] */
window.MENU = [
  ["새봄소개", [
    ["총장실", ["인사말·프로필", "연설문", "총장 동정", "역대 총장"]],
    ["새봄비전", ["건학정신·새봄이념", "비전선언문", "비전체계도"]],
    ["새봄연혁", ["새봄의 발자취", "연표"]],
    ["대학현황", ["현황", "평가", "나눔활동", "학교법인", "대학평의원회", "조직도", "규정집", "안전·보건 방침"]],
    ["새봄상징", ["상징", "UI", "UI 연대기", "기념 엠블럼", "교가", "응원 구호"]],
    ["캠퍼스 견학", ["견학 공지", "단체 견학", "정기 견학", "특별 견학"]],
    ["캠퍼스 안내", ["캠퍼스 소개", "캠퍼스 가이드", "건물과 길", "학생홍보대사", "교내 전화번호", "교내 홈페이지", "오시는 길"]]
  ]],
  ["연구·산학", [
    ["연구활동", ["연구성과 통계", "연구과제 공고", "새봄 리서치 매거진", "연구자·대학원생 연구정보", "관련 사이트"]],
    ["개별 연구자 성과", []],
    ["명예의 전당", []],
    ["연구기관", []]
  ]],
  ["입학·교육", [
    ["입학안내", ["학부 입학", "대학원 입학"]],
    ["대학", []],
    ["대학원", []],
    ["비학위과정", []]
  ]],
  ["대학생활", [
    ["공지사항", []],
    ["행사", []],
    ["행정부서·기관", ["행정부서", "부속기관", "대학·대학원 소속 부속기관", "부속교육기관", "기타 기관"]],
    ["서비스 이용안내", ["복지·체육시설", "교통", "편의시설", "주차", "대관 및 예약", "응급시설"]],
    ["자치활동", []],
    ["분실물 게시판", []]
  ]],
  ["학사지원", [
    ["학사정보", ["학사일정", "학사행정", "대학요람"]],
    ["학부 교육과정", ["교과이수", "수강신청", "성적 평가", "재수강", "전공신청·승인", "교직과정", "계절제 수업", "국내 교환프로그램"]],
    ["등록금", ["등록일정", "등록금 명세표", "납부·반환", "대상별 납부"]],
    ["학부 장학금", ["장학금 안내", "신문고 장학금"]],
    ["증명서 발급", ["학부·대학원 증명", "교직원 증명"]],
    ["온라인 도우미", []],
    ["각종 신청서 양식", []]
  ]],
  ["홍보 아카이브", [
    ["홍보영상", []],
    ["브로슈어", []],
    ["새봄소식", []],
    ["행사일정", []],
    ["사진", []],
    ["소셜미디어", []],
    ["학생언론", []],
    ["뉴스룸", ["보도자료", "언론 속 새봄", "사실은 이렇습니다"]]
  ]],
  ["기타안내", [
    ["사이트맵", []],
    ["FAQ", ["학사 FAQ", "FAQ"]],
    ["채용안내", []],
    ["입찰공고", []],
    ["정보공개", ["제도 안내", "공개청구 및 비공개 대상", "청구 접수", "사전정보공개"]],
    ["개인정보처리방침", ["목적 외 이용 대장", "영상정보처리기기 방침"]],
    ["법적고지", []]
  ]]
];

(function () {
  var M = window.MENU;
  function href(i, j, k) {
    if (i === 6 && j === 0) return "sitemap.html";
    return "sub.html?m=" + i + "&s=" + (j || 0) + (k != null ? "&t=" + k : "");
  }
  window.menuHref = href;
  function esc(s) { return String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;"); }

  // 상단 GNB + 펼침 메뉴(메가)
  var gnb = document.querySelector("[data-gnb]");
  if (gnb) {
    gnb.innerHTML = M.map(function (m, i) {
      return '<li><a href="' + href(i, 0) + '">' + esc(m[0]) + "</a></li>";
    }).join("");
  }
  var mega = document.querySelector("[data-mega]");
  if (mega) {
    mega.innerHTML = M.map(function (m, i) {
      return '<div class="mega-col"><ul>' + m[1].map(function (s, j) {
        return '<li><a href="' + href(i, j) + '">' + esc(s[0]) + "</a></li>";
      }).join("") + "</ul></div>";
    }).join("");
  }
  // 전체 메뉴(MENU 버튼) · 사이트맵
  function full(el) {
    el.innerHTML = M.map(function (m, i) {
      return '<section class="fm-col"><h3><a href="' + href(i, 0) + '">' + esc(m[0]) + "</a></h3><ul>" +
        m[1].map(function (s, j) {
          return '<li><a href="' + href(i, j) + '">' + esc(s[0]) + "</a>" +
            (s[1].length ? '<ul class="fm-3">' + s[1].map(function (t, k) {
              return '<li><a href="' + href(i, j, k) + '">' + esc(t) + "</a></li>";
            }).join("") + "</ul>" : "") + "</li>";
        }).join("") + "</ul></section>";
    }).join("");
  }
  document.querySelectorAll("[data-fullmenu]").forEach(full);
  // 모바일 서랍 메뉴(아코디언)
  var mob = document.querySelector("[data-mobmenu]");
  if (mob) {
    mob.innerHTML = M.map(function (m, i) {
      return '<li><button type="button" class="mm-1" aria-expanded="false">' + esc(m[0]) + "</button><ul>" +
        m[1].map(function (s, j) { return '<li><a href="' + href(i, j) + '">' + esc(s[0]) + "</a></li>"; }).join("") +
        "</ul></li>";
    }).join("");
    mob.addEventListener("click", function (e) {
      var b = e.target.closest(".mm-1"); if (!b) return;
      var open = b.getAttribute("aria-expanded") === "true";
      mob.querySelectorAll(".mm-1").forEach(function (x) { x.setAttribute("aria-expanded", "false"); });
      b.setAttribute("aria-expanded", open ? "false" : "true");
    });
  }

  // 헤더 동작
  var hd = document.querySelector(".hd");
  if (hd) {
    var wrap = hd.querySelector(".gnb-wrap");
    // 펼침 메뉴 칸을 대메뉴 글자 위치에 맞춰요
    var align = function () {
      var lis = hd.querySelectorAll(".gnb > li"), cols = hd.querySelectorAll(".mega-col"), box = hd.querySelector(".mega-cols");
      if (!lis.length || !box) return;
      var base = hd.querySelector(".mega .inner").getBoundingClientRect().left;
      box.style.marginLeft = (lis[0].getBoundingClientRect().left - base - parseFloat(getComputedStyle(hd.querySelector(".mega .inner")).paddingLeft)) + "px";
      lis.forEach(function (li, i) { if (cols[i]) cols[i].style.setProperty("--colw", li.getBoundingClientRect().width + "px"); });
    };
    if (wrap) {
      wrap.addEventListener("mouseenter", function () { hd.classList.add("is-mega"); align(); });
      hd.addEventListener("mouseleave", function () { hd.classList.remove("is-mega"); });
      wrap.addEventListener("focusin", function () { hd.classList.add("is-mega"); });
    }
    window.addEventListener("scroll", function () { hd.classList.toggle("is-scrolled", window.scrollY > 40); }, { passive: true });
  }
  function toggler(btnSel, cls) {
    document.querySelectorAll(btnSel).forEach(function (b) {
      b.addEventListener("click", function () {
        var on = document.body.classList.toggle(cls);
        document.querySelectorAll(btnSel).forEach(function (x) { x.setAttribute("aria-expanded", on ? "true" : "false"); });
      });
    });
  }
  toggler("[data-open-all]", "open-all");
  toggler("[data-open-search]", "open-search");
  toggler("[data-open-mob]", "open-mob");
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape") document.body.classList.remove("open-all", "open-search", "open-mob");
  });


  // 준비 중 안내창: 아직 갈 곳이 없는 링크(href="#")와 [data-soon]을 누르면 띄워요
  var soon = null;
  function openSoon(name) {
    if (!soon) {
      soon = document.createElement("div");
      soon.className = "soon"; soon.setAttribute("role", "dialog"); soon.setAttribute("aria-modal", "true"); soon.setAttribute("aria-labelledby", "soon-t");
      soon.innerHTML = '<div class="soon-dim" data-soon-close></div><div class="soon-box">' +
        '<img src="images/brand/saebom-univ_symbol_color.svg" alt="" width="44" height="44">' +
        '<h2 id="soon-t">준비 중이에요</h2><p class="soon-name"></p>' +
        '<p>이 서비스는 지금 열심히 준비하고 있어요. 더 편리한 모습으로 곧 찾아올게요.</p>' +
        '<p class="soon-sub">급한 문의는 대표전화 044-000-1000으로 연락해 주세요.</p>' +
        '<button type="button" class="soon-ok" data-soon-close>확인</button></div>';
      document.body.appendChild(soon);
      soon.addEventListener("click", function (e) { if (e.target.closest("[data-soon-close]")) closeSoon(); });
    }
    soon.querySelector(".soon-name").textContent = name ? "‘" + name + "’" : "";
    soon.querySelector(".soon-name").hidden = !name;
    soon._back = document.activeElement;
    document.body.classList.add("open-soon");
    soon.querySelector(".soon-ok").focus();
  }
  function closeSoon() {
    document.body.classList.remove("open-soon");
    if (soon && soon._back && soon._back.focus) soon._back.focus();
  }
  document.addEventListener("click", function (e) {
    var a = e.target.closest('a[href="#"], [data-soon]');
    if (!a) return;
    e.preventDefault();
    var name = (a.getAttribute("data-soon") || a.getAttribute("aria-label") || a.textContent || "").replace(/[↗→›‹+]/g, "").replace(/\s+/g, " ").trim();
    if (/^\d+$/.test(name) || name === "다음" || name === "이전") name = "다음 쪽 목록";
    if (name.length > 30) name = name.slice(0, 30) + "…";
    openSoon(name);
  });
  document.addEventListener("keydown", function (e) { if (e.key === "Escape" && document.body.classList.contains("open-soon")) closeSoon(); });

  // 통합검색: 메뉴 이름에서 찾아 바로 가는 길을 보여 줘요
  var sf = document.querySelector("form[data-srch]"), sres = document.querySelector("[data-srch-res]");
  if (sf && sres) {
    var pool = [];
    M.forEach(function (m, i) {
      m[1].forEach(function (s, j) {
        pool.push({ t: s[0], path: m[0] + " › " + s[0], h: href(i, j) });
        s[1].forEach(function (x, k) { pool.push({ t: x, path: m[0] + " › " + s[0] + " › " + x, h: href(i, j, k) }); });
      });
    });
    var run = function () {
      var w = sf.querySelector("input").value.trim().toLowerCase().replace(/\s+/g, "");
      if (!w) { sres.hidden = true; sres.innerHTML = ""; return; }
      var hit = pool.filter(function (p) { return p.path.toLowerCase().replace(/\s+/g, "").indexOf(w) > -1; }).slice(0, 8);
      sres.hidden = false;
      sres.innerHTML = hit.length ? "<ul>" + hit.map(function (p) { return '<li><a href="' + p.h + '"><b>' + esc(p.t) + "</b><span>" + esc(p.path) + "</span></a></li>"; }).join("") + "</ul>"
        : '<p class="none">‘' + esc(sf.querySelector("input").value.trim()) + '’에 맞는 메뉴를 찾지 못했어요. 다른 말로 찾아 보거나 아래 추천 검색어를 눌러 보세요.</p>';
    };
    sf.addEventListener("submit", function (e) { e.preventDefault(); run(); var a = sres.querySelector("a"); if (a && sres.querySelectorAll("a").length === 1) location.href = a.getAttribute("href"); });
    sf.querySelector("input").addEventListener("input", run);
  }

  // 맨 위로
  var top = document.querySelector("[data-top]");
  if (top) {
    top.addEventListener("click", function () { window.scrollTo({ top: 0, behavior: "smooth" }); });
    window.addEventListener("scroll", function () { top.classList.toggle("on", window.scrollY > 600); }, { passive: true });
  }
  // 퀵 서비스
  var q = document.querySelector("[data-quick]");
  if (q) {
    q.querySelector(".qk-btn").addEventListener("click", function () { q.classList.toggle("on"); });
    q.querySelectorAll(".qk-tab").forEach(function (t, i) {
      t.addEventListener("click", function () {
        q.querySelectorAll(".qk-tab").forEach(function (x, k) { x.setAttribute("aria-selected", k === i); });
        q.querySelectorAll(".qk-panel").forEach(function (p, k) { p.hidden = k !== i; });
      });
    });
  }
  // 언어 선택
  document.querySelectorAll(".lang-sel").forEach(function (l) {
    var b = l.querySelector("button");
    b.addEventListener("click", function () { var on = l.classList.toggle("on"); b.setAttribute("aria-expanded", on); });
    document.addEventListener("click", function (e) { if (!l.contains(e.target)) { l.classList.remove("on"); b.setAttribute("aria-expanded", "false"); } });
  });
  // 관련 사이트 선택
  document.querySelectorAll("[data-family]").forEach(function (f) {
    f.querySelector("button").addEventListener("click", function () { f.classList.toggle("on"); });
  });
})();
