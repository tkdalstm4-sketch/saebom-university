/* 새봄대학교 홈 동작: 히어로 영상 슬라이드, 가로 슬라이드, 탭, 캘린더, 팝업존 */
(function () {
  // 1. 히어로 (연세대식 5장): 이전/다음/정지·재생, 영상이 있는 장에서만 소리 버튼
  //    영상 파일이 들어오면 .ph 안에 <video muted playsinline loop> 를 넣으면 자동으로 재생돼요.
  var hero = document.querySelector(".hero");
  if (hero) {
    // PC·모바일 영상이 따로 있으면 화면 너비에 맞는 파일과 포스터를 써요 (source media를 모르는 브라우저도 맞춰 줌)
    var moQ = window.matchMedia("(max-width: 640px)");
    function pickSrc() {
      hero.querySelectorAll("video[data-mo]").forEach(function (v) {
        var want = moQ.matches ? v.dataset.mo : v.dataset.pc;
        if (!v.dataset.pcPoster) v.dataset.pcPoster = v.getAttribute("poster") || "";
        var pos = moQ.matches && v.dataset.moPoster ? v.dataset.moPoster : v.dataset.pcPoster;
        if (pos) v.setAttribute("poster", pos);
        if (v.currentSrc && v.currentSrc.indexOf(want) === -1) { v.src = want; v.load(); }
      });
    }
    pickSrc();
    hero.querySelectorAll("video[data-mo]").forEach(function (v) { v.addEventListener("loadstart", pickSrc, { once: true }); });
    (moQ.addEventListener ? moQ.addEventListener("change", pickSrc) : moQ.addListener(pickSrc));
    var slides = hero.querySelectorAll(".hero-slide"), n = slides.length, cur = 0, timer = null, playing = true;
    var DUR = 7000, numEl = hero.querySelector(".num b"), playBtn = hero.querySelector("[data-play]"), snd = hero.querySelector("[data-sound]");
    hero.style.setProperty("--dur", DUR / 1000 + "s");
    function show(i) {
      slides.forEach(function (s, k) { var v = s.querySelector("video"); if (v && k !== i) v.pause(); });
      slides[cur].classList.remove("on");
      cur = (i + n) % n;
      var sl = slides[cur]; sl.classList.add("on");
      var v = sl.querySelector("video");
      // 소리 버튼은 소리가 든 영상(data-audio="on")이 있는 장에서만 보여요
      hero.classList.toggle("has-video", !!v && sl.dataset.audio === "on");
      if (v) { v.currentTime = 0; if (playing) v.play().catch(function () {}); }
      numEl.textContent = String(cur + 1).padStart(2, "0");
      clearTimeout(timer);
      // 영상이 있는 장은 영상 길이만큼 보여 준 뒤 다음 장으로 넘어가요 (영상 정보가 늦게 오면 그때 다시 맞춰요)
      var ms = v && v.duration ? Math.max(DUR, v.duration * 1000) : (sl.dataset.len ? sl.dataset.len * 1000 : DUR);
      startAt = performance.now();
      hero.style.setProperty("--dur", ms / 1000 + "s");
      hero.classList.remove("playing"); void hero.offsetWidth; if (playing) hero.classList.add("playing");
      if (playing) timer = setTimeout(function () { show(cur + 1); }, ms);
      if (v && !v.duration) v.addEventListener("loadedmetadata", function () { if (slides[cur] === sl) show(cur); }, { once: true });
    }
    // 영상 속 시간에 맞춰 가운데 키워드·큰 타이포를 바꿔요 (영상이 없으면 슬라이드가 보인 시간 기준)
    var startAt = performance.now();
    setInterval(function () {
      var sl = slides[cur], v = sl.querySelector("video"), cues = sl.querySelectorAll(".kw");
      if (!cues.length) return;
      var t = v && v.readyState > 0 ? v.currentTime : (performance.now() - startAt) / 1000 % (Number(sl.dataset.len) || 10);
      cues.forEach(function (k) { k.classList.toggle("on", t >= Number(k.dataset.t0) && t < Number(k.dataset.t1)); });
      var vis = sl.querySelector(".hero-vision"), end = sl.querySelector(".vend");
      if (vis && end) vis.classList.toggle("is-end", end.classList.contains("on"));
    }, 100);
    hero.querySelector("[data-prev]").addEventListener("click", function () { show(cur - 1); });
    hero.querySelector("[data-next]").addEventListener("click", function () { show(cur + 1); });
    playBtn.addEventListener("click", function () {
      playing = !playing;
      playBtn.setAttribute("aria-label", playing ? "슬라이드 정지" : "슬라이드 재생");
      playBtn.innerHTML = playing ? ICON.pause : ICON.play;
      var v = slides[cur].querySelector("video"); if (v) playing ? v.play().catch(function () {}) : v.pause();
      show(cur);
    });
    snd.addEventListener("click", function () {
      var on = snd.getAttribute("aria-pressed") !== "true";
      snd.setAttribute("aria-pressed", on); snd.setAttribute("aria-label", on ? "영상 음성 정지" : "영상 음성 재생");
      snd.innerHTML = on ? ICON.volon : ICON.vol;
      hero.querySelectorAll("video").forEach(function (v) { v.muted = !on; });
    });
    if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) playBtn.click();
    show(0);
  }

  // 가로 슬라이드(포커스·발자취·칼럼·주요서비스·커뮤니티): 이전/다음 버튼
  document.querySelectorAll("[data-rail]").forEach(function (box) {
    var rail = box.querySelector(".rail");
    box.querySelectorAll("[data-dir]").forEach(function (b) {
      b.addEventListener("click", function () {
        var item = rail.firstElementChild, step = item ? item.getBoundingClientRect().width + parseFloat(getComputedStyle(rail).gap || 0) : 300;
        rail.scrollBy({ left: step * Number(b.dataset.dir), behavior: "smooth" });
      });
    });
  });

  // 탭(새봄소식 3탭, 공지사항)
  document.querySelectorAll("[data-tabs]").forEach(function (g) {
    var tabs = g.querySelectorAll('[role="tab"]');
    tabs.forEach(function (t, i) {
      t.addEventListener("click", function () {
        tabs.forEach(function (x, k) { x.setAttribute("aria-selected", k === i); });
        var panels = document.querySelectorAll("[data-panel='" + g.dataset.tabs + "']");
        panels.forEach(function (p, k) { p.hidden = k !== i; });
      });
    });
  });

  // 10. 새봄 캘린더 (학사일정은 임시 일정)
  var cal = document.querySelector("[data-cal]");
  if (cal) {
    var EV = {   // "YYYY-MM-DD": 일정 이름  ← 임시 데이터
      "2026-12-07": "2학기 기말시험 시작", "2026-12-18": "2학기 종강", "2026-12-21": "겨울 계절학기 개강",
      "2026-12-25": "성탄절", "2027-01-05": "2027학년도 정시 원서접수", "2027-01-15": "겨울 계절학기 종강",
      "2027-02-09": "1학기 수강신청", "2027-02-24": "학위수여식", "2027-03-02": "1학기 개강"
    };
    var now = new Date(), y = now.getFullYear(), m = now.getMonth();
    function pad(x) { return String(x).padStart(2, "0"); }
    function draw() {
      cal.querySelector("strong").textContent = y + ". " + pad(m + 1);
      var first = new Date(y, m, 1).getDay(), days = new Date(y, m + 1, 0).getDate(), prev = new Date(y, m, 0).getDate();
      var html = "", d = 1 - first, list = "";
      for (var r = 0; r < 6; r++) {
        html += "<tr>";
        for (var c = 0; c < 7; c++, d++) {
          if (d < 1) html += '<td class="out"><span>' + (prev + d) + "</span></td>";
          else if (d > days) html += '<td class="out"><span>' + (d - days) + "</span></td>";
          else {
            var key = y + "-" + pad(m + 1) + "-" + pad(d), cls = [];
            if (EV[key]) { cls.push("ev"); list += "<li><b>" + pad(m + 1) + "." + pad(d) + "</b>" + EV[key] + "</li>"; }
            if (y === now.getFullYear() && m === now.getMonth() && d === now.getDate()) cls.push("today");
            html += '<td class="' + cls.join(" ") + '"><span>' + d + "</span></td>";
          }
        }
        html += "</tr>";
        if (d > days) break;
      }
      cal.querySelector("tbody").innerHTML = html;
      cal.querySelector(".cal-ev").innerHTML = list || "<li>이달에는 등록된 학사일정이 없어요.</li>";
    }
    cal.querySelector("[data-cal-prev]").addEventListener("click", function () { m--; if (m < 0) { m = 11; y--; } draw(); });
    cal.querySelector("[data-cal-next]").addEventListener("click", function () { m++; if (m > 11) { m = 0; y++; } draw(); });
    draw();
  }

  // 팝업존: "오늘 하루 열지 않기" (브라우저 저장소가 막혀 있으면 그냥 매번 열려요)
  var pop = document.querySelector("[data-popup]");
  if (pop) {
    var KEY = "saebom-univ-popup", today = new Date().toISOString().slice(0, 10), hide = false;
    try { hide = localStorage.getItem(KEY) === today; } catch (e) {}
    pop.hidden = hide;
    pop.querySelector("[data-popup-close]").addEventListener("click", function () {
      if (pop.querySelector("input").checked) { try { localStorage.setItem(KEY, today); } catch (e) {} }
      pop.hidden = true;
    });
    document.querySelectorAll("[data-popup-open]").forEach(function (b) { b.addEventListener("click", function () { pop.hidden = false; }); });
  }
})();
