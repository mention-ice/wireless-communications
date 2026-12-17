/* Lecture 3 and TP2: a space-time codeword in motion, on a 2 x 2 channel and over two channel uses.
   The codeword X (one row per transmit antenna, one column per channel use) is sent column by
   column: tokens leave the transmit antennas, cross the four gains and add up at the receive
   antennas, and the received matrix Y fills in. Five schemes: V-BLAST, the same symbol from both
   antennas, repetition, Alamouti, Golden. A symbol can be followed through X, the channel and Y.
   The widget shows the system, not the conclusions (symbol rate, diversity): those are for the reader.
   Draws into every [data-widget="w3-spacetime"]. Optional argument: scheme=vblast|same|rep|ala|gold.
   No libraries. */
(function () {
  "use strict";
  var NAME = "w3-spacetime", SVGNS = "http://www.w3.org/2000/svg";
  var T_ENC = 1500, T_USE = 3300, T_GO = 300, T_FLY = 1800;   // ms: codeword shown; one channel use; start and length of the flight
  var WIDE = { h: 194, y: [68, 152] }, NARROW = { h: 150, y: [38, 122] };   // scene height and heights of the two antennas; wide: the middles of the rows of X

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

  // ---- the entries of a codeword -------------------------------------------------------------
  function sHTML(k, conj) { return '<span class="st-s st-c' + k + '"><i>s</i><sub>' + k + "</sub>" + (conj ? "<sup>*</sup>" : "") + "</span>"; }
  function hHTML(i, j) { return '<span class="st-g"><i>h</i><sub>' + i + j + "</sub></span>"; }
  function bar(c) { return '<span class="st-bar">' + c + "</span>"; }
  function sym(k, neg, conj) { return { neg: !!neg, html: sHTML(k, conj), syms: [k] }; }
  // a(s_k + s_l phi), as on the Golden code slide of Lecture 3
  function mix(pre, k, l, phi) { return { neg: false, html: pre + "(" + sHTML(k) + "&thinsp;+&thinsp;" + sHTML(l) + phi + ")", syms: [k, l] }; }
  var AL = "<i>&alpha;</i>", PH = "<i>&phi;</i>";

  // X[j][t]: what transmit antenna j + 1 sends at time t + 1 (null: silent). say: one sentence per step.
  var SCHEMES = [
    { id: "vblast", name: "V-BLAST", n: 4,
      X: [[sym(1), sym(3)], [sym(2), sym(4)]],
      say: ["<b>Spatial multiplexing (V-BLAST).</b> Each antenna sends its own symbol, and each column of <b>X</b> is a codeword of its own.",
            "<b>Time 1.</b> Antenna 1 sends " + sHTML(1) + " and antenna 2 sends " + sHTML(2) + ". Each receive antenna gets the two together, each symbol with its own gain.",
            "<b>Time 2.</b> Two new symbols, " + sHTML(3) + " and " + sHTML(4) + ". Nothing is sent twice.",
            "<b>Four symbols in two channel uses.</b> At each time the receiver has two numbers to find two symbols."] },
    { id: "same", name: "Same symbol", n: 2,
      X: [[sym(1), sym(2)], [sym(1), sym(2)]],
      say: ["<b>The first idea of Lecture&nbsp;3.</b> The two antennas send the same symbol at the same time.",
            "<b>Time 1.</b> Both antennas send " + sHTML(1) + ". At each receive antenna the two copies add up: it sees " + sHTML(1) + " through one gain, the sum of two.",
            "<b>Time 2.</b> The same with a new symbol, " + sHTML(2) + ".",
            "<b>Two symbols in two channel uses.</b> Each symbol has crossed the four gains, but the receiver only sees two sums of them."] },
    { id: "rep", name: "Repetition", n: 1,
      X: [[sym(1), null], [null, sym(1)]],
      say: ["<b>Repetition code.</b> One symbol, sent twice, from one antenna at a time.",
            "<b>Time 1.</b> Antenna 1 sends " + sHTML(1) + " and antenna 2 stays silent. Each receive antenna gets " + sHTML(1) + " through one gain.",
            "<b>Time 2.</b> Antenna 2 sends " + sHTML(1) + " again and antenna 1 stays silent. The same symbol arrives through the two other gains.",
            "<b>One symbol in two channel uses.</b> The receiver has four numbers for it, each with a different gain."] },
    { id: "ala", name: "Alamouti", n: 2,
      X: [[sym(1), sym(2, true, true)], [sym(2), sym(1, false, true)]],
      say: ["<b>Alamouti code.</b> Two symbols in two channel uses, each sent once from each antenna.",
            "<b>Time 1.</b> Antenna 1 sends " + sHTML(1) + " and antenna 2 sends " + sHTML(2) + ". Each receive antenna gets the two together.",
            "<b>Time 2.</b> The same two symbols, swapped between the antennas and conjugated: &minus;" + sHTML(2, true) + " from antenna 1, " + sHTML(1, true) + " from antenna 2.",
            "<b>Two symbols in two channel uses.</b> The receiver has four numbers, and each symbol is in all four, with four different gains."] },
    { id: "gold", name: "Golden", n: 4,
      X: [[mix(AL, 1, 2, PH), mix(AL, 3, 4, PH)], [mix("<i>j</i>" + bar(AL), 3, 4, bar(PH)), mix(bar(AL), 1, 2, bar(PH))]],
      say: ["<b>Golden code.</b> Four symbols in two channel uses. Each entry of <b>X</b> mixes two of them.",
            "<b>Time 1.</b> Antenna 1 sends a mix of " + sHTML(1) + " and " + sHTML(2) + ", antenna 2 a mix of " + sHTML(3) + " and " + sHTML(4) + ". The four symbols are on air together.",
            "<b>Time 2.</b> The two pairs swap antennas, with other weights. Every symbol has now left both antennas.",
            "<b>Four symbols in two channel uses.</b> The receiver has four numbers for four symbols, and each symbol is in all four."] }
  ];

  function has(entry, k) { return !!entry && entry.syms.indexOf(k) >= 0; }
  function ease(u) { return u < 0.5 ? 2 * u * u : 1 - 2 * (1 - u) * (1 - u); }

  function build(root) {
    var a = {};
    (root.getAttribute("data-args") || "").split(/\s+/).forEach(function (kv) { var m = kv.match(/^(\w+)=(.*)$/); if (m) a[m[1]] = m[2]; });
    var sc = SCHEMES[3];
    SCHEMES.forEach(function (s) { if (s.id === a.scheme) sc = s; });
    var still = !!(window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches);
    var phase = 0, tau = 0, playing = false, once = false, focus = 0, raf = 0, last = 0, started = false;
    var W = 0, SH = WIDE.h, Y_ANT = WIDE.y;

    root.innerHTML = "";
    var box = el("div", "cw st");
    box.appendChild(el("p", "cw-title", "Watch it: a codeword in space and time"));

    // controls: the scheme, play and step
    var ctl = el("div", "cw-controls");
    var tg = el("span", "cw-toggle"), sBtns = [];
    SCHEMES.forEach(function (s) {
      var b = el("button", null, s.name); b.type = "button";
      b.addEventListener("click", function () { started = true; sc = s; focus = 0; layout(); restart(true); });
      tg.appendChild(b); sBtns.push(b);
    });
    ctl.appendChild(tg);
    var bPlay = el("button", "cw-btn cw-primary st-play", "Play"); bPlay.type = "button";
    var bStep = el("button", "cw-btn", "Step"); bStep.type = "button";
    ctl.appendChild(bPlay); ctl.appendChild(bStep);
    box.appendChild(ctl);

    // follow a symbol
    var follow = el("div", "st-follow");
    box.appendChild(follow);

    // X, the scene, Y
    var stage = el("div", "st-stage");
    var xPanel = el("div", "st-panel st-xp");
    var xGrid = el("div", "st-grid st-x");
    xPanel.appendChild(xGrid);
    xPanel.appendChild(el("p", "st-cap", "<b>X</b>: one row per transmit antenna (space), one column per channel use (time)"));
    var fig = el("div", "cw-figure st-scene");
    var s = svg("svg", { role: "img", "aria-label": "two transmit antennas, two receive antennas and the four gains between them; the symbols of the current channel use travel from left to right" });
    fig.appendChild(s);
    var yPanel = el("div", "st-panel st-yp");
    var yGrid = el("div", "st-grid st-y");
    yPanel.appendChild(yGrid);
    yPanel.appendChild(el("p", "st-cap", "<b>Y</b>: one row per receive antenna, one column per channel use"));
    stage.appendChild(xPanel); stage.appendChild(fig); stage.appendChild(yPanel);
    box.appendChild(stage);

    var read = el("p", "cw-readout st-read"); read.setAttribute("aria-live", "polite"); box.appendChild(read);
    var stats = el("dl", "cw-stats"); box.appendChild(stats);
    var note = el("p", "cw-note"); box.appendChild(note);
    root.appendChild(box);

    var xCells, yCells, lines, flashes, tokLayer, tokens = [], fBtns = [];

    // ---- everything that depends on the scheme or on the width ---------------------------------
    function layout() {
      var j, t, i, k;
      var narrow = (box.clientWidth || 700) < 600;
      box.className = "cw st" + (narrow ? " st-narrow" : "");
      SH = narrow ? NARROW.h : WIDE.h; Y_ANT = narrow ? NARROW.y : WIDE.y;

      // "follow a symbol"
      follow.innerHTML = ""; fBtns = [];
      follow.appendChild(el("span", "st-follow-l", sc.n > 1 ? "Follow a symbol" : "Follow the symbol"));
      for (k = 1; k <= sc.n; k++) (function (k) {
        var b = el("button", "st-chip st-b" + k, "<i>s</i><sub>" + k + "</sub>"); b.type = "button";
        b.setAttribute("aria-label", "follow symbol s" + k);
        b.addEventListener("click", function () { focus = focus === k ? 0 : k; render(); });
        follow.appendChild(b); fBtns.push(b);
      })(k);

      // the codeword X
      xGrid.innerHTML = ""; xCells = [[], []];
      xGrid.appendChild(el("span", "st-hd"));
      xGrid.appendChild(el("span", "st-hd", "time 1")); xGrid.appendChild(el("span", "st-hd", "time 2"));
      for (j = 0; j < 2; j++) {
        xGrid.appendChild(el("span", "st-rh", "Tx&nbsp;" + (j + 1)));
        for (t = 0; t < 2; t++) {
          var e = sc.X[j][t];
          var c = el("span", "st-cell", e ? (e.neg ? "&minus;" : "") + e.html : '<span class="st-zero">0</span>');
          xGrid.appendChild(c); xCells[j].push(c);
        }
      }

      // the received matrix Y: y_i(t) = h_i1 x_1(t) + h_i2 x_2(t) + z
      yGrid.innerHTML = ""; yCells = [[], []];
      yGrid.appendChild(el("span", "st-hd"));
      yGrid.appendChild(el("span", "st-hd", "time 1")); yGrid.appendChild(el("span", "st-hd", "time 2"));
      for (i = 0; i < 2; i++) {
        yGrid.appendChild(el("span", "st-rh", "Rx&nbsp;" + (i + 1)));
        for (t = 0; t < 2; t++) {
          var h = "", first = true;
          for (j = 0; j < 2; j++) {
            var x = sc.X[j][t];
            if (!x) continue;
            h += '<span class="st-term" data-syms="' + x.syms.join(" ") + '">' + (first ? (x.neg ? "&minus;" : "") : (x.neg ? "&minus;&nbsp;" : "+&nbsp;")) + hHTML(i + 1, j + 1) + "&thinsp;" + x.html + "</span> ";
            first = false;
          }
          h += '<span class="st-term st-z">+&nbsp;<i>z</i></span>';
          var cy = el("span", "st-cell", '<span class="st-fill">' + h + "</span>");
          yGrid.appendChild(cy); yCells[i].push(cy);
        }
      }

      // the scene: one unit of the drawing is one pixel
      W = Math.max(240, Math.round(fig.clientWidth || 420));
      s.setAttribute("viewBox", "0 0 " + W + " " + SH);
      s.style.height = SH + "px";
      while (s.firstChild) s.removeChild(s.firstChild);
      var xT = 30, xR = W - 30, L = xR - xT - 26;
      lines = [[], []]; flashes = [];
      for (i = 0; i < 2; i++) for (j = 0; j < 2; j++)
        lines[i][j] = svg("line", { x1: xT + 13, y1: Y_ANT[j], x2: xR - 13, y2: Y_ANT[i], "class": "st-path" }, s);
      // the names of the gains: h_ij goes from transmit antenna j to receive antenna i
      function gain(x, y, i, j, anchor) {
        var tx = svg("text", { x: x, y: y, "class": "st-gl", "text-anchor": anchor || "middle" }, s);
        var it = svg("tspan", { "font-style": "italic" }, tx); it.textContent = "h";
        var sb = svg("tspan", { dy: 3, "font-size": 9 }, tx); sb.textContent = String(i) + String(j);
      }
      var dy = Y_ANT[1] - Y_ANT[0];
      gain(xT + 13 + 0.5 * L, Y_ANT[0] - 8, 1, 1);
      gain(xT + 13 + 0.5 * L, Y_ANT[1] + 17, 2, 2);
      gain(xT + 13 + 0.22 * L, Y_ANT[0] + 0.22 * dy + 16, 2, 1);
      gain(xT + 13 + 0.22 * L, Y_ANT[1] - 0.22 * dy - 8, 1, 2);
      function antenna(x, y, label) {
        svg("path", { d: "M" + x + " " + (y + 10) + "V" + (y - 2) + "M" + (x - 7) + " " + (y - 11) + "H" + (x + 7) + "L" + x + " " + (y - 2) + "Z", "class": "st-ant" }, s);
        var tx = svg("text", { x: x, y: y - 17, "class": "st-al", "text-anchor": "middle" }, s); tx.textContent = label;
      }
      for (j = 0; j < 2; j++) antenna(xT, Y_ANT[j], "Tx " + (j + 1));
      for (i = 0; i < 2; i++) {
        flashes[i] = svg("circle", { cx: xR, cy: Y_ANT[i] - 4, r: 13, "class": "st-flash" }, s);
        antenna(xR, Y_ANT[i], "Rx " + (i + 1));
      }
      tokLayer = svg("g", {}, s);
      tokens = []; tokT = -1;

      sBtns.forEach(function (b, n) { b.setAttribute("aria-pressed", SCHEMES[n] === sc ? "true" : "false"); });
      stats.innerHTML = "<div><dt>symbols sent</dt><dd>" + sc.n + "</dd></div><div><dt>channel uses</dt><dd>2</dd></div><div><dt>numbers received</dt><dd>4</dd></div>";
      note.innerHTML = "<i>h</i><sub><i>ij</i></sub> is the gain from transmit antenna <i>j</i> to receive antenna <i>i</i>, the same at both times, and <i>z</i> is the noise, new at each antenna and each time. The scalings that keep the transmit power equal to 1 are left out."
        + (sc.id === "gold" ? " " + AL + ", " + bar(AL) + ", " + PH + " and " + bar(PH) + " are the four fixed numbers of the Golden code (Lecture&nbsp;3)." : "")
        + (sc.id === "vblast" || sc.id === "same" ? " Here each column is decoded on its own." : "");
    }

    // ---- the tokens of one channel use ---------------------------------------------------------
    var tokT = -1;
    function makeTokens(t) {
      while (tokLayer.firstChild) tokLayer.removeChild(tokLayer.firstChild);
      tokens = []; tokT = t;
      if (t < 0) return;
      var xT = 30, xR = W - 30;
      for (var j = 0; j < 2; j++) {
        var e = sc.X[j][t];
        if (!e) continue;
        for (var i = 0; i < 2; i++) {
          var g = svg("g", { "class": "st-tok" }, tokLayer);
          e.syms.forEach(function (k, n) {
            var cx = e.syms.length === 1 ? 0 : (n === 0 ? -7 : 7);
            svg("circle", { cx: cx, cy: 0, r: 8.5, "class": "st-f" + k }, g);
            var tx = svg("text", { x: cx, y: 3.6, "class": "st-tn", "text-anchor": "middle" }, g); tx.textContent = String(k);
          });
          tokens.push({ g: g, syms: e.syms, x0: xT + 13, y0: Y_ANT[j], x1: xR - 13, y1: Y_ANT[i] });
        }
      }
    }

    // ---- one frame ---------------------------------------------------------------------------
    function render() {
      var t = phase === 1 ? 0 : phase === 2 ? 1 : -1, i, j, c;
      var u = t < 0 ? 0 : Math.min(Math.max((tau - T_GO) / T_FLY, 0), 1);        // progress of the flight
      var arrived = t >= 0 && tau >= T_GO + T_FLY;

      for (j = 0; j < 2; j++) for (c = 0; c < 2; c++) {
        var e = sc.X[j][c];
        xCells[j][c].className = "st-cell" + (c === t ? " is-now" : "") + (focus && !has(e, focus) ? " is-dim" : "") + (focus && has(e, focus) ? " is-on st-o" + focus : "");
      }
      for (i = 0; i < 2; i++) for (c = 0; c < 2; c++) {
        var full = phase > c + 1 || (phase === c + 1 && arrived);
        yCells[i][c].className = "st-cell" + (full ? " is-full" : "") + (c === t ? " is-now" : "");
        var terms = yCells[i][c].querySelectorAll(".st-term");
        for (var n = 0; n < terms.length; n++) {
          var ks = (terms[n].getAttribute("data-syms") || "").split(" ");
          var on = focus && ks.indexOf(String(focus)) >= 0;
          terms[n].className = "st-term" + (terms[n].getAttribute("data-syms") == null ? " st-z" : "") + (focus && !on ? " is-dim" : "") + (on ? " is-on st-o" + focus : "");
        }
      }
      // the paths: idle when their antenna is silent now; lit when they carry the symbol that is followed
      for (i = 0; i < 2; i++) for (j = 0; j < 2; j++) {
        var cls = "st-path";
        if (focus) cls += has(sc.X[j][0], focus) || has(sc.X[j][1], focus) ? " is-on st-l" + focus : " is-idle";
        else if (t >= 0) cls += sc.X[j][t] ? " is-live" : " is-idle";
        lines[i][j].setAttribute("class", cls);
      }
      // the tokens
      if (t !== tokT) makeTokens(t);
      var v = still ? 0.34 : ease(u);
      tokens.forEach(function (k) {
        var op = still ? 1 : (u <= 0 ? 0 : u < 0.08 ? u / 0.08 : arrived ? Math.max(0, 1 - (tau - T_GO - T_FLY) / 250) : 1);
        if (focus && k.syms.indexOf(focus) < 0) op *= 0.18;
        k.g.setAttribute("transform", "translate(" + (k.x0 + (k.x1 - k.x0) * v).toFixed(1) + " " + (k.y0 + (k.y1 - k.y0) * v).toFixed(1) + ")");
        k.g.setAttribute("opacity", op.toFixed(2));
      });
      for (i = 0; i < 2; i++) {
        var fl = !still && arrived ? Math.max(0, 1 - (tau - T_GO - T_FLY) / 500) : 0;
        flashes[i].setAttribute("opacity", (0.55 * fl).toFixed(2));
        flashes[i].setAttribute("r", (11 + 8 * (1 - fl)).toFixed(1));
      }

      fBtns.forEach(function (b, n) { b.setAttribute("aria-pressed", focus === n + 1 ? "true" : "false"); });
      var txt = sc.say[phase];
      if (read.getAttribute("data-k") !== sc.id + phase) { read.innerHTML = txt; read.setAttribute("data-k", sc.id + phase); }
      bPlay.textContent = playing ? "Pause" : phase === 3 ? "Replay" : "Play";
      bStep.textContent = phase === 3 ? "Start again" : "Step";
    }

    // ---- the clock ---------------------------------------------------------------------------
    function dur(p) { return p === 0 ? T_ENC : p === 3 ? 0 : T_USE; }
    function frame(now) {
      raf = 0;
      if (!playing) return;
      if (phase >= 3) { playing = false; render(); return; }
      var dt = Math.min(now - last, 100); last = now;
      tau += dt;
      if (tau >= dur(phase)) {
        if (once) { tau = dur(phase); playing = false; once = false; }
        else { phase++; tau = 0; if (phase === 3) playing = false; }
      }
      render();
      if (playing) raf = requestAnimationFrame(frame);
    }
    function go() {
      if (still) {                         // no motion: each press shows the next step, finished
        if (phase === 3) phase = 0; else phase++;
        tau = dur(phase); playing = false; once = false;
        render(); return;
      }
      playing = true; last = performance.now();
      if (!raf) raf = requestAnimationFrame(frame);
      render();
    }
    function restart(play) {
      phase = 0; tau = still ? dur(0) : 0; playing = false; once = false;
      if (raf) { cancelAnimationFrame(raf); raf = 0; }
      render();
      if (play && !still) go();
    }
    bPlay.addEventListener("click", function () {
      started = true;
      if (still) { go(); return; }
      if (playing) { playing = false; render(); return; }
      once = false;
      if (phase === 3) { restart(true); return; }
      if (tau >= dur(phase)) { phase++; tau = 0; if (phase === 3) { render(); return; } }
      go();
    });
    bStep.addEventListener("click", function () {
      started = true;
      if (still) { go(); return; }
      if (phase === 3) { restart(false); once = true; go(); return; }
      if (!playing && tau >= dur(phase)) { phase++; tau = 0; if (phase === 3) { render(); return; } }
      once = true; go();
    });

    layout(); restart(false);
    if (window.ResizeObserver) new ResizeObserver(function () {
      var w = Math.round(fig.clientWidth || 420), narrow = (box.clientWidth || 700) < 600;
      if (Math.abs(w - W) > 4 || narrow !== /st-narrow/.test(box.className)) { layout(); render(); }
    }).observe(box);
    // play once, the first time the figure is in view
    if (!still && window.IntersectionObserver) {
      var io = new IntersectionObserver(function (es) {
        es.forEach(function (en) { if (en.isIntersecting && !started) { started = true; io.disconnect(); go(); } });
      }, { threshold: 0.6 });
      io.observe(box);
    }
  }

  function init() { document.querySelectorAll('[data-widget="' + NAME + '"]').forEach(build); }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init); else init();
})();
