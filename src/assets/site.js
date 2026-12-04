/* Wireless Communications: course website scripts (same design as the Communication Theory and
   Elements of Information Theory sites). 1. the bit field in the background, 2. the fading link
   and the bit strip on the home page, 3. the quizzes. No libraries. */
(function () {
  "use strict";

  var reduceMotion = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  function storageGet(key) {
    try { return window.localStorage.getItem(key); } catch (e) { return null; }
  }
  function storageSet(key, value) {
    try { window.localStorage.setItem(key, value); } catch (e) { /* storage blocked */ }
  }
  function storageRemove(key) {
    try { window.localStorage.removeItem(key); } catch (e) { /* storage blocked */ }
  }

  /* ------------------------------------------------------------------
     1. Background: i.i.d. Bernoulli(p) bits, p = 1/2 at the top of the
        page falling to 0 at the bottom. Ones are drawn as "1", zeros as
        dots, so the field calms down as its entropy drops.
     ------------------------------------------------------------------ */
  function bitField() {
    var canvas = document.getElementById("bitfield");
    if (!canvas || !canvas.getContext) return;
    var ctx = canvas.getContext("2d");
    var CW = 14, CH = 18, FADE = 36;
    var dpr = 1, W = 0, H = 0, docH = 1, quiet = [], color = "", queued = false;
    var sprite = null;

    function hash(x, y) {
      var h = Math.imul(x + 0x9e37, 0x85ebca6b) ^ Math.imul(y + 0x7f4a, 0xc2b2ae35);
      h ^= h >>> 15; h = Math.imul(h, 0x2c1b3c6d);
      h ^= h >>> 12; h = Math.imul(h, 0x297a2d39);
      h ^= h >>> 15;
      return (h >>> 0) / 4294967296;
    }

    function makeSprite() {
      color = getComputedStyle(document.documentElement).getPropertyValue("--bits").trim() || "rgba(0,0,0,.15)";
      sprite = document.createElement("canvas");
      sprite.width = Math.ceil(CW * dpr);
      sprite.height = Math.ceil(CH * dpr);
      var s = sprite.getContext("2d");
      s.scale(dpr, dpr);
      s.fillStyle = color;
      s.font = "400 11px 'Space Mono', ui-monospace, Menlo, Consolas, monospace";
      s.textAlign = "center";
      s.textBaseline = "middle";
      s.fillText("1", CW / 2, CH / 2 + 0.5);
    }

    function measure() {
      dpr = Math.min(window.devicePixelRatio || 1, 2);
      W = window.innerWidth;
      H = window.innerHeight;
      canvas.width = Math.round(W * dpr);
      canvas.height = Math.round(H * dpr);
      docH = Math.max(document.documentElement.scrollHeight, H);
      quiet = [];
      var sy = window.scrollY || window.pageYOffset || 0;
      var sx = window.scrollX || window.pageXOffset || 0;
      var els = document.querySelectorAll("[data-quiet], .sheet, .lecture-box, .h2-widget, .channel, .preview-banner");
      for (var i = 0; i < els.length; i++) {
        var r = els[i].getBoundingClientRect();
        if (r.width === 0 || r.height === 0) continue;
        quiet.push({ x0: r.left + sx, y0: r.top + sy, x1: r.right + sx, y1: r.bottom + sy });
      }
      makeSprite();
    }

    function draw() {
      queued = false;
      var sy = window.scrollY || window.pageYOffset || 0;
      ctx.setTransform(1, 0, 0, 1, 0, 0);
      ctx.clearRect(0, 0, canvas.width, canvas.height);
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      ctx.fillStyle = color;
      var row0 = Math.floor(sy / CH), row1 = Math.ceil((sy + H) / CH);
      var cols = Math.ceil(W / CW);
      var span = Math.max(docH - H * 0.35, 1);
      for (var row = row0; row <= row1; row++) {
        var yDoc = row * CH;
        var t = Math.min(Math.max(yDoc / span, 0), 1);
        var p = 0.5 * Math.pow(1 - t, 1.5);
        var yv = yDoc - sy;
        // quiet rectangles that touch this row
        var near = [];
        for (var k = 0; k < quiet.length; k++) {
          var q = quiet[k];
          if (yDoc + CH > q.y0 - FADE && yDoc < q.y1 + FADE) near.push(q);
        }
        for (var col = 0; col < cols; col++) {
          var xDoc = col * CW;
          var alpha = 1;
          for (var m = 0; m < near.length; m++) {
            var r = near[m];
            var cx = xDoc + CW / 2, cy = yDoc + CH / 2;
            var dx = Math.max(r.x0 - cx, 0, cx - r.x1);
            var dy = Math.max(r.y0 - cy, 0, cy - r.y1);
            var d = Math.sqrt(dx * dx + dy * dy);
            if (d <= 2) { alpha = 0; break; }
            if (d < FADE) alpha = Math.min(alpha, d / FADE);
          }
          if (alpha <= 0.02) continue;
          ctx.globalAlpha = alpha;
          if (hash(col, row) < p) {
            ctx.drawImage(sprite, xDoc, yv, CW, CH);
          } else {
            ctx.globalAlpha = alpha * 0.75;
            ctx.fillRect(xDoc + CW / 2 - 0.75, yv + CH / 2 - 0.75, 1.5, 1.5);
          }
        }
      }
      ctx.globalAlpha = 1;
    }

    function schedule() {
      if (!queued) {
        queued = true;
        window.requestAnimationFrame(draw);
      }
    }
    function remeasure() { measure(); schedule(); }

    remeasure();
    window.addEventListener("scroll", schedule, { passive: true });
    window.addEventListener("resize", remeasure);
    window.addEventListener("load", remeasure);
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(remeasure);
    if (window.ResizeObserver) new ResizeObserver(remeasure).observe(document.body);
    if (window.matchMedia) {
      var mq = window.matchMedia("(prefers-color-scheme: dark)");
      if (mq.addEventListener) mq.addEventListener("change", remeasure);
      else if (mq.addListener) mq.addListener(remeasure);
    }
    if (window.MutationObserver) {
      new MutationObserver(remeasure).observe(document.documentElement, { attributes: true, attributeFilter: ["data-theme", "class"] });
    }
  }

  /* ------------------------------------------------------------------
     2. Home page: a Rayleigh fading link with 1 to 8 receive antennas, and
        the course title sent as bits through it (QPSK, hard decisions).
        The curve is the received SNR after maximum-ratio combining during
        one pass over the title; errors come in bursts in the deep fades.
     ------------------------------------------------------------------ */
  function qfun(x) {
    // Q(x) = P(N(0,1) > x)
    if (x < 0) return 1 - qfun(-x);
    var t = 1 / (1 + 0.5 * x / Math.SQRT2);
    var z = x / Math.SQRT2;
    var r = t * Math.exp(-z * z - 1.26551223 + t * (1.00002368 + t * (0.37409196 + t * (0.09678418 +
      t * (-0.18628806 + t * (0.27886807 + t * (-1.13520398 + t * (1.48851587 + t * (-0.82215223 + t * 0.17087277)))))))));
    return r / 2;
  }
  // P(|h_1|^2 + ... + |h_N|^2 < x) for i.i.d. CN(0,1) gains: a Gamma(N, 1) distribution function
  function gammaCdf(N, x) {
    var term = 1, sum = 1;
    for (var k = 1; k < N; k++) { term *= x / k; sum += term; }
    return 1 - Math.exp(-x) * sum;
  }
  function gammaInv(N, p) {
    var lo = 0, hi = 60;
    for (var i = 0; i < 60; i++) { var mid = (lo + hi) / 2; if (gammaCdf(N, mid) < p) lo = mid; else hi = mid; }
    return (lo + hi) / 2;
  }
  // Mean bit error probability of QPSK with N-branch combining on Rayleigh fading: E Q(sqrt(snr * |h|^2))
  function berRayleigh(N, snr) {
    var g = snr / 2, mu = Math.sqrt(g / (1 + g));
    var a = (1 - mu) / 2, b = (1 + mu) / 2, sum = 0, c = 1, bk = 1;
    for (var k = 0; k < N; k++) {
      if (k > 0) { c = c * (N - 1 + k) / k; bk *= b; }
      sum += c * bk;
    }
    return Math.pow(a, N) * sum;
  }
  function fmtP(p) { return p < 1e-4 ? (p < 1e-12 ? "< 1e-12" : p.toExponential(1)) : p.toFixed(4); }

  function fadingWidget() {
    var box = document.querySelector("[data-fading]");
    var band = document.querySelector("[data-channel]");
    if (!box || !band) return;
    var svg = box.querySelector("svg");
    var inAnt = box.querySelector("[data-in=ant]"), inSnr = box.querySelector("[data-in=snr]");
    function out(name) { return box.querySelector("[data-out=" + name + "]"); }
    var oAnt = out("ant"), oSnr = out("snr"), oDeep = out("deep"), oBer = out("ber"), oCout = out("cout"), oCaw = out("cawgn");
    var bits = band.getAttribute("data-bits") || "", n = bits.length;
    if (!n) return;
    var NS = "http://www.w3.org/2000/svg";
    var W = 340, H = 214, X0 = 34, X1 = 334, Y0 = 186, Y1 = 10, DBMIN = -10, DBMAX = 32;
    var TH = 5.41;                       // QPSK: Q(sqrt(TH)) = 0.01, that is 7.3 dB
    var NA = 8, M = 14, FD = 1.7 / n;    // 8 antennas, 14 paths each, about 1.7 Doppler cycles per pass
    function el(tag, attrs, text) {
      var e = document.createElementNS(NS, tag);
      for (var k in attrs) e.setAttribute(k, attrs[k]);
      if (text != null) e.textContent = text;
      svg.appendChild(e);
      return e;
    }
    function X(i) { return X0 + (X1 - X0) * i / (n - 1); }
    function Y(db) { return Y0 - (Y0 - Y1) * (Math.max(DBMIN, Math.min(DBMAX, db)) - DBMIN) / (DBMAX - DBMIN); }
    var thDb = 10 * Math.log(TH) / Math.LN10;
    el("rect", { "class": "fade-zone", x: X0, y: Y(thDb), width: X1 - X0, height: Y0 - Y(thDb) });
    [0, 10, 20, 30].forEach(function (db) {
      el("line", { "class": "grid", x1: X0, x2: X1, y1: Y(db), y2: Y(db) });
      el("text", { "class": "tick-label", x: X0 - 5, y: Y(db) + 3.5, "text-anchor": "end" }, String(db));
    });
    el("line", { "class": "axis", x1: X0, x2: X1, y1: Y0, y2: Y0 });
    el("line", { "class": "axis", x1: X0, x2: X0, y1: Y0, y2: Y1 });
    el("line", { "class": "guide", x1: X0, x2: X1, y1: Y(thDb), y2: Y(thDb) });
    el("text", { "class": "axis-label", x: X0 + 4, y: Y1 + 4 }, "received SNR (dB)");
    el("text", { "class": "axis-label", x: X1, y: H - 6, "text-anchor": "end" }, "time: one pass over the title →");
    var path = el("path", { "class": "fade-curve" });
    var marks = el("g", {});
    var cursor = el("line", { "class": "fade-cursor", y1: Y0, y2: Y1 });

    // one fading process per antenna: a sum of M paths with random Doppler shifts and phases
    var osc = [];
    for (var k = 0; k < NA; k++) {
      var o = [];
      for (var m = 0; m < M; m++) o.push([2 * Math.PI * FD * Math.cos(2 * Math.PI * Math.random()), 2 * Math.PI * Math.random()]);
      osc.push(o);
    }
    function power(k, t) {
      var re = 0, im = 0, o = osc[k];
      for (var m = 0; m < M; m++) { var a = o[m][0] * t + o[m][1]; re += Math.cos(a); im += Math.sin(a); }
      return (re * re + im * im) / M;
    }
    var gains = [], N = 1, snr = 10, pass = 0;
    function newPass(p) {
      pass = p;
      gains = [];
      for (var k = 0; k < NA; k++) {
        var g = new Float64Array(n);
        for (var i = 0; i < n; i++) g[i] = power(k, p * n + i);
        gains.push(g);
      }
      marks.textContent = "";
      drawCurve();
    }
    function total(i) { var s = 0; for (var k = 0; k < N; k++) s += gains[k][i]; return s; }
    function drawCurve() {
      var d = "";
      for (var i = 0; i < n; i++) d += (i ? "L" : "M") + X(i).toFixed(1) + " " + Y(10 * Math.log(snr * total(i) + 1e-9) / Math.LN10).toFixed(1);
      path.setAttribute("d", d);
    }
    function pBit(i) { return qfun(Math.sqrt(snr * total(i))); }
    function mark(i) {
      var c = document.createElementNS(NS, "circle");
      c.setAttribute("class", "fade-err"); c.setAttribute("r", "2.6");
      c.setAttribute("cx", X(i).toFixed(1)); c.setAttribute("cy", Y(10 * Math.log(snr * total(i) + 1e-9) / Math.LN10).toFixed(1));
      marks.appendChild(c);
    }
    function readout() {
      N = +inAnt.value; var db = +inSnr.value; snr = Math.pow(10, db / 10);
      oAnt.textContent = String(N); oSnr.textContent = db.toFixed(1);
      oDeep.textContent = (100 * gammaCdf(N, TH / snr)).toFixed(gammaCdf(N, TH / snr) < 0.01 ? 2 : 0) + " %";
      oBer.textContent = fmtP(berRayleigh(N, snr));
      oCout.textContent = (Math.log(1 + snr * gammaInv(N, 0.01)) / Math.LN2).toFixed(2);
      oCaw.textContent = (Math.log(1 + snr * N) / Math.LN2).toFixed(2);
    }
    readout();
    newPass(0);
    var channel = makeChannel(band, pBit, {
      pass: function (p) { newPass(p); },
      bit: function (i, flipped) { cursor.setAttribute("x1", X(i).toFixed(1)); cursor.setAttribute("x2", X(i).toFixed(1)); if (flipped) mark(i); }
    });
    function changed() {
      readout();
      marks.textContent = "";
      drawCurve();
      if (channel) channel.reset();
    }
    inAnt.addEventListener("input", changed);
    inSnr.addEventListener("input", changed);
  }

  // The bit strip: bit i is flipped with probability getP(i). hooks.pass(p) is called before pass p over
  // the title, hooks.bit(i, flipped) after each bit.
  function makeChannel(band, getP, hooks) {
    var bits = band.getAttribute("data-bits") || "";
    var rowX = band.querySelector("[data-row=x]");
    var rowY = band.querySelector("[data-row=y]");
    var meter = band.querySelector("[data-out=phat]");
    var n = bits.length;
    if (!n || !rowX || !rowY) return null;
    var spansX = [], spansY = [];
    rowX.textContent = ""; rowY.textContent = "";
    for (var i = 0; i < n; i++) {
      var a = document.createElement("span"); a.textContent = bits[i]; rowX.appendChild(a); spansX.push(a);
      var b = document.createElement("span"); b.textContent = bits[i]; rowY.appendChild(b); spansY.push(b);
    }
    var sent = 0, flipped = 0, pos = 0, pass = 0, timer = null, visible = true;
    var STEP = 34, PAUSE = 1400;

    function showMeter() {
      meter.textContent = sent ? "p̂ = " + (flipped / sent).toFixed(3) + " over " + sent.toLocaleString("en") + " bits" : "p̂ = –";
    }
    function sendBit(i, quiet) {
      var z = Math.random() < getP(i);
      var y = z ? (bits[i] === "1" ? "0" : "1") : bits[i];
      var s = spansY[i];
      s.textContent = y;
      s.className = z ? "flip" : "";
      sent += 1; if (z) flipped += 1;
      if (hooks && hooks.bit && !quiet) hooks.bit(i, z);
      return z;
    }
    function sampleAll() {
      for (var i = 0; i < n; i++) sendBit(i, false);
      showMeter();
    }
    function tick() {
      timer = null;
      if (!visible || document.hidden) return;
      if (pos > 0) spansX[pos - 1].className = "";
      if (pos === 0) {
        if (pass > 0 && hooks && hooks.pass) hooks.pass(pass);
        for (var k = 0; k < n; k++) if (spansY[k].className !== "flip") spansY[k].className = "pending"; else spansY[k].className = "flip pending";
      }
      if (pos < n) {
        sendBit(pos, false);
        spansX[pos].className = "head";
        pos += 1;
        showMeter();
        timer = window.setTimeout(tick, STEP);
      } else {
        pos = 0; pass += 1;
        timer = window.setTimeout(tick, PAUSE);
      }
    }
    function start() { if (!reduceMotion && timer === null) timer = window.setTimeout(tick, 400); }
    function stop() { if (timer !== null) { window.clearTimeout(timer); timer = null; } }

    if ("IntersectionObserver" in window) {
      new IntersectionObserver(function (entries) {
        visible = entries[0].isIntersecting;
        if (visible) start(); else stop();
      }).observe(band);
    }
    document.addEventListener("visibilitychange", function () { if (document.hidden) stop(); else if (visible) start(); });

    sampleAll();
    start();
    return {
      // the sliders moved: the same fades with the new setting, counted from zero
      reset: function () {
        sent = 0; flipped = 0;
        if (pos > 0) spansX[pos - 1].className = "";
        pos = 0;
        sampleAll();
      }
    };
  }

  /* ------------------------------------------------------------------
     3. Quizzes. Each question carries hashes of its correct letters
        (FNV-1a of key + ":" + letter), so the page source does not show
        the answers at a glance. Answers are kept in localStorage only.
     ------------------------------------------------------------------ */
  function fnv1a(text) {
    var bytes = window.TextEncoder ? new TextEncoder().encode(text) : unescape(encodeURIComponent(text)).split("").map(function (c) { return c.charCodeAt(0); });
    var h = 0x811c9dc5;
    for (var i = 0; i < bytes.length; i++) {
      h ^= bytes[i];
      h = Math.imul(h, 0x01000193) >>> 0;
    }
    var s = (h >>> 0).toString(16);
    return "00000000".slice(s.length) + s;
  }

  function quizzes() {
    var lists = document.querySelectorAll("ol.quiz");
    for (var i = 0; i < lists.length; i++) setupQuiz(lists[i]);
  }

  function setupQuiz(list) {
    var block = list.closest(".block") || document;
    var page = list.getAttribute("data-quiz") || "quiz";
    var qs = Array.prototype.slice.call(list.querySelectorAll("li.q"));
    var bitsBox = block.querySelector("[data-score-bits]");
    var text = block.querySelector("[data-score-text]");
    var reset = block.querySelector("[data-reset]");
    var cells = [];

    qs.forEach(function (q, idx) {
      var key = q.getAttribute("data-key");
      var checks = (q.getAttribute("data-check") || "").split(",");
      var opts = Array.prototype.slice.call(q.querySelectorAll(".opt"));
      q._state = null;
      q._right = opts.filter(function (o) { return checks.indexOf(fnv1a(key + ":" + o.getAttribute("data-letter"))) >= 0; })
                     .map(function (o) { return o.getAttribute("data-letter"); });
      q._bits = Math.log2(Math.max(opts.length, 2));
      opts.forEach(function (o) {
        o.addEventListener("click", function () {
          if (q._state) return;
          answer(q, o.getAttribute("data-letter"), true);
        });
      });
      if (bitsBox) {
        var a = document.createElement("a");
        a.href = "#" + q.id;
        a.className = "sb";
        a.textContent = "·";
        a.title = "Question " + (idx + 1) + ": not answered";
        bitsBox.appendChild(a);
        cells.push(a);
      }
      var saved = storageGet("wc-quiz:" + page + ":" + key);
      if (saved && opts.some(function (o) { return o.getAttribute("data-letter") === saved; })) answer(q, saved, false);
    });

    function answer(q, letter, save) {
      var good = q._right.indexOf(letter) >= 0;
      q._state = good ? "good" : "bad";
      q.classList.add("answered");
      var opts = q.querySelectorAll(".opt");
      for (var j = 0; j < opts.length; j++) {
        var o = opts[j], l = o.getAttribute("data-letter");
        o.disabled = true;
        if (q._right.indexOf(l) >= 0) o.classList.add("is-key");
        if (l === letter) {
          o.classList.add("is-chosen");
          if (!good) o.classList.add("is-wrong");
          o.setAttribute("aria-pressed", "true");
        }
      }
      var fb = q.querySelector(".q-feedback");
      if (fb) {
        fb.className = "q-feedback " + q._state;
        var keyText = q._right.join(" or ");
        fb.textContent = good ? "Correct." : (q._right.length ? "Not quite. The answer is " + keyText + "." : "Not quite.");
      }
      if (save) storageSet("wc-quiz:" + page + ":" + q.getAttribute("data-key"), letter);
      update();
    }

    function clear(q) {
      q._state = null;
      q.classList.remove("answered");
      var opts = q.querySelectorAll(".opt");
      for (var j = 0; j < opts.length; j++) {
        opts[j].disabled = false;
        opts[j].classList.remove("is-key", "is-chosen", "is-wrong");
        opts[j].removeAttribute("aria-pressed");
      }
      var fb = q.querySelector(".q-feedback");
      if (fb) { fb.className = "q-feedback"; fb.textContent = ""; }
    }

    function update() {
      var answered = 0, right = 0, bits = 0, total = 0;
      qs.forEach(function (q, idx) {
        total += q._bits;
        var c = cells[idx];
        if (q._state) answered += 1;
        if (q._state === "good") { right += 1; bits += q._bits; }
        if (c) {
          c.className = "sb" + (q._state === "good" ? " sb-1" : q._state === "bad" ? " sb-0" : "");
          c.textContent = q._state === "good" ? "1" : q._state === "bad" ? "0" : "·";
          c.title = "Question " + (idx + 1) + ": " + (q._state === "good" ? "correct" : q._state === "bad" ? "wrong" : "not answered");
        }
      });
      if (text) {
        var s = "<b>" + answered + "</b> of " + qs.length + " answered";
        if (answered) s += " · <b>" + right + "</b> correct";
        s += " · <b>" + fmtBits(bits) + "</b> of " + fmtBits(total) + " bits recovered";
        text.innerHTML = s;
        text.title = "A question with k options hides log₂ k bits; a correct answer recovers them.";
      }
      if (reset) reset.disabled = answered === 0;
    }

    function fmtBits(b) {
      return Math.abs(b - Math.round(b)) < 1e-9 ? String(Math.round(b)) : b.toFixed(1);
    }

    if (reset) {
      reset.addEventListener("click", function () {
        qs.forEach(function (q) {
          storageRemove("wc-quiz:" + page + ":" + q.getAttribute("data-key"));
          clear(q);
        });
        update();
      });
    }
    update();
  }

  /* ------------------------------------------------------------------
     4. Inline formulas wider than the column (on phones) get their own
        horizontal scroll instead of widening the page.
     ------------------------------------------------------------------ */
  function wideMath() {
    function blockOf(el) {
      var b = el.parentElement;
      while (b && b !== document.body && getComputedStyle(b).display.indexOf("inline") === 0) b = b.parentElement;
      return b || document.body;
    }
    function mark() {
      var els = document.querySelectorAll("mjx-container:not([display='true'])");
      var i;
      for (i = 0; i < els.length; i++) els[i].classList.remove("wide-inline");
      for (i = 0; i < els.length; i++) {
        var b = blockOf(els[i]);
        if (els[i].getBoundingClientRect().width > b.clientWidth + 1) els[i].classList.add("wide-inline");
      }
    }
    var tries = 0;
    function wait() {
      if (window.MathJax && window.MathJax.startup && window.MathJax.startup.promise) {
        window.MathJax.startup.promise.then(function () {
          mark();
          var t = null;
          window.addEventListener("resize", function () {
            if (t) window.clearTimeout(t);
            t = window.setTimeout(mark, 200);
          });
        });
      } else if (document.getElementById("MathJax-script") && tries++ < 100) {
        window.setTimeout(wait, 150);
      }
    }
    wait();
  }

  // Solutions shut until the end of the session (build.py, "solutions_after" in course.json):
  // their text is base64 in data-enc and is put in place once the time has passed.
  var solutionsForced = false;
  function openSolutions() {
    var shut = document.querySelectorAll("details.solution.locked");
    var waiting = false;
    for (var i = 0; i < shut.length; i++) {
      var d = shut[i];
      if (!solutionsForced && !(Date.now() >= Date.parse(d.getAttribute("data-after")))) { waiting = true; continue; }
      var body = d.querySelector(".solution-body");
      var bin = window.atob(body.getAttribute("data-enc"));
      var bytes = new Uint8Array(bin.length);
      for (var j = 0; j < bin.length; j++) bytes[j] = bin.charCodeAt(j);
      body.innerHTML = new TextDecoder().decode(bytes);
      body.removeAttribute("data-enc");
      d.classList.remove("locked");
      var when = d.querySelector(".sol-when");
      if (when) when.parentNode.removeChild(when);
      if (window.MathJax && window.MathJax.startup && window.MathJax.startup.promise) {
        (function (el) {
          window.MathJax.startup.promise.then(function () { return window.MathJax.typesetPromise([el]); });
        })(body);
      }
    }
    if (waiting) window.setTimeout(openSolutions, 60000);
  }
  document.addEventListener("click", function (ev) {
    var t = ev.target;
    if (t && t.closest && t.closest("details.solution.locked > summary")) ev.preventDefault();
  });
  window.courseOpenSolutions = function () { solutionsForced = true; openSolutions(); };
  openSolutions();

  // Home page: a session whose page opens at a set time ("opens_at" in course.json) is listed twice,
  // as upcoming (data-hide-from) and as online (hidden, data-show-from); swap them at that time.
  function timedEntries() {
    var now = Date.now(), waiting = false, i, e;
    var show = document.querySelectorAll("[data-show-from]");
    for (i = 0; i < show.length; i++) {
      e = show[i];
      if (now >= Date.parse(e.getAttribute("data-show-from"))) { e.hidden = false; e.removeAttribute("data-show-from"); }
      else waiting = true;
    }
    var hide = document.querySelectorAll("[data-hide-from]");
    for (i = 0; i < hide.length; i++) {
      e = hide[i];
      if (now >= Date.parse(e.getAttribute("data-hide-from"))) e.parentNode.removeChild(e);
      else waiting = true;
    }
    if (waiting) window.setTimeout(timedEntries, 20000);
  }
  timedEntries();

  function init() {
    bitField();
    fadingWidget();
    quizzes();
    wideMath();
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})();
