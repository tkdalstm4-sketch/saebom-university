/* 서브 페이지 틀: 주소의 ?m=대메뉴&s=중메뉴&t=소메뉴 번호로 제목·위치·왼쪽 메뉴·탭을 채워요 */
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
})();
