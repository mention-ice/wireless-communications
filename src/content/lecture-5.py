# Content of the Lecture 5 page. Run by build.py (it only reads the PAGE dict).
# Math is MathJax: inline \( \), display \[ \]. Macros are in build.py (the notation of the slides).
PAGE = {
 # The notes are a draft that the lecturer reviews: the text that is not on the slides is shown with a bar.
 "draft": True,
 "summary": [
  r"In the uplink, \(K\) single-antenna users send to a base station with \(\nr\) antennas: \(\my = \sum_k\mh_kx_k+\mz\). It looks like the MIMO channel of Lecture 2, but the users cannot cooperate: each has its own message and its own power \(P_k\). Capacity becomes a region of rate tuples, and the sum rate is one number to compare schemes.",
  r"Orthogonal access avoids interference: TDMA gives user \(k\) a share \(\theta_k\) of the time, with the rate \(\theta_k\log(1+P_k\|\mh_k\|^2/(\theta_k\sigma^2))\); OFDMA shares the subcarriers, SDMA the space (zero-forcing across users, possible when \(\nr\ge K\)).",
  r"The uplink capacity region: \(\sum_{k\in\Scal}R_k\le\log\det(\Id+\sum_{k\in\Scal}\frac{P_k}{\sigma^2}\mh_k\mh_k^\H)\) for every subset \(\Scal\) of users. Successive interference cancellation reaches its corners, one per decoding order, and time sharing the rest. With one receive antenna TDMA reaches the sum capacity (\(\theta_k\propto P_k|h_k|^2\)); with \(\nr\) antennas the sum capacity grows like \(\min\{\nr,K\}\log\SNR\) and TDMA only like \(\log\SNR\).",
  r"In the downlink, \(y_k = \mh_k^\H\mx+z_k\) with one power budget. Linear precoding gives each user a beam: MRT points at the user, ZF \(\mH(\mH^\H\mH)^{-1}\) removes the interference (\(\nt\ge K\)), regularized ZF sits between them. MRT saturates at high SNR; ZF and RZF keep the slope \(K\). With 4 antennas and two users \(20^\circ\) apart, the ZF beam puts a null towards the other user and gives up 0.8 dB of gain.",
  r"With one antenna, superposition coding (the far user treats the near user as noise, the near user cancels the far user's layer) reaches the capacity region. With several antennas, dirty paper coding, which cancels known interference at the transmitter at no cost, reaches it; by uplink–downlink duality, the downlink sum capacity is \(\max_{\sum_kP_k = P}\log\det(\Id+\frac{1}{\sigma^2}\sum_kP_k\mh_k\mh_k^\H)\).",
  r"5G NR and Wi-Fi 6/7 use OFDMA and MU-MIMO with linear precoding, limited by the channel knowledge at the transmitter (TDD reciprocity, or feedback such as 5G's Type II CSI). NOMA (LTE's MUST, a 5G study without a specification) faded. The scheduler turns fading into multi-user diversity: with \(K\) users in i.i.d. Rayleigh fading, the best SNR is on average \(1+\frac12+\cdots+\frac1K\) times the mean.",
 ],
 "files": [
  {"path": "files/lecture-5-notes.pdf", "name": "Lecture notes"},
 ],
 "notes_html": "content/lecture-5-notes.html",
 "contents": [
  ["5.1", "Several users"],
  ["5.2", "Orthogonal multiple access"],
  ["5.3", "The uplink capacity region"],
  ["5.4", "The downlink"],
  ["5.5", "Multiple access today"],
 ],
 "quiz": [
  {"q": r"The uplink \(\my = \sum_k\mh_kx_k+\mz\) differs from a MIMO channel \(\my = \mH\mx+\mz\) with \(\mH = [\mh_1\cdots\mh_K]\) because…",
   "opts": ["the users cannot cooperate: each encodes its own message with its own power", "the noise is not Gaussian", "the base station does not know the channels", "the channel is not linear"], "key": "A"},
  {"q": r"With two users and fixed powers, the uplink capacity region is…",
   "opts": ["a triangle", "a pentagon", "a disc", "a rectangle"], "key": "B"},
  {"q": r"With successive interference cancellation, which user gets its interference-free rate \(\log(1+P_k\|\mh_k\|^2/\sigma^2)\)?",
   "opts": ["the first user decoded", "the user with the largest power", "the last user decoded", "none of them"], "key": "C"},
  {"q": r"With one antenna at the base station, TDMA reaches the uplink sum capacity with the time shares…",
   "opts": [r"\(\theta_k\propto P_k|h_k|^2\)", r"\(\theta_k = 1/K\)", r"\(\theta_k\propto 1/(P_k|h_k|^2)\)", "never: TDMA always loses"], "key": "A"},
  {"q": r"At high SNR, the uplink sum capacity with \(\nr\) antennas and \(K\) users grows like…",
   "opts": [r"\(\log\SNR\)", r"\(K\log\SNR\)", r"\(\nr\log\SNR\)", r"\(\min\{\nr,K\}\log\SNR\)"], "key": "D"},
  {"q": r"SDMA in the uplink, with \(\mg_k^\H\mh_j = 0\) for \(j\ne k\), is…",
   "opts": ["the matched filter", "the zero-forcing receiver of Lecture 4, with users in place of streams", "maximum likelihood detection", "TDMA"], "key": "B"},
  {"q": r"In the downlink, the TDMA scheme with the largest sum rate…",
   "opts": ["gives the same time to every user", "gives more time to the weakest users", r"serves only the user with the largest \(\|\mh_k\|\)", "does not exist"], "key": "C"},
  {"q": r"Zero-forcing precoding for \(K\) single-antenna users needs…",
   "opts": [r"\(\nt\ge K\) and perfect enough CSIT", r"\(\nt = 1\)", "SIC at the receivers", "the same channel gain for all users"], "key": "A"},
  {"q": r"With superposition coding on one antenna, who runs successive interference cancellation?",
   "opts": ["the far (weak) user", "the near (strong) user", "the base station", "nobody"], "key": "B"},
  {"q": r"The capacity of \(Y = X+S+Z\), \(\EE|X|^2\le P\), \(Z\sim\CN{0}{\sigma^2}\), with \(S\) known to the transmitter only, is…",
   "opts": [r"\(\log\bigl(1+\frac{P}{\sigma^2+\EE|S|^2}\bigr)\)", r"zero if the power of \(S\) is large", r"\(\log\bigl(1+\frac{P+\EE|S|^2}{\sigma^2}\bigr)\)", r"\(\log\bigl(1+\frac{P}{\sigma^2}\bigr)\), as if \(S\) were not there"], "key": "D"},
  {"q": r"By uplink–downlink duality, the downlink sum capacity with power \(P\) equals…",
   "opts": [r"the uplink sum capacity with power \(P\) for every user", "the single-user capacity of the strongest user", r"the largest uplink sum capacity over the powers with \(P_1+\cdots+P_K = P\)", "the sum rate of zero-forcing"], "key": "C"},
  {"q": r"Non-orthogonal multiple access (NOMA) in 5G NR…",
   "opts": ["was studied for the uplink in Release 16 and not specified", "is mandatory in every phone", "replaced OFDMA in Release 17", "is the same as MU-MIMO"], "key": "A"},
  {"q": r"A base station with 4 antennas half a wavelength apart serves user 1 at \(0^\circ\) and user 2 at \(20^\circ\). Compared with MRT, the ZF beam of user 1…",
   "opts": ["has more gain towards user 1", "points at user 2", "puts a null towards user 2 and gives up 0.8 dB of gain towards user 1", "is the same beam with less power"], "key": "C"},
  {"q": r"Three users in i.i.d. Rayleigh fading with the same average SNR. Serving the strongest user at each moment multiplies the average SNR by…",
   "opts": [r"\(1+\frac12+\frac13\approx1.83\)", "3", "1: the fading averages out", r"\(\frac13\)"], "key": "A"},
  {"q": r"With TDMA and equal energies, a user whose time share is half that of another user sends with…",
   "opts": ["half the power", "the same power", "four times the power", "twice the power"], "key": "D"},
 ],
 "exercises": [
  {"title": "TDMA, SDMA and SIC in a two-antenna uplink",
   "body": r"""<p>Two users send to a base station with two antennas through the real channels \(\mh_1 = [1,\ 0]^\T\) and \(\mh_2 = [1,\ 1]^\T\), with the powers \(P_1 = P_2 = 10\) and the noise variance \(\sigma^2 = 1\).</p>
<ol class="tex-list enum-lower-alpha enum-paren">
<li>Write the three inequalities of the capacity region, and compute their right-hand sides.</li>
<li>Give the two corner points reached by SIC on the sum-rate edge. Which user is decoded first at each corner?</li>
<li>Find the zero-forcing vectors \(\mg_1\) and \(\mg_2\), and the rates of SDMA.</li>
<li>What is the best sum rate of TDMA, and with which time shares? Rank capacity, SDMA and TDMA.</li>
</ol>""",
   "solution": r"""<ol class="tex-list enum-lower-alpha enum-paren">
<li>\(R_1\le\log(1+10) = 3.46\), \(R_2\le\log(1+20) = 4.39\), and \(\Id+10\,\mh_1\mh_1^\T+10\,\mh_2\mh_2^\T = \begin{bmatrix} 21 & 10 \\ 10 & 11\end{bmatrix}\), of determinant \(231-100 = 131\): \(R_1+R_2\le\log 131 = 7.03\).</li>
<li>Decoding user 1 first gives user 2 its interference-free rate: \((R_1,R_2) = (7.03-4.39,\ 4.39) = (2.64,\ 4.39)\). Decoding user 2 first gives \((3.46,\ 7.03-3.46) = (3.46,\ 3.57)\).</li>
<li>\(\mg_1\) must be orthogonal to \(\mh_2\): \(\mg_1 = [1,\ -1]^\T\), with \(|\mg_1^\T\mh_1|^2/\|\mg_1\|^2 = \frac12\), so \(R_1 = \log(1+5) = 2.58\). \(\mg_2\) must be orthogonal to \(\mh_1\): \(\mg_2 = [0,\ 1]^\T\), with \(|\mg_2^\T\mh_2|^2/\|\mg_2\|^2 = 1\), so \(R_2 = \log 11 = 3.46\). The sum is 6.04.</li>
<li>TDMA gets at most \(\log(1+P_1\|\mh_1\|^2+P_2\|\mh_2\|^2) = \log 31 = 4.95\), with \(\theta_k\propto P_k\|\mh_k\|^2\): \(\theta_1 = \frac13\), \(\theta_2 = \frac23\) (each user then gets \(\theta_k\log 31\): 1.65 and 3.30). Capacity (7.03) beats SDMA (6.04), which beats TDMA (4.95): SDMA uses the two dimensions, with a loss because the two channels are at 45 degrees.</li>
</ol>"""},
  {"title": "Superposition coding: choose the power split",
   "body": r"""<p>A single-antenna base station sends to a far user, \(|h_1|^2 = 1\), and a near user, \(|h_2|^2 = 10\), with the total power \(P = 10\) and \(\sigma^2 = 1\). The far user needs \(R_1 = 1\) bit per channel use.</p>
<ol class="tex-list enum-lower-alpha enum-paren">
<li>With superposition coding, find the power \(P_1\) of the far user's layer that gives exactly \(R_1 = 1\).</li>
<li>What rate does the near user get? Check that it can decode the far user's layer first.</li>
<li>With time sharing instead (the full power \(P\) in each share), what share \(\theta\) does the far user need, and what rate is left for the near user?</li>
</ol>""",
   "solution": r"""<ol class="tex-list enum-lower-alpha enum-paren">
<li>\(\log\bigl(1+\frac{P_1}{1+P_2}\bigr) = 1\) means \(P_1 = 1+P_2 = 11-P_1\), so \(P_1 = 5.5\) and \(P_2 = 4.5\).</li>
<li>\(R_2 = \log(1+10\times4.5) = \log 46 = 5.52\). The near user sees the far user's layer with the SINR \(\frac{10\times5.5}{1+10\times4.5} = \frac{55}{46} = 1.20\), above the SINR of 1 that the rate of 1 bit needs: it can decode it and subtract it.</li>
<li>\(\theta\log 11 = 1\) gives \(\theta = 0.289\), and the near user gets \((1-\theta)\log 101 = 0.711\times6.66 = 4.73\). Superposition coding gives the near user 0.79 bit more, for the same service to the far user.</li>
</ol>"""},
  {"title": "Two-user downlink: MRT, ZF and DPC",
   "body": r"""<p>A base station with two antennas serves two single-antenna users with the real channels \(\mh_1 = [1,\ 0]^\T\) and \(\mh_2 = [1,\ 1]^\T\), so that \(y_k = \mh_k^\T\mx+z_k\), with the total power \(P = 10\) and \(\sigma^2 = 1\).</p>
<ol class="tex-list enum-lower-alpha enum-paren">
<li>Compute the zero-forcing precoder \(\mH(\mH^\T\mH)^{-1}\), check that its columns satisfy \(\mh_j^\T\mathbf{c}_k = 0\) for \(j\ne k\), and compute the two rates with the power 5 for each user.</li>
<li>With MRT (unit beams along \(\mh_1\) and \(\mh_2\)) and the power 5 for each user, compute the two SINRs and the sum rate.</li>
<li>Use duality to compute the sum capacity: maximize \(\log\det(\Id+p_1\mh_1\mh_1^\T+p_2\mh_2\mh_2^\T)\) over \(p_1+p_2 = 10\).</li>
</ol>""",
   "solution": r"""<ol class="tex-list enum-lower-alpha enum-paren">
<li>\(\mH = \begin{bmatrix} 1 & 1 \\ 0 & 1\end{bmatrix}\), \(\mH^\T\mH = \begin{bmatrix} 1 & 1 \\ 1 & 2\end{bmatrix}\), \((\mH^\T\mH)^{-1} = \begin{bmatrix} 2 & -1 \\ -1 & 1\end{bmatrix}\), and \(\mH(\mH^\T\mH)^{-1} = \begin{bmatrix} 1 & 0 \\ -1 & 1\end{bmatrix}\): \(\mathbf{c}_1 = [1,\ -1]^\T\) is orthogonal to \(\mh_2\) and \(\mathbf{c}_2 = [0,\ 1]^\T\) to \(\mh_1\). The SNRs are \(5/\|\mathbf{c}_1\|^2 = 2.5\) and \(5/\|\mathbf{c}_2\|^2 = 5\), so the rates are \(\log 3.5 = 1.81\) and \(\log 6 = 2.58\): a sum of 4.39.</li>
<li>\(\mg_1 = [1,\ 0]^\T\), \(\mg_2 = [1,\ 1]^\T/\sqrt2\). User 1: signal \(5\times1\), interference \(5\times\frac12\), SINR \(\frac{5}{3.5} = 1.43\). User 2: signal \(5\times2\), interference \(5\times1\), SINR \(\frac{10}{6} = 1.67\). The sum rate is \(\log 2.43+\log 2.67 = 1.28+1.42 = 2.70\): the beams interfere.</li>
<li>\(\det\begin{bmatrix} 1+p_1+p_2 & p_2 \\ p_2 & 1+p_2\end{bmatrix} = 1+p_1+2p_2+p_1p_2\), which is \(21+9p_1-p_1^2\) when \(p_2 = 10-p_1\). The maximum is at \(p_1 = 4.5\): \(\log 41.25 = 5.37\). DPC gains about one bit over ZF here: with two antennas for two users, ZF pays for the angle between the channels.</li>
</ol>"""},
  {"title": "Multi-user diversity",
   "body": r"""<p>\(K\) users with one antenna have i.i.d. Rayleigh channels, \(|h_k|^2\) exponential of mean 1, and the same average SNR. In every slot, a single-antenna base station serves the user with the largest \(|h_k|^2\).</p>
<ol class="tex-list enum-lower-alpha enum-paren">
<li>Show that \(\Prob{\max_k|h_k|^2\le x} = (1-e^{-x})^K\).</li>
<li>The mean of the maximum of \(K\) such variables is \(1+\frac12+\cdots+\frac1K\). Compute it for \(K = 1\), 10 and 100, and the corresponding SNR gains in dB.</li>
<li>Why does a proportional fair scheduler compare each user's current rate with its own average, rather than the rates themselves?</li>
</ol>""",
   "solution": r"""<ol class="tex-list enum-lower-alpha enum-paren">
<li>The maximum is below \(x\) if and only if every \(|h_k|^2\) is, and the \(K\) events are independent, each of probability \(1-e^{-x}\).</li>
<li>1, 2.93 and 5.19, that is 0, 4.7 and 7.1 dB of average channel gain. The gain grows like \(\ln K\): slowly, but it is free, and it adds to the multiplexing gain of MU-MIMO.</li>
<li>Users have different average SNRs (near and far users). Serving the largest rate would always serve the near users; comparing each user with its own average serves every user near its own peaks, which keeps the multi-user diversity gain and is fair in the long run.</li>
</ol>"""},
 ],
}
