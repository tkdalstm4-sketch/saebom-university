/* 서브 페이지 틀: 주소의 ?m=대메뉴&s=중메뉴&t=소메뉴 번호로 제목·위치·왼쪽 메뉴·탭을 채우고,
   본문은 pages/대메뉴-중메뉴-소메뉴.html (소메뉴가 없으면 pages/대메뉴-중메뉴.html) 에서 불러와요. */
(function () {
  var M = window.MENU, q = new URLSearchParams(location.search);
  var m = Math.min(+q.get("m") || 0, M.length - 1), top = M[m];
  var s = Math.min(+q.get("s") || 0, top[1].length - 1), mid = top[1][s];
  var t = q.has("t") ? Math.min(+q.get("t"), mid[1].length - 1) : (mid[1].length ? 0 : null);
  var title = t != null ? mid[1][t] : mid[0];
  function fill(sel, txt) { document.querySelectorAll(sel).forEach(function (e) { e.textContent = txt; }); }
  fill("[data-sub-cat]", top[0]);
  fill("[data-sub-title]", title);
  fill("[data-sub-path]", " › " + top[0] + " › " + mid[0] + (t != null ? " › " + title : ""));
  document.title = title + " | 새봄대학교";
  document.querySelector("[data-lnb]").innerHTML = top[1].map(function (x, j) {
    return '<li><a href="' + menuHref(m, j) + '"' + (j === s ? ' aria-current="page"' : "") + ">" + x[0] + "</a></li>";
  }).join("");
  document.querySelector("[data-tab3]").innerHTML = mid[1].map(function (x, k) {
    return '<a href="' + menuHref(m, s, k) + '"' + (k === t ? ' aria-current="page"' : "") + ">" + x + "</a>";
  }).join("");

  var box = document.querySelector("[data-page]");
  var key = m + "-" + s + (t != null ? "-" + t : "");
  var post = q.get("p"), url = post && /^\d+$/.test(post) ? "pages/post/" + key + "-" + post + ".html" : "pages/" + key + ".html";
  fetch(url, { cache: "no-cache" })
    .then(function (r) { if (!r.ok) throw 0; return r.text(); })
    .then(function (h) {
      box.innerHTML = h; box.classList.add("is-on"); wire(box);
      var pt = box.querySelector("[data-post-title]");
      if (pt) document.title = pt.getAttribute("data-post-title") + " | " + title + " | 새봄대학교";
    })
    .catch(function () { box.innerHTML = '<p class="lead">이 페이지는 내용을 준비하고 있어요. 조금만 기다려 주세요.</p>'; });

  function wire(root) {
    // 게시판·표 검색 (.s-bar) : 같은 본문 안의 표에서 찾는 말이 든 줄만 보여 줘요
    root.querySelectorAll("form[data-filter]").forEach(function (f) {
      var sel = f.querySelector("select"), inp = f.querySelector("input");
      f.addEventListener("submit", function (e) {
        e.preventDefault();
        var word = inp.value.trim().toLowerCase(), scope = sel ? sel.value : "전체", first = sel ? sel.options[0].value : "전체";
        root.querySelectorAll("table.tbl").forEach(function (tb) {
          var heads = [].map.call(tb.querySelectorAll("thead th"), function (th) { return th.textContent.trim(); });
          var col = scope !== first ? heads.indexOf(scope) : -1, shown = 0, body = tb.tBodies[0];
          if (!body) return;
          var old = body.querySelector(".no-res"); if (old) old.remove();
          [].forEach.call(body.rows, function (tr) {
            var cells = tr.cells, txt = (col >= 0 && cells[col] ? cells[col].textContent : tr.textContent).toLowerCase();
            var ok = (!word || txt.indexOf(word) > -1) && (scope === first || col >= 0 || tr.textContent.indexOf(scope) > -1);
            tr.hidden = !ok; if (ok) shown++;
          });
          if (!shown) body.insertAdjacentHTML("beforeend", '<tr class="no-res"><td colspan="' + heads.length + '">찾는 내용이 없어요. 다른 말로 다시 찾아 주세요.</td></tr>');
        });
      });
    });
    // 같은 페이지 안 탭(.tabbox)
    root.querySelectorAll(".tabbox").forEach(function (tb) {
      var bs = tb.querySelectorAll(".tb-tabs button"), ps = tb.querySelectorAll(".tb-panel");
      bs.forEach(function (b, i) {
        b.addEventListener("click", function () {
          bs.forEach(function (x, k) { x.setAttribute("aria-selected", k === i); });
          ps.forEach(function (p, k) { p.hidden = k !== i; });
        });
      });
    });
  }
  var sh = document.querySelector(".loc .share");
  if (sh) sh.addEventListener("click", function () {
    if (navigator.share) navigator.share({ title: document.title, url: location.href }).catch(function () {});
    else if (navigator.clipboard) navigator.clipboard.writeText(location.href).then(function () { sh.textContent = "주소 복사됨"; });
  });
})();
