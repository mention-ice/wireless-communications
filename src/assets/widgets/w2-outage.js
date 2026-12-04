/* Lecture 2, Section 2.5: outage probability of a SIMO channel against the SNR, for 1 to 4 receive
   antennas, on logarithmic scales. Two channels: independent Rayleigh fading (||h||^2 is a sum of
   n independent exponential variables: diversity gain, the slope changes) and line of sight
   (||h||^2 = n |a|^2: power gain, the curve only moves). Sliders: the rate R and the outage
   probability that is tolerated; the readout gives the SNR that each number of antennas needs.
   Draws into every [data-widget="w2-outage"]. Optional arguments: R=2 eps=2 (10^-eps).
   No libraries. */
(function () {
  "use strict";
  var NAME = "w2-outage", SVGNS = "http://www.w3.org/2000/svg";
  var NMAX = 4, XMIN = -10, XMAX = 40, EMIN = 6;          // SNR axis in dB; outage down to 10^-EMIN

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
  function num(x, d) { return x.toFixed(d == null ? 1 : d); }
  function pct(e) { return e === 1 ? "10 %" : e === 2 ? "1 %" : e === 3 ? "0.1 %" : e === 4 ? "0.01 %" : "0.001 %"; }

  // P{ sum of n independent exponential variables of mean 1 < t } = e^-t sum_{k >= n} t^k / k!
  function gammaCdf(n, t) {
    var term = Math.exp(-t), k;
    for (k = 1; k <= n; k++) term *= t / k;
    var sum = 0;
    for (k = n; k < n + 60 && term > 1e-300; k++) { sum += term; term *= t / (k + 1); }
    return Math.min(sum, 1);
  }
  // outage probability at a threshold t = (2^R - 1) / SNR
  function pout(n, t, los) { return los ? 1 - Math.exp(-t / n) : gammaCdf(n, t); }
  // the threshold t at which the outage probability is p
  function tFor(n, p, los) {
    if (los) return -n * Math.log(1 - p);
    var lo = -40, hi = 6, i, m;                              // bisection on ln t
    for (i = 0; i < 70; i++) { m = (lo + hi) / 2; if (gammaCdf(n, Math.exp(m)) < p) lo = m; else hi = m; }
    return Math.exp((lo + hi) / 2);
  }

  function build(root) {
    var a = {};
    (root.getAttribute("data-args") || "").split(/\s+/).forEach(function (kv) { var m = kv.match(/^(\w+)=(.*)$/); if (m) a[m[1]] = m[2]; });
    var R = isFinite(parseFloat(a.R)) ? parseFloat(a.R) : 2;
    var E = isFinite(parseInt(a.eps, 10)) ? parseInt(a.eps, 10) : 2;
    var los = false;
    root.innerHTML = "";
    var box = el("div", "cw");
    box.appendChild(el("p", "cw-title", "Try it: more antennas against the deep fades"));
    var ctl = el("div", "cw-controls");
    function slider(label, min, max, step, value, aria) {
      var lab = el("label", "cw-ctl"); lab.appendChild(document.createTextNode(label));
      var r = el("input"); r.type = "range"; r.min = min; r.max = max; r.step = step; r.value = value;
      r.setAttribute("aria-label", aria);
      var v = el("span", "cw-ctl-val"); lab.appendChild(r); lab.appendChild(v);
      ctl.appendChild(lab);
      return { input: r, val: v };
    }
    var sR = slider("R =", 0.5, 6, 0.5, R, "rate R in bits per second per hertz");
    var sE = slider("outage ≤", 1, 5, 1, E, "outage probability that is tolerated");
    var tg = el("span", "cw-toggle"), btns = [];
    ["Independent fading", "Line of sight"].forEach(function (name, i) {
      var b = el("button", null, name); b.type = "button";
      b.addEventListener("click", function () { los = i === 1; draw(); });
      tg.appendChild(b); btns.push(b);
    });
    ctl.appendChild(tg);
    box.appendChild(ctl);

    var fig = el("div", "cw-figure");
    var W, H, x0, x1, y0, y1, narrow = null;
    var s = svg("svg", { role: "img", "aria-label": "outage probability against the signal-to-noise ratio, for one to four receive antennas" });
    fig.appendChild(s); box.appendChild(fig);
    var read = el("p", "cw-readout"); box.appendChild(read);
    var stats = el("dl", "cw-stats"); box.appendChild(stats);
    box.appendChild(el("p", "cw-note", "Rayleigh fading with average gain 1 per antenna, and &Vert;<b>h</b>&Vert;&sup2; = <i>n</i><sub>r</sub>&thinsp;|<i>a</i>|&sup2; in line of sight. Both axes are logarithmic: a straight line of slope &minus;<i>D</i> is a diversity gain <i>D</i>."));
    root.appendChild(box);

    function draw() {
      var nw = (fig.clientWidth || 600) < 480;
      if (nw !== narrow) {
        narrow = nw;
        // narrow: one unit of the drawing is one pixel, so the labels keep their size
        if (narrow) { W = Math.max(250, Math.round(fig.clientWidth || 300)); H = 316; x0 = 38; x1 = W - 8; y0 = 274; y1 = 50; }
        else { W = 600; H = 340; x0 = 58; x1 = 588; y0 = 292; y1 = 36; }
        s.setAttribute("viewBox", "0 0 " + W + " " + H);
      }
      function X(db) { return x0 + (db - XMIN) / (XMAX - XMIN) * (x1 - x0); }
      function Y(p) { var e = -Math.log(p) / Math.LN10; return y1 + Math.min(Math.max(e, 0), EMIN) / EMIN * (y0 - y1); }
      while (s.firstChild) s.removeChild(s.firstChild);
      var g = Math.pow(2, R) - 1, eps = Math.pow(10, -E), n, k;

      // grid and axes
      for (k = 0; k <= EMIN; k++) {
        var yy = y1 + k / EMIN * (y0 - y1);
        svg("line", { x1: x0, x2: x1, y1: yy, y2: yy, "class": "grid" }, s);
        var tl = text(s, x0 - 6, yy + 4, k === 0 ? "1" : "10", "tick", "end");
        if (k > 0) { var sp = svg("tspan", { dy: -4, "font-size": 8.5 }, tl); sp.textContent = "−" + k; }
      }
      for (var db = XMIN; db <= XMAX; db += 10) {
        svg("line", { x1: X(db), x2: X(db), y1: y0, y2: y0 + 4, "class": "ax" }, s);
        text(s, X(db), y0 + 17, String(db), "tick");
      }
      svg("line", { x1: x0, x2: x0, y1: y0, y2: y1, "class": "ax" }, s);
      svg("line", { x1: x0, x2: x1, y1: y0, y2: y0, "class": "ax" }, s);
      text(s, x1, y0 + 33, "SNR (dB)", "tick", "end");
      text(s, narrow ? 0 : x0 - 50, narrow ? y1 - 36 : y1 - 18, "outage probability", "tick", "start");

      // the target
      svg("line", { x1: x0, x2: x1, y1: Y(eps), y2: Y(eps), "class": "ou-target" }, s);
      text(s, x1 - 2, Y(eps) - 5, "target " + pct(E), "tick ou-target-t", "end");

      // the curves, and the point where each one meets the target
      var need = [];
      for (n = 1; n <= NMAX; n++) {
        var d = "", pen = false;
        for (var i = 0; i <= 200; i++) {
          var x = XMIN + i / 200 * (XMAX - XMIN);
          var p = pout(n, g / Math.pow(10, x / 10), los);
          if (p < Math.pow(10, -EMIN)) {
            if (pen) {                                   // end the curve on the bottom edge
              var xb = 10 * Math.log(g / tFor(n, Math.pow(10, -EMIN), los)) / Math.LN10;
              d += "L" + X(xb).toFixed(1) + " " + y0.toFixed(1);
            }
            break;
          }
          d += (pen ? "L" : "M") + X(x).toFixed(1) + " " + Y(p).toFixed(1);
          pen = true;
        }
        svg("path", { d: d, "class": "ou-curve ou-s" + n }, s);
        var snr = 10 * Math.log(g / tFor(n, eps, los)) / Math.LN10;
        need.push(snr);
        if (snr >= XMIN && snr <= XMAX) svg("circle", { cx: X(snr), cy: Y(eps), r: 3.6, "class": "ou-dot ou-f" + n }, s);
      }

      // legend, above the plot on the right
      var lx = x1;
      for (n = NMAX; n >= 1; n--) {
        var lab = text(s, lx, y1 - 18, n === 1 ? "1 antenna" : String(n), "tick ou-t" + n, "end");
        var lw = lab.getComputedTextLength ? lab.getComputedTextLength() : 0;
        if (!(lw > 0)) lw = n === 1 ? 62 : 8;
        svg("line", { x1: lx - lw - 24, x2: lx - lw - 4, y1: y1 - 22, y2: y1 - 22, "class": "ou-curve ou-s" + n }, s);
        lx -= lw + 36;
      }

      sR.val.textContent = num(R, 1) + " bits/s/Hz";
      sE.val.textContent = pct(E);
      btns.forEach(function (b, i) { b.setAttribute("aria-pressed", (i === 1) === los ? "true" : "false"); });
      var r = "At <b><i>R</i> = " + num(R, 1) + "</b> bits/s/Hz with an outage of at most <b>" + pct(E) + "</b>, one antenna needs " + num(need[0]) + " dB. ";
      if (los) {
        r += "In line of sight the antennas fade together: " + NMAX + " antennas save " + num(need[0] - need[NMAX - 1]) + " dB, the power gain 10&thinsp;log<sub>10</sub>&thinsp;" + NMAX + ", whatever the target. The slope stays &minus;1: ten times fewer outages still cost 10 dB.";
      } else {
        r += "With independent fading, two antennas save " + num(need[0] - need[1]) + " dB and " + NMAX + " antennas " + num(need[0] - need[NMAX - 1]) + " dB. The slope is &minus;<i>n</i><sub>r</sub>: with " + NMAX + " antennas, ten times fewer outages cost 2.5 dB.";
      }
      read.innerHTML = r;
      var h = "";
      for (n = 1; n <= NMAX; n++) h += "<div><dt><span class=\"ou-chip ou-b" + n + "\"></span>" + n + (n === 1 ? " antenna" : " antennas") + "</dt><dd>" + num(need[n - 1]) + " dB</dd></div>";
      stats.innerHTML = h;
    }
    sR.input.addEventListener("input", function () { R = parseFloat(sR.input.value); draw(); });
    sE.input.addEventListener("input", function () { E = parseInt(sE.input.value, 10); draw(); });
    draw();
    if (window.ResizeObserver) new ResizeObserver(function () { var w = fig.clientWidth || 600; if ((w < 480) !== narrow || (narrow && Math.abs(w - W) > 8)) { narrow = null; draw(); } }).observe(fig);
  }

  function init() { document.querySelectorAll('[data-widget="' + NAME + '"]').forEach(build); }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init); else init();
})();
