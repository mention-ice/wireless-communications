/* Lecture 1, Section 1.5: waterfilling. A vessel whose floor above sub-channel j is at the height
   sigma^2 / lambda_j; the slider pours the total power P; the level is 1/mu and the depth above each
   floor is P_j*. The readout compares the rate with the one of equal power.
   Two vessels: the two sub-channels of the example of the notes (lambda = 2 and 1/2, sigma^2 = 1),
   and eight sub-channels. Draws into every [data-widget="w1-waterfill"]. Optional argument: P=0.5.
   No libraries. */
(function () {
  "use strict";
  var NAME = "w1-waterfill", SVGNS = "http://www.w3.org/2000/svg";
  var PMAX = 12;
  var VESSELS = [
    { name: "Example 1.3", floors: [0.5, 2], ymax: 8 },
    { name: "8 sub-channels", floors: [2.6, 0.9, 1.2, 2.3, 0.5, 1.6, 1.3, 3.1], ymax: 4.4 }
  ];

  function el(tag, cls, html) {
    var e = document.createElement(tag);
    if (cls) e.className = cls;
    if (html != null) e.innerHTML = html;
    return e;
  }
  function svg(tag, attrs, parent) {
    var e = document.createElementNS(SVGNS, tag);
    for (var k in attrs) e.setAttribute(k, attrs[k]);
    if (parent) parent.appendChild(e);
    return e;
  }
  function text(parent, x, y, s, cls, anchor) {
    var t = svg("text", { x: x, y: y, "class": cls || "tick", "text-anchor": anchor || "middle" }, parent);
    t.textContent = s;
    return t;
  }
  function log2(x) { return Math.log(x) / Math.LN2; }
  function num(x, d) { return x.toFixed(d == null ? 2 : d); }
  function trim(t) { return t.indexOf(".") >= 0 ? t.replace(/0+$/, "").replace(/\.$/, "") : t; }

  // The level 1/mu for a total power P: the k lowest floors are covered, for the largest k such that
  // the level (P + sum of these floors) / k is above the k-th floor.
  function level(floors, P) {
    var f = floors.slice().sort(function (a, b) { return a - b; });
    var sum = 0, lev = f[0] + P;
    for (var k = 1; k <= f.length; k++) {
      sum += f[k - 1];
      var l = (P + sum) / k;
      if (l > f[k - 1]) lev = l; else break;
    }
    return lev;
  }

  function build(root) {
    var a = {};
    (root.getAttribute("data-args") || "").split(/\s+/).forEach(function (kv) { var m = kv.match(/^(\w+)=(.*)$/); if (m) a[m[1]] = m[2]; });
    var P = isFinite(parseFloat(a.P)) ? parseFloat(a.P) : 0.5;
    var which = 0;
    root.innerHTML = "";
    var box = el("div", "cw");
    box.appendChild(el("p", "cw-title", "Try it: pour the power"));
    var ctl = el("div", "cw-controls");
    var lab = el("label", "cw-ctl"); lab.appendChild(document.createTextNode("P ="));
    var rng = el("input"); rng.type = "range"; rng.min = 0.05; rng.max = PMAX; rng.step = 0.05; rng.value = P;
    rng.setAttribute("aria-label", "total power P");
    var val = el("span", "cw-ctl-val"); lab.appendChild(rng); lab.appendChild(val);
    var tg = el("span", "cw-toggle"), btns = [];
    VESSELS.forEach(function (v, i) {
      var b = el("button", null, v.name); b.type = "button";
      b.addEventListener("click", function () { which = i; draw(); });
      tg.appendChild(b); btns.push(b);
    });
    ctl.appendChild(lab); ctl.appendChild(tg);
    box.appendChild(ctl);

    var fig = el("div", "cw-figure");
    // Two geometries: the wide one, and a narrow one for a phone, so that the labels keep their size.
    var W, H, x0, x1, y0, y1, narrow = null;
    var s = svg("svg", { role: "img", "aria-label": "waterfilling: the floor of each sub-channel, the water level and the power of each sub-channel" });
    fig.appendChild(s); box.appendChild(fig);
    var read = el("p", "cw-readout"); box.appendChild(read);
    var stats = el("dl", "cw-stats"); box.appendChild(stats);
    box.appendChild(el("p", "cw-note", "The floor of sub-channel <i>j</i> is at &sigma;&sup2;/&lambda;<sub><i>j</i></sub>, with &sigma;&sup2; = 1. The rates are in bits per channel use, summed over the sub-channels."));
    root.appendChild(box);

    function draw() {
      var v = VESSELS[which], F = v.floors, n = F.length;
      var lev = level(F, P);
      var nw = (fig.clientWidth || 600) < 480;
      if (nw !== narrow) {
        narrow = nw;
        // narrow: one unit of the drawing is one pixel, so the labels keep their size
        if (narrow) { W = Math.max(250, Math.round(fig.clientWidth || 300)); H = 292; x0 = 26; x1 = W - 4; y0 = 252; y1 = 46; }
        else { W = 600; H = 326; x0 = 54; x1 = 588; y0 = 278; y1 = 44; }
        s.setAttribute("viewBox", "0 0 " + W + " " + H);
      }
      function Y(h) { return y0 - Math.min(h, v.ymax) / v.ymax * (y0 - y1); }
      while (s.firstChild) s.removeChild(s.firstChild);
      var cw = (x1 - x0) / n, gap = n > 4 ? (narrow ? 3 : 4) : 10;
      // axis
      svg("line", { x1: x0, x2: x0, y1: y0, y2: y1, "class": "ax" }, s);
      var step = v.ymax > 5 ? 2 : 1;
      for (var h = 0; h <= v.ymax; h += step) {
        svg("line", { x1: x0 - 4, x2: x0, y1: Y(h), y2: Y(h), "class": "ax" }, s);
        text(s, x0 - 8, Y(h) + 4, String(h), "tick", "end");
      }
      var wf = 0, eq = 0, used = 0, parts = [];
      for (var j = 0; j < n; j++) {
        var xa = x0 + j * cw + gap / 2, w = cw - gap, pj = Math.max(lev - F[j], 0);
        if (pj > 0) {
          svg("rect", { x: xa, y: Y(lev), width: w, height: Y(F[j]) - Y(lev), "class": "wf-water" }, s);
          used += 1;
        }
        svg("rect", { x: xa, y: Y(F[j]), width: w, height: y0 - Y(F[j]), "class": "wf-floor" }, s);
        var mid = xa + w / 2;
        text(s, mid, y0 + 16, n > 4 ? String(j + 1) : "sub-channel " + (j + 1), "tick");
        if (!(narrow && n > 4)) text(s, mid, y0 + 31, "λ = " + trim(num(1 / F[j], 2)), "tick");
        var lbl = pj > 0 ? num(pj) : "0";
        // the powers are written in a row at the top of the vessel, above their sub-channels
        text(s, mid, y1 + 2, n > 4 ? (narrow && pj > 0 ? trim(num(pj, 1)) : lbl) : "P" + "₁₂₃₄"[j] + "* = " + lbl, pj > 0 ? "lbl wf-on" : "lbl wf-off");
        wf += log2(1 + pj / F[j]);
        eq += log2(1 + P / n / F[j]);
        parts.push("<i>P</i><sub>" + (j + 1) + "</sub>* = " + lbl);
      }
      svg("line", { x1: x0, x2: x1, y1: y0, y2: y0, "class": "ax" }, s);
      svg("line", { x1: x0, x2: x1, y1: Y(lev), y2: Y(lev), "class": "wf-level" }, s);
      // the legend of the level, in the top right corner: a piece of the dashed line and the value
      var leg = text(s, x1, y1 - 26, "water level 1/μ = " + num(lev), "lbl wf-on", "end");
      var lw = leg.getComputedTextLength ? leg.getComputedTextLength() : 150;
      if (!(lw > 0)) lw = 150;
      svg("line", { x1: x1 - lw - 36, x2: x1 - lw - 7, y1: y1 - 30, y2: y1 - 30, "class": "wf-level" }, s);
      text(s, narrow ? 0 : x0 - 44, narrow ? y1 - 12 : y1 + 2, "σ²/λ", "lbl-i", "start");
      if (n > 4 && !narrow) text(s, x0 + 4, y1 - 26, "power of each sub-channel ↓", "tick", "start");
      if (narrow && n > 4) text(s, (x0 + x1) / 2, y0 + 31, "sub-channel", "tick");

      val.textContent = num(P);
      btns.forEach(function (b, i) { b.setAttribute("aria-pressed", i === which ? "true" : "false"); });
      var sorted = F.slice().sort(function (p, q) { return p - q; });
      var r = "<b><i>P</i> = " + num(P) + "</b>: the water level is 1/&mu; = " + num(lev) + " and covers <b>" + used + " of " + n + "</b> sub-channel" + (n > 1 ? "s" : "") + ". ";
      if (n <= 4) r += parts.join(", ") + ". ";
      if (used < n) {
        var need = 0, next = sorted[used];
        for (var k = 0; k < used; k++) need += next - sorted[k];
        r += "The next one gets power once <i>P</i> &gt; " + num(need) + ".";
      } else {
        r += "All the sub-channels are used: more power now raises them all by the same amount.";
      }
      read.innerHTML = r;
      stats.innerHTML = "<div><dt>waterfilling</dt><dd>" + num(wf) + " bits</dd></div>" +
        "<div><dt>equal power</dt><dd>" + num(eq) + " bits</dd></div>" +
        "<div><dt>gain of waterfilling</dt><dd>" + num(wf - eq) + " bits" + (eq > 0.005 ? " (" + num(100 * (wf / eq - 1), 0) + " %)" : "") + "</dd></div>";
    }
    rng.addEventListener("input", function () { P = parseFloat(rng.value); draw(); });
    draw();
    if (window.ResizeObserver) new ResizeObserver(function () { var w = fig.clientWidth || 600; if ((w < 480) !== narrow || (narrow && Math.abs(w - W) > 8)) { narrow = null; draw(); } }).observe(fig);
  }

  function init() { document.querySelectorAll('[data-widget="' + NAME + '"]').forEach(build); }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init); else init();
})();
