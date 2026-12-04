# Content of the Lecture 2 page. Run by build.py (it only reads the PAGE dict).
# Math is MathJax: inline \( \), display \[ \]. Macros are in build.py (the notation of the slides).
PAGE = {
 # The notes are a draft that the lecturer reviews: the text that is not on the slides is shown with a bar.
 "draft": True,
 "summary": [
  r"The signal arrives through several paths. In baseband the channel gain is \(h = \sum_l a_l e^{-j2\pi f_c\tau_l}\): a movement of a few centimetres changes the phases, so \(|h|\) can be strong or close to zero. This is fading. The model is \(y[i] = h[i]\,x[i] + z[i]\), slow, fast or block fading: the channel holds for the coherence time \(T_c = \frac{1}{2D_s}\), with \(D_s = \frac{2f_cv}{c}\), about 21 ms for a pedestrian and 0.26 ms on a high-speed train at 3.5 GHz. The receiver learns \(h\) from pilots (CSIR), the transmitter from feedback or reciprocity (CSIT).",
  r"The gain always changes with the frequency, over the coherence bandwidth \(W_c\approx\frac{1}{2T_d}\), so it varies within the band \(W\) when the delays spread over a symbol or more, \(T_d\gtrsim 1/W\). OFDM, with a guard interval longer than the echoes, turns the band into flat subcarriers, \(y_n = h_n\,x_n + z_n\): everything in this course holds per subcarrier.",
  r"With slow fading and CSIR only, the rate \(\log(1+\SNR|h|^2)\) that the channel supports is random and unknown to the transmitter. The outage probability is \(\Pout(R) = \Prob{\log(1+\SNR|h|^2) < R}\), and the \(\varepsilon\)-outage capacity is \(C_\varepsilon = \log\bigl(1+F^{-1}(1-\varepsilon)\,\SNR\bigr)\).",
  r"With Rayleigh fading, \(\Pout(R)\approx\frac{2^R-1}{\SNR}\) at high SNR: halving the outage costs 3 dB, and the \(10^{-5}\) of URLLC would need 50 dB at 1 bit/s/Hz. With \(D\) independent channels, in time, frequency or space, the outage probability becomes \(\varepsilon^D\), of the order of \(\SNR^{-D}\): \(D\) is the diversity gain. Four independent receive antennas reach \(10^{-5}\) at 8.9 dB.",
  r"In line of sight, an array has the spatial signature \(\me(\Omega)\) and \(\mH = a\sqrt{\nt\nr}\,e^{-j2\pi f_c d/c}\,\me_{\mathrm{r}}(\Omega_{\mathrm{r}})\me_{\mathrm{t}}(\Omega_{\mathrm{t}})^\H\) has rank 1: a power gain, no diversity gain. With many scatterers the coefficients become independent and the matrix has full rank.",
  r"MIMO capacity with full CSI: \(C = \max_{\trace{\mQ_x}\le P}\log\det(\Id+\mQ_z^{-1}\mH\mQ_x\mH^\H)\). SIMO: \(\log(1+\SNR\|\mh\|^2)\), by maximum ratio combining. MISO: the same, by transmit beamforming, which needs CSIT; without CSIT, \(\log(1+\frac{\SNR}{\nt}\|\mh\|^2)\).",
  r"The SVD \(\mH = \mU\mSigma\mV^\H\) turns the channel into \(L = \rank{\mH}\) parallel channels with gains \(\lambda_j\), on which the power is waterfilled. The multiplexing gain is \(r = \lim C/\log\SNR = L\), that is \(\min\{\nt,\nr\}\) for a full-rank channel.",
  r"Without CSIT, \(\Pout(R) = \Prob{\log\det(\Id+\frac{\SNR}{\nt}\mH\mH^\H) < R}\). Outage needs all the coefficients to be small: the diversity gain is the number of independent coefficients, up to \(\nt\nr\).",
  r"\(\my = \mH\mx + \mz\) is any linear map with Gaussian noise: antennas, the symbols of a block through echoes (a Toeplitz \(\mH\), as in Bit2Noisy), subcarriers, users. On average, a \(4\times4\) Rayleigh channel carries 22.1 bits/s/Hz at 20 dB, one antenna 5.9.",
 ],
 "files": [
  {"path": "files/lecture-2-notes.pdf", "name": "Lecture notes"},
 ],
 "notes_html": "content/lecture-2-notes.html",
 "contents": [
  ["2.1", "Randomness and uncertainty in wireless channels: fading"],
  ["2.2", "Outage in slow fading channels"],
  ["2.3", "Fighting fading: power or diversity?"],
  ["2.4", "Channel modelling"],
  ["2.5", "Capacity and outage of MIMO channels"],
  ["2.6", "Multiplexing gain and diversity gain"],
 ],
 "quiz": [
  {"q": r"A passband signal around the carrier \(f_c\) is delayed by \(\tau\). Its baseband representation \(x_b(t)\) becomes…",
   "opts": [r"\(x_b(t-\tau)\)", r"\(x_b(t-\tau)\,e^{-j2\pi f_c\tau}\)", r"\(x_b(t)\,e^{-j2\pi f_c\tau}\)", r"\(x_b(t-\tau)\,e^{j2\pi f_c t}\)"], "key": "B"},
  {"q": r"At \(f_c = 2.4\) GHz the wavelength is 12.5 cm. One of the paths becomes 6.25 cm longer. Its term in the channel gain \(h = \sum_l a_l e^{-j2\pi f_c\tau_l}\)…",
   "opts": ["is delayed by one symbol period", "hardly changes", "changes sign", "loses 3 dB"], "key": "C"},
  {"q": r"The echoes of a channel spread over \(T_d = 1~\mu\text{s}\). Over which band does its gain \(H(f)\) stay about the same?",
   "opts": ["1 kHz", "500 kHz", "100 MHz", "the whole band: a delay does not change the gain"], "key": "B"},
  {"q": r"In OFDM, the guard interval removes the interference between symbols as long as…",
   "opts": ["it is shorter than the delay spread", "the subcarriers are wider than the coherence bandwidth", r"every echo arrives within it: \(T_d\le T_g\)", "it is longer than the coherence time"], "key": "C"},
  {"q": r"In the slow fading model, the gain \(h\)…",
   "opts": ["is random, but stays the same during the whole codeword", "takes an independent value at each symbol", "is always known to the transmitter", "is equal to its mean"], "key": "A"},
  {"q": r"A phone in a car at 50 km/h uses a 5G carrier at 3.5 GHz. For how long does its channel hold, about?",
   "opts": ["8 µs", "0.8 ms", "80 ms", "8 s"], "key": "B"},
  {"q": r"How does a receiver usually learn the channel gain (CSIR)?",
   "opts": ["The transmitter measures the channel and sends it the value.", "It uses the reciprocity of the channel.", "It cannot: the receiver only knows the statistics of the channel.", "The transmitter sends known symbols, the pilots, and the receiver estimates the channel from them."], "key": "D"},
  {"q": r"What is the outage probability \(\Pout(R)\) of a slow fading channel?",
   "opts": [r"The probability that a bit is wrong when the rate is \(R\).", r"\(\Prob{\log(1+\SNR|h|^2) < R}\): the probability that the channel cannot support the rate \(R\).", "The fraction of the transmit power that the fading takes away.", r"\(\Prob{|h|^2 < R}\): the probability that the gain is below the rate."], "key": "B"},
  {"q": r"Rayleigh fading, one antenna, \(\SNR = 20\) dB and \(R = 1\) bit/s/Hz. The outage probability is about…",
   "opts": ["10 %", "0.1 %", "5 %", "1 %"], "key": "D"},
  {"q": r"One antenna, Rayleigh fading, high SNR. The outage probability has to be divided by 100. By how much must the transmit power grow?",
   "opts": ["20 dB", "3 dB", "10 dB", "100 dB"], "key": "A"},
  {"q": r"A packet is sent through 3 independent channels. Each one is in outage with probability 0.1, and the packet is lost only if all three are. The packet is lost with probability…",
   "opts": ["0.3", "0.1", "0.001", "0.033"], "key": "C"},
  {"q": r"A line-of-sight channel has one transmit antenna and \(\nr\) receive antennas. Compared with a single receive antenna, the array brings…",
   "opts": [r"a diversity gain \(\nr\) but no power gain", r"a power gain \(\nr\) but no diversity gain", r"a power gain \(\nr\) and a diversity gain \(\nr\)", r"a multiplexing gain \(\nr\)"], "key": "B"},
  {"q": r"A receiver with two antennas has \(\mh = [3,\ 4j]^\T\) and white noise of variance \(\sigma^2\) per antenna. With \(\SNR = P/\sigma^2\), the signal-to-noise ratio after maximum ratio combining is…",
   "opts": [r"\(7\,\SNR\)", r"\(12\,\SNR\)", r"\(16\,\SNR\)", r"\(25\,\SNR\)"], "key": "D"},
  {"q": r"A MISO transmitter with \(\nt\) antennas has no CSIT and puts the power \(P/\nt\) on each antenna. Compared with transmit beamforming, what does it lose?",
   "opts": [r"The power gain \(\nt\). The diversity gain can still be obtained.", "The diversity gain. The power gain remains.", "The power gain and the diversity gain.", "Nothing: the capacity is the same."], "key": "A"},
  {"q": r"Bit2Noisy sends a block of \(n = 4\,800\) symbols through a room whose echoes span \(L = 512\) taps. Written as \(\my = \mH\mx + \mz\), the channel matrix \(\mH\) is…",
   "opts": [r"\(4\,800\times 4\,800\) and diagonal", r"\(5\,311\times 4\,800\) and Toeplitz", r"\(512\times 512\) and circulant", r"\(4\,800\times 512\)"], "key": "B"},
  {"q": r"A MIMO channel with \(\nt = 4\) and \(\nr = 2\) has full rank. What is its multiplexing gain?",
   "opts": ["8", "4", "2", "1"], "key": "C"},
 ],
 "exercises": [
  {"title": "Two paths",
   "body": r"""<p>A receiver gets two paths of the same strength, with the delays \(\tau_1\) and \(\tau_2\): \(h = e^{-j2\pi f_c\tau_1} + e^{-j2\pi f_c\tau_2}\).</p>
<ol class="tex-list enum-lower-alpha enum-paren">
<li>Show that \(|h|^2 = 2 + 2\cos\bigl(2\pi f_c(\tau_1-\tau_2)\bigr)\). Between which values does the gain \(|h|^2\) vary?</li>
<li>The carrier frequency is \(f_c = 2.4\) GHz. By how much must the difference between the lengths of the two paths change for the channel to go from its strongest value to zero?</li>
<li>The receiver moves at 1 m/s, so each path gets longer or shorter by at most 1 m per second, and their difference changes by at most 2 m per second. How long does the channel take, at least, to go from its maximum to zero? Compare with the coherence time \(T_c = \frac{1}{2D_s}\) of the notes. Which fading model fits a packet of 1 ms?</li>
</ol>""",
   "solution": r"""<ol class="tex-list enum-lower-alpha enum-paren">
<li>With \(\theta = 2\pi f_c(\tau_1-\tau_2)\), \(|h|^2 = |1+e^{j\theta}|^2 = 2+2\cos\theta\). It varies between 0, when the paths are in opposite phase, and 4, when they are in phase: twice the amplitude, four times the power of one path.</li>
<li>\(\theta\) must turn by \(\pi\): the delay difference changes by \(\frac{1}{2f_c}\) and the length difference by \(\frac{c}{2f_c} = \frac{\lambda_c}{2} = 6.25\) cm.</li>
<li>6.25 cm at 2 m/s take 31 ms. This happens when the two paths come from opposite directions, which is the case behind the Doppler spread \(D_s = \frac{2f_cv}{c} = 16\) Hz: the relative phase turns 16 times per second, and half a turn takes \(\frac{1}{2D_s} = 31\) ms. This is the coherence time \(T_c\), the time to move by \(\lambda_c/4 = 3.1\) cm. During a packet of 1 ms the channel hardly moves: this is slow fading. The transmitter of that packet faces one value of \(h\), good or bad.</li>
</ol>"""},
  {"title": "Guard interval and subcarrier spacing",
   "body": r"""<p>5G NR scales its OFDM symbols with the subcarrier spacing \(\Delta f\): the useful part lasts \(T = 1/\Delta f\), and the cyclic prefix \(T_g\approx 0.07\,T\).</p>
<ol class="tex-list enum-lower-alpha enum-paren">
<li>For \(\Delta f = 15\), 30 and 120 kHz, compute \(T\) and \(T_g\). Up to which path length difference does each one absorb the echoes?</li>
<li>A train runs at 300 km/h, with a carrier at 3.5 GHz. Compute its Doppler spread \(D_s = \frac{2f_cv}{c}\) and its coherence time, and compare them with \(\Delta f\) and \(T\) at 15 and 30 kHz.</li>
<li>Why not make the symbols much longer, to reduce the share of the cyclic prefix? Why do millimetre waves use 120 kHz?</li>
</ol>""",
   "solution": r"""<ol class="tex-list enum-lower-alpha enum-paren">
<li>At 15 kHz, \(T = 66.7~\mu\text{s}\) and \(T_g = 4.7~\mu\text{s}\); at 30 kHz, \(33.3~\mu\text{s}\) and \(2.3~\mu\text{s}\); at 120 kHz, \(8.3~\mu\text{s}\) and \(0.59~\mu\text{s}\). The echoes are absorbed while \(T_d\le T_g\), that is a path length difference up to \(cT_g\): 1.4 km, 700 m and 176 m. The cyclic prefix always takes \(0.07/1.07 = 6.5\) % of the time.</li>
<li>\(v = 83.3\) m/s, so \(D_s = \frac{2\times 3.5\cdot 10^9\times 83.3}{3\cdot 10^8} = 1.9\) kHz and \(T_c = \frac{1}{2D_s} = 0.26\) ms. At 15 kHz the Doppler spread is 13 % of the spacing, and a symbol lasts a quarter of the coherence time; at 30 kHz, 6.5 % and an eighth. The wider spacing suffers less from the motion.</li>
<li>OFDM needs \(T_d\ll T\ll T_c\): the channel must stay fixed during a symbol, and \(\Delta f\) must stay well above the Doppler spread and the frequency offsets, or the subcarriers leak into each other. Longer symbols would lower the 6.5 % but break this at high speed. At 28 GHz the Doppler spread is 8 times larger than at 3.5 GHz, while small cells have short echoes: 120 kHz keeps \(\Delta f\gg D_s\), and its prefix of \(0.59~\mu\text{s}\) is still long enough.</li>
</ol>"""},
  {"title": "One antenna, Rayleigh fading",
   "body": r"""<p>A single-antenna channel has slow Rayleigh fading, \(h\sim\CN{0}{1}\).</p>
<ol class="tex-list enum-lower-alpha enum-paren">
<li>Compute the outage probability at \(R = 2\) bits/s/Hz for \(\SNR = 10\), \(20\) and \(30\) dB.</li>
<li>Compute the 1 %-outage capacity at \(\SNR = 20\) dB, and compare it with the capacity of the AWGN channel at the same SNR.</li>
<li>Show that \(C_\varepsilon\approx\log(1+\varepsilon\,\SNR)\) when \(\varepsilon\) is small. How many dB does the fading channel lose against the AWGN channel when \(\varepsilon = 1\) %?</li>
</ol>""",
   "solution": r"""<ol class="tex-list enum-lower-alpha enum-paren">
<li>\(\Pout(R) = 1-\exp\bigl(-\frac{2^R-1}{\SNR}\bigr)\) with \(2^R-1 = 3\): \(1-e^{-0.3} = 0.26\) at 10 dB, \(1-e^{-0.03} = 0.030\) at 20 dB and \(1-e^{-0.003} = 0.0030\) at 30 dB. At high SNR each 10 dB divide the outage probability by ten, no more.</li>
<li>\(C_{0.01} = \log\bigl(1-100\ln 0.99\bigr) = \log(2.005) = 1.00\) bit/s/Hz. The AWGN channel carries \(\log 101 = 6.66\) bits/s/Hz.</li>
<li>\(F^{-1}(1-\varepsilon) = -\ln(1-\varepsilon) = \varepsilon+\frac{\varepsilon^2}{2}+\cdots\approx\varepsilon\). So the fading channel with an outage \(\varepsilon\) carries what an AWGN channel carries with the signal-to-noise ratio \(\varepsilon\,\SNR\): for \(\varepsilon = 1\) % it loses 20 dB.</li>
</ol>"""},
  {"title": "Two receive antennas",
   "body": r"""<p>A SIMO channel has two receive antennas with independent Rayleigh fading, \(h_1, h_2\sim\CN{0}{1}\), and white noise.</p>
<ol class="tex-list enum-lower-alpha enum-paren">
<li>Show that \(\Prob{\|\mh\|^2 < t} = 1-e^{-t}(1+t)\), and that it is close to \(\frac{t^2}{2}\) when \(t\) is small.</li>
<li>Compute the outage probability at \(R = 2\) bits/s/Hz and \(\SNR = 20\) dB. Compare it with the one of a single antenna, and with the bound of Section 2.5.</li>
<li>Which SNR gives an outage probability of 1 % at \(R = 2\) bits/s/Hz with one antenna? With two antennas? What would two antennas in line of sight give?</li>
</ol>""",
   "solution": r"""<ol class="tex-list enum-lower-alpha enum-paren">
<li>\(|h_1|^2\) and \(|h_2|^2\) are independent with the density \(e^{-u}\). Their sum has the density \(\int_0^u e^{-v}e^{-(u-v)}\,\mathrm{d}v = u\,e^{-u}\), so \(\Prob{\|\mh\|^2 < t} = \int_0^t u\,e^{-u}\,\mathrm{d}u = 1-e^{-t}(1+t)\). Since \(e^{-t}(1+t) = 1-\frac{t^2}{2}+\frac{t^3}{3}-\cdots\), this is close to \(\frac{t^2}{2}\) for small \(t\).</li>
<li>\(t = \frac{2^R-1}{\SNR} = 0.03\), so \(\Pout = 1-e^{-0.03}\times 1.03 = 4.4\times 10^{-4}\). One antenna gives \(0.030\): about seventy times more. The bound is \(0.030^2 = 8.7\times 10^{-4}\), twice the exact value.</li>
<li>One antenna: \(t = -\ln 0.99 = 0.01005\), so \(\SNR = 3/0.01005 = 298\), that is 24.7 dB. Two antennas: \(\frac{t^2}{2} = 0.01\) gives \(t\approx 0.141\), and the exact equation \(1-e^{-t}(1+t) = 0.01\) gives \(t = 0.149\). So \(\SNR = 3/0.149 = 20.2\), that is 13.0 dB: 11.7 dB less. In line of sight the two antennas fade together, \(\|\mh\|^2 = 2|a|^2\), and they save only 3 dB: 21.7 dB.</li>
</ol>"""},
  {"title": "An array looks in one direction",
   "body": r"""<p>A receiver has \(\nr = 2\) antennas half a wavelength apart, \(\Delta_{\mathrm{r}} = \frac12\). A signal arrives in line of sight with the directional cosine \(\Omega\), and the receiver applies maximum ratio combining for it: \(\tilde y = \me_{\mathrm{r}}(\Omega)^\H\my\). A second signal of the same amplitude arrives with the directional cosine \(\Omega'\).</p>
<ol class="tex-list enum-lower-alpha enum-paren">
<li>The first signal has \(\mh = a\sqrt{2}\,\me_{\mathrm{r}}(\Omega)\), up to a phase. What is its amplitude after combining?</li>
<li>Show that the amplitude of the second signal after combining is multiplied by \(\bigl|\me_{\mathrm{r}}(\Omega)^\H\me_{\mathrm{r}}(\Omega')\bigr| = \bigl|\cos\bigl(\tfrac{\pi}{2}(\Omega-\Omega')\bigr)\bigr|\).</li>
<li>For which \(\Omega-\Omega'\) is the second signal removed? For which is its power halved? Conclude.</li>
</ol>""",
   "solution": r"""<ol class="tex-list enum-lower-alpha enum-paren">
<li>\(\me_{\mathrm{r}}(\Omega)^\H\mh = a\sqrt2\,\|\me_{\mathrm{r}}(\Omega)\|^2 = a\sqrt2\): twice the power of one antenna, while the combined noise keeps the variance \(\sigma^2\). This is the power gain \(\nr = 2\).</li>
<li>With \(\Delta_{\mathrm{r}} = \frac12\), \(\me_{\mathrm{r}}(\Omega) = \frac{1}{\sqrt2}[1,\ e^{-j\pi\Omega}]^\T\), so \(\me_{\mathrm{r}}(\Omega)^\H\me_{\mathrm{r}}(\Omega') = \frac12\bigl(1+e^{j\pi(\Omega-\Omega')}\bigr)\), whose modulus is \(\bigl|\cos\bigl(\tfrac{\pi}{2}(\Omega-\Omega')\bigr)\bigr|\).</li>
<li>It is removed when \(\Omega-\Omega' = \pm1\), for example \(\phi = 60^\circ\) and \(\phi' = 120^\circ\). Its power is halved when \(|\Omega-\Omega'| = \frac12\). Combining makes the array look in the direction \(\Omega\): signals from other directions are attenuated. This is why several antennas can separate several streams. With two antennas the beam is wide; more antennas make it narrower.</li>
</ol>"""},
  {"title": "Rank or power?",
   "body": r"""<p>Two \(2\times2\) channels have the same total gain \(\sum_{i,j}|h_{ij}|^2 = 4\), and \(\sigma^2 = 1\):</p>
\[\mH_1 = \begin{bmatrix}1&1\\1&-1\end{bmatrix}, \qquad \mH_2 = \begin{bmatrix}1&1\\1&1\end{bmatrix}.\]
<ol class="tex-list enum-lower-alpha enum-paren">
<li>Find the rank and the values \(\lambda_j\) (the squared singular values) of each channel.</li>
<li>Compute the capacity of each channel with full CSI for \(P = 10\) and for \(P = 0.1\).</li>
<li>Which channel is better? Conclude.</li>
</ol>""",
   "solution": r"""<ol class="tex-list enum-lower-alpha enum-paren">
<li>\(\mH_1\mH_1^\H = 2\,\Id\): rank 2 and \(\lambda_1 = \lambda_2 = 2\). \(\mH_2\mH_2^\H = \begin{bmatrix}2&2\\2&2\end{bmatrix}\): rank 1, \(\lambda_1 = 4\) and \(\lambda_2 = 0\).</li>
<li>\(\mH_1\) gives two equal sub-channels, so the power is split equally: \(C = 2\log\bigl(1+\frac{P}{2}\times2\bigr) = 2\log(1+P)\), that is \(2\log 11 = 6.92\) bits for \(P = 10\) and \(2\log 1.1 = 0.275\) bit for \(P = 0.1\). \(\mH_2\) gives one sub-channel, which gets all the power: \(C = \log(1+4P)\), that is \(\log 41 = 5.36\) bits for \(P = 10\) and \(\log 1.4 = 0.485\) bit for \(P = 0.1\).</li>
<li>At high power \(\mH_1\) wins: its multiplexing gain is 2, and its capacity grows like \(2\log P\) against \(\log P\). At low power \(\mH_2\) wins: the capacity is about \(\lambda_1 P\log e\), and what counts is the largest \(\lambda_j\), the gain of the best beam. This is Lecture 1 again: at high SNR a system needs degrees of freedom, at low SNR it needs power.</li>
</ol>"""},
  {"title": "Diversity of a 2 × 2 channel without CSIT",
   "body": r"""<p>A \(2\times2\) channel has independent Rayleigh fading, \(h_{ij}\sim\CN{0}{1}\). The transmitter has no CSIT and uses \(\mQ_x = \frac{P}{2}\Id\).</p>
<ol class="tex-list enum-lower-alpha enum-paren">
<li>Show that \(\det(\Id+\boldsymbol{A})\ge 1+\trace{\boldsymbol{A}}\) for a positive semidefinite matrix \(\boldsymbol{A}\), and deduce the upper bound on \(\Pout(R)\) of Section 2.6.</li>
<li>\(S = \sum_{i,j}|h_{ij}|^2\) is a sum of four independent exponential variables, and \(\Prob{S < t}\approx\frac{t^4}{24}\) for small \(t\). Evaluate the bound at \(R = 2\) bits/s/Hz and \(\SNR = 20\) dB.</li>
<li>Compare with the SIMO channel with two receive antennas at the same rate and SNR (previous problem: \(4.4\times10^{-4}\)). What happens to each of them with 10 dB more?</li>
</ol>""",
   "solution": r"""<ol class="tex-list enum-lower-alpha enum-paren">
<li>If \(\mu_k\ge0\) are the eigenvalues of \(\boldsymbol{A}\), then \(\det(\Id+\boldsymbol{A}) = \prod_k(1+\mu_k) = 1+\sum_k\mu_k+\cdots\), where the other terms are products of the \(\mu_k\) and are not negative. With \(\boldsymbol{A} = \frac{\SNR}{2}\mH\mH^\H\), whose trace is \(\frac{\SNR}{2}S\): if \(\log\det(\Id+\boldsymbol{A}) < R\) then \(\log\bigl(1+\frac{\SNR}{2}S\bigr) < R\), so \(\Pout(R)\le\Prob{\log\bigl(1+\frac{\SNR}{2}S\bigr) < R}\).</li>
<li>The event is \(S < t\) with \(t = \frac{2\,(2^R-1)}{\SNR} = 0.06\), and \(\frac{t^4}{24} = 5.4\times10^{-7}\) (the exact value is \(5.1\times10^{-7}\)). So \(\Pout(2)\le 5\times10^{-7}\).</li>
<li>The SIMO channel is in outage \(4.4\times10^{-4}\) of the time: about a thousand times more often. The second transmit antenna costs no power and needs no CSIT. With 10 dB more, the SIMO outage is divided by \(10^2\) and the \(2\times2\) bound by \(10^4\): the diversity gains are 2 and \(\nt\nr = 4\).</li>
</ol>"""},
 ],
}
