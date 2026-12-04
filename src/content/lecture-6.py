# Content of the Lecture 6 page. Run by build.py (it only reads the PAGE dict).
# Math is MathJax: inline \( \), display \[ \]. Macros are in build.py (the notation of the slides).
PAGE = {
 # The notes are a draft that the lecturer reviews: the text that is not on the slides is shown with a bar.
 "draft": True,
 "summary": [
  r"Massive MIMO: \(M\) base station antennas for \(K\) users with \(M\gg K\). With \(\mh_k\sim\CN{\mathbf{0}}{\beta_k\Id_M}\), two laws of large numbers hold: channel hardening, \(\|\mh_k\|^2/M\to\beta_k\), and favorable propagation, \(\mh_k^\H\mh_l/M\to0\), with fluctuations of order \(1/\sqrt M\). With 64 antennas, the gain of a user stays within about \(\pm0.5\) dB, and the angle between the channels of two users exceeds \(75^\circ\) 98.7 % of the time (19 % with 4 antennas).",
  r"Linear processing is almost optimal: the uplink SINR of MR combining is about \(\frac{(M-1)\beta_kp_k}{\sum_{l\ne k}\beta_lp_l+1}\), that of zero-forcing \((M-K)\beta_kp_k\); both grow linearly with \(M\). The users can cut their power like \(1/M\) (\(1/\sqrt M\) with estimated channels). In the downlink, conjugate beamforming and ZF come close to dirty paper coding.",
  r"Channel knowledge is the bottleneck. In TDD, \(K\) orthogonal pilots per coherence block of \(\tau_c\) symbols cost \(K/\tau_c\), whatever \(M\); in FDD, pilots and feedback grow with \(M\). The MMSE estimate leaves an error of variance \(\beta_k/(1+\tau_pp\beta_k)\) per antenna.",
  r"Pilots reused between cells contaminate the estimates: with MR and i.i.d. channels, the SINR tends to \((\beta_k^{(0)})^2/\sum_{c\ne0}(\beta_k^{(c)})^2\), however many antennas. The ceiling bites slowly: with a user of the next cell at \(\beta = 0.2\) on our pilot (0 dB per antenna, 8 pilot symbols), MR reaches 10.7 dB at \(M = 64\) against 14.1 dB with different pilots, and 13.7 against 26.2 dB at \(M = 1024\), under a ceiling of 14 dB. With correlated channels and multi-cell MMSE processing, the ceiling disappears.",
  r"In 5G, radios with 32 or 64 transceivers and typically 192 elements serve up to 16 layers at 3.5 GHz. For 6G: cell-free networks (many access points serve the users together), near-field focusing with large arrays (Fraunhofer distance \(2D^2/\lambda\): a 1 m array at 30 GHz focused at 10 m stays within 3 dB from 7.5 to 15 m, and gives \(-10\) dB at 30 m) and reconfigurable intelligent surfaces (power gain \(N^2\), but a product of path losses).",
  r"The worked problem goes from one antenna (outage 0.63 at 1 bit/s/Hz) to 64 (outage \(10^{-7}\) at 5 bits/s/Hz), 8 to 32 users with ZF and pilots, and the ceiling of pilot contamination: the whole course on one example.",
 ],
 "files": [
  {"path": "files/lecture-6-notes.pdf", "name": "Lecture notes"},
 ],
 "notes_html": "content/lecture-6-notes.html",
 "contents": [
  ["6.1", "Many antennas"],
  ["6.2", "Linear processing is enough"],
  ["6.3", "Pilots and pilot contamination"],
  ["6.4", "Massive MIMO today, and 6G"],
  ["6.5", "A worked problem"],
  ["6.6", "The course on one page"],
 ],
 "quiz": [
  {"q": r"Channel hardening means that, when \(M\) grows, \(\|\mh_k\|^2/M\)…",
   "opts": [r"tends to the large-scale gain \(\beta_k\): small-scale fading averages out", "tends to zero", r"grows like \(M\)", "becomes exponentially distributed"], "key": "A"},
  {"q": r"Favorable propagation means that, for two users \(k\ne l\), \(\mh_k^\H\mh_l/M\)…",
   "opts": [r"tends to \(\beta_k\beta_l\)", "tends to 0: the channels become orthogonal", r"grows like \(\sqrt M\)", "is always exactly 0"], "key": "B"},
  {"q": r"With MR combining and perfect CSI, the uplink SINR of a user grows with the number \(M\) of antennas…",
   "opts": [r"like \(\log M\)", r"like \(\sqrt M\)", "linearly", "not at all: interference dominates"], "key": "C"},
  {"q": r"Zero-forcing with \(M\) antennas and \(K\) users gives the SINR bound \((M-K)\beta_kp_k\). The \(-K\) is…",
   "opts": ["the noise", "the pilot overhead", "the power control", "the dimensions spent to null the other users"], "key": "D"},
  {"q": r"With perfect CSI and MR combining, the users can reduce their power like…",
   "opts": [r"\(1/M\) for the same SINR", r"\(1/M^2\)", r"\(1/\log M\)", "not at all"], "key": "A"},
  {"q": r"In TDD massive MIMO, the pilot overhead per coherence block…",
   "opts": [r"grows with the number of antennas \(M\)", r"is at least \(K/\tau_c\), whatever \(M\)", "is zero thanks to reciprocity", r"is \(M/\tau_c\)"], "key": "B"},
  {"q": r"With \(M = 64\) i.i.d. Rayleigh antennas, the angle between the channels of two users is above \(75^\circ\)…",
   "opts": ["about 19 % of the time", "about half of the time", "about 75 % of the time", "about 99 % of the time"], "key": "D"},
  {"q": r"Pilot contamination comes from…",
   "opts": ["noise on the pilots", "nonlinear amplifiers", "users of other cells that send the same pilot", "the Doppler effect"], "key": "C"},
  {"q": r"With MR combining, i.i.d. channels and \(M\to\infty\), a user whose pilot is shared by one user of the next cell with \(\beta^{(1)} = 0.1\,\beta^{(0)}\) has an SINR that tends to…",
   "opts": ["infinity", "10 (10 dB)", "1 (0 dB)", "100 (20 dB)"], "key": "D"},
  {"q": r"Pilot contamination is not a fundamental limit because…",
   "opts": [r"real channels are correlated, and multi-cell MMSE processing can separate users with different covariances", "the noise vanishes", "pilots are never reused", "FDD avoids it"], "key": "A"},
  {"q": r"A typical 64T64R radio of the 3.5 GHz band has…",
   "opts": ["64 antenna elements and one transceiver", "64 transceivers, often with 192 antenna elements", "64 users", "64 carriers"], "key": "B"},
  {"q": r"The Fraunhofer distance \(2D^2/\lambda\) of a 1 m array at 30 GHz is…",
   "opts": ["2 m", "20 m", "200 m", "2 km"], "key": "C"},
  {"q": r"A 1 m array at 30 GHz focuses a beam at 10 m on its axis. A second user on the same axis, at 30 m, receives…",
   "opts": ["the same gain: a beam only has a direction", r"about \(-10\) dB: in the near field, the beam is focused in distance too", "nothing at all", r"about \(+3\) dB"], "key": "B"},
  {"q": r"With \(N\) passive elements whose phases are aligned, an intelligent surface gives a received power that grows like…",
   "opts": [r"\(N\)", r"\(\sqrt N\)", r"\(\log N\)", r"\(N^2\), with a path loss that is the product of two links"], "key": "D"},
 ],
 "exercises": [
  {"title": "How many antennas for a hard channel?",
   "body": r"""<p>With \(\mh\sim\CN{\mathbf{0}}{\Id_M}\), the gain after MR combining is \(\|\mh\|^2\), a sum of \(M\) independent exponential variables of mean 1.</p>
<ol class="tex-list enum-lower-alpha enum-paren">
<li>Give the mean and the variance of \(\|\mh\|^2/M\).</li>
<li>Compute its standard deviation for \(M = 1\), 16, 64 and 256.</li>
<li>How many antennas are needed for \(10\log_{10}(1+\text{standard deviation})\) to be below 0.5 dB?</li>
</ol>""",
   "solution": r"""<ol class="tex-list enum-lower-alpha enum-paren">
<li>Mean 1 and variance \(\frac1M\): each exponential has mean 1 and variance 1, the \(M\) terms are independent, and the sum is divided by \(M\).</li>
<li>\(1/\sqrt M\): 1, 0.25, 0.125 and 0.0625.</li>
<li>\(1/\sqrt M\le10^{0.05}-1 = 0.122\) gives \(M\ge67.2\), so 68 antennas. A 64-antenna base station is just at the edge: its users see a gain within about \(\pm0.5\) dB of the mean most of the time.</li>
</ol>"""},
  {"title": "MR or ZF?",
   "body": r"""<p>A base station with \(M = 32\) antennas serves \(K = 8\) users with the same \(\beta_kp_k = p\) (noise variance 1). Use the SINR bounds of Section 6.2.</p>
<ol class="tex-list enum-lower-alpha enum-paren">
<li>Compute the rate per user of MR and of ZF at \(p = 1\) (0 dB) and \(p = 10\) (10 dB).</li>
<li>Show that the two bounds are equal for \(p = 1/(M-K)\). Which combiner is better below that SNR, and why?</li>
<li>What does the MR rate tend to when \(p\to\infty\)? Comment.</li>
</ol>""",
   "solution": r"""<ol class="tex-list enum-lower-alpha enum-paren">
<li>At 0 dB: MR \(\log\bigl(1+\frac{31}{7+1}\bigr) = \log 4.875 = 2.29\), ZF \(\log(1+24) = 4.64\). At 10 dB: MR \(\log\bigl(1+\frac{310}{71}\bigr) = 2.42\), ZF \(\log 241 = 7.91\).</li>
<li>\(\frac{(M-1)p}{(K-1)p+1} = (M-K)p\) gives \(M-1 = (M-K)\bigl((K-1)p+1\bigr)\), that is \((K-1) = (M-K)(K-1)p\), so \(p = \frac{1}{M-K} = \frac1{24}\), about \(-13.8\) dB. Below, MR wins: noise dominates, and MR collects all the signal power, while ZF spends \(K\) dimensions on interference that hardly matters. This is the MF/ZF comparison of Lecture 4.</li>
<li>\(\log\bigl(1+\frac{M-1}{K-1}\bigr) = \log\bigl(1+\frac{31}{7}\bigr) = 2.44\): MR saturates at high SNR, limited by the interference, while ZF keeps growing.</li>
</ol>"""},
  {"title": "How many users per cell?",
   "body": r"""<p>A base station with \(M = 64\) antennas uses zero-forcing with the SINR bound \((M-K)p\), at \(p = 1\), and TDD coherence blocks of \(\tau_c = 200\) symbols with \(\tau_p = K\) pilot symbols.</p>
<ol class="tex-list enum-lower-alpha enum-paren">
<li>Write the net sum rate \(f(K)\) and compute it for \(K = 8\), 16, 32 and 48.</li>
<li>Find the best \(K\) numerically. Why does the net sum rate fall when \(K\) is too large?</li>
</ol>""",
   "solution": r"""<ol class="tex-list enum-lower-alpha enum-paren">
<li>\(f(K) = \bigl(1-\frac{K}{200}\bigr)K\log(1+64-K)\): 44.8, 82.6, 135.6 and 149.1 bits/s/Hz.</li>
<li>The maximum is at \(K = 44\), with 150.7 bits/s/Hz (\(K = 45\) gives almost the same). When \(K\) grows, the pilots take a larger share of the block, and ZF has fewer spare dimensions (\(M-K\)), so the SINR of every user falls: the multiplexing gain is paid twice, in pilots and in array gain.</li>
</ol>"""},
  {"title": "Near field or far field?",
   "body": r"""<p>Compute the Fraunhofer distance \(2D^2/\lambda\) of the following arrays, and say whether a user at 50 m is in the near field.</p>
<ol class="tex-list enum-lower-alpha enum-paren">
<li>A 5G panel of width 0.4 m at 3.5 GHz.</li>
<li>An extremely large array of 4 m at 7 GHz.</li>
<li>A phone array of 10 cm at 28 GHz, seen from the base station 50 m away.</li>
</ol>""",
   "solution": r"""<ol class="tex-list enum-lower-alpha enum-paren">
<li>\(\lambda = 8.6\) cm, \(d_{\mathrm F} = 2\times0.16/0.086 = 3.7\) m: a user at 50 m is in the far field, and the plane-wave model of the course holds.</li>
<li>\(\lambda = 4.3\) cm, \(d_{\mathrm F} = 2\times16/0.043 = 747\) m: the user is in the near field, and the array can focus on a point, in distance as well as in angle.</li>
<li>\(\lambda = 1.07\) cm, \(d_{\mathrm F} = 2\times0.01/0.0107 = 1.9\) m: far field. The near field is a property of large arrays at high frequencies, not of small ones.</li>
</ol>"""},
 ],
}
