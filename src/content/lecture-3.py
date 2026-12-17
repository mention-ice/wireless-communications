# Content of the Lecture 3 page. Run by build.py (it only reads the PAGE dict).
# Math is MathJax: inline \( \), display \[ \]. Macros are in build.py (the notation of the slides).
PAGE = {
 # The notes are a draft that the lecturer reviews: the text that is not on the slides is shown with a bar.
 "draft": True,
 "summary": [
  r"The capacity of a MIMO channel grows like \(C(\SNR) = \rank{\mH}\log\SNR + O(1)\): \(L = \rank{\mH}\) is the multiplexing gain of the channel, its number of degrees of freedom. The SNR only shifts the curve; doubling it adds \(L\) bits.",
  r"V-BLAST sends one coded stream per degree of freedom, mixed by a unitary precoder \(\mV\): the right singular vectors of \(\mH\) with full CSI, any fixed matrix with CSIR only, a codebook entry with limited feedback. Even with CSIR only, the receiver can compute \((\mH\mV)^{\dagger}\my = \ms_L + \tilde\mz\): \(L\) parallel channels.",
  r"A linear space-time code maps \(m\) symbols to an \(\nt\times T\) matrix \(\mX\). Its symbol rate is \(m/T\le\nt\), and its multiplexing gain in a channel is at most \(\rank{\mH}\). Spectral efficiency is symbol rate times bits per symbol: 8 bits per channel use is 16-QAM for V-BLAST on two antennas and 256-QAM for the Alamouti code.",
  r"The diversity gain is the exponent of the outage probability, \(\Pout\sim\SNR^{-d}\). \(\nr\) receive antennas give \(d = \nr\), by antenna selection or by maximum ratio combining (which also gains power). Transmit diversity \(\nt\) by selection or beamforming needs CSIT; sending the same symbol from every antenna at once gives no diversity at all.",
  r"The Alamouti code \(\mX = \begin{bmatrix} s_1 & -s_2^* \\ s_2 & s_1^*\end{bmatrix}\) sends two symbols in two symbol times. Linear combining gives each symbol the SNR \(\frac{\|\mh\|^2}{2}\SNR\): the diversity \(2\nr\) without CSIT, at symbol rate 1. Orthogonal codes for more antennas have rates below 1 (3/4 for four antennas). LTE uses it across subcarriers (SFBC), Wi-Fi as an option (STBC); 5G NR precodes instead.",
  r"Rank criterion: if every codeword difference \(\mD = \mX(\ms)-\mX(\ms')\) has full row rank, ML detection reaches the diversity \(\nt\nr\). V-BLAST fails it (diversity \(\nr\)); the repetition, Alamouti and Golden codes pass. This is why the curve of the Alamouti code falls twice as fast as that of V-BLAST on a \(2\times2\) channel and overtakes it, near 17 dB at 4 bits per channel use and near 36 dB at 8 bits. Below that, deep fades are not the dominant error event: the minimum distance at the receiver decides, as on a Gaussian channel, and V-BLAST, with the smaller constellation, wins.",
 ],
 "files": [
  {"path": "files/lecture-3-notes.pdf", "name": "Lecture notes"},
 ],
 "notes_html": "content/lecture-3-notes.html",
 "contents": [
  ["3.1", "Multiplexing gain of the channel"],
  ["3.2", "Space-time multiplexing"],
  ["3.3", "Diversity gain of the channel"],
  ["3.4", "Transmit diversity without CSIT: the Alamouti code"],
  ["3.5", "Diversity of a space-time code: the rank criterion"],
 ],
 "quiz": [
  {"q": r"A \(2\times2\) channel has full rank and the SNR is high. Doubling the transmit power adds to the capacity about…",
   "opts": ["1 bit/s/Hz", "nothing: the capacity is limited by the rank", "2 bits/s/Hz", "4 bits/s/Hz"], "key": "C"},
  {"q": r"With CSIR only, the precoding matrix \(\mV\) of V-BLAST is…",
   "opts": [r"the matrix of the right singular vectors of \(\mH\)", "any unitary matrix fixed in advance, for instance the identity", "chosen by the transmitter from the channel it measures", r"the pseudo-inverse of \(\mH\)"], "key": "B"},
  {"q": r"A \(2\times2\) link sends 6 bits per channel use with V-BLAST on both antennas, without coding. How many points does each constellation have?",
   "opts": ["64", "6", "3", "8"], "key": "D"},
  {"q": r"The Alamouti code is received by a single antenna with the gains \(\mh = [h_1,\ h_2]\). After linear combining, the SNR of each symbol is…",
   "opts": [r"\(\frac{\|\mh\|^2}{2}\SNR\)", r"\(\|\mh\|^2\SNR\)", r"\(|h_1|^2\SNR\)", r"\(\max_i|h_i|^2\,\SNR\)"], "key": "A"},
  {"q": r"With 4 transmit antennas, the repetition code sends a symbol from each antenna in turn. Its symbol rate is…",
   "opts": ["4", "1", r"\(\frac14\)", r"\(\frac34\)"], "key": "C"},
  {"q": r"The orthogonal code for 4 antennas sends 3 symbols in 4 symbol times. To carry 6 bits per channel use, each symbol must be taken from…",
   "opts": ["64-QAM", "256-QAM", "16-QAM", "1024-QAM"], "key": "B"},
  {"q": r"A channel with \(\nt = 2\) transmit and \(\nr = 3\) receive antennas has i.i.d. Rayleigh fading. Its diversity gain is…",
   "opts": ["2", "3", "5", "6"], "key": "D"},
  {"q": r"Antenna selection and maximum ratio combining both obtain the receive diversity \(\nr\). What does maximum ratio combining add?",
   "opts": ["a larger diversity gain", "nothing at high SNR", r"a larger SNR: \(\sum_i|h_i|^2\,\SNR\) instead of \(\max_i|h_i|^2\,\SNR\)", "it no longer needs CSIR"], "key": "C"},
  {"q": r"Every antenna of a MISO transmitter without CSIT sends \(s/\sqrt{\nt}\) at the same time, over i.i.d. Rayleigh fading. The diversity gain is…",
   "opts": ["1", r"\(\nt\)", r"\(\nt/2\)", r"\(\nt^2\)"], "key": "A"},
  {"q": r"Why does V-BLAST not fulfil the rank criterion?",
   "opts": ["Its symbol rate is too high to be decoded.", r"A codeword is a column, so a codeword difference has rank 1, not \(\nt\).", "It needs CSIT.", "Its codewords are scaled unitary matrices."], "key": "B"},
  {"q": r"At 4 bits per channel use on a \(2\times2\) channel, the Alamouti code with 16-QAM beats V-BLAST with QPSK at high SNR. Why?",
   "opts": ["It uses a smaller constellation.", "Its multiplexing gain is larger.", "It uses CSIT.", "Its diversity is 4 and the one of V-BLAST is 2: its error probability falls twice as fast with the SNR."], "key": "D"},
  {"q": r"Which of these standards has no transmit diversity scheme, and relies on precoding instead?",
   "opts": ["LTE", "5G NR", "Wi-Fi since 802.11n", "None: they all use the Alamouti code."], "key": "B"},
 ],
 "exercises": [
  {"title": "Multiplexing or diversity at 12 bits per channel use",
   "body": r"""<p>A \(4\times4\) MIMO link with i.i.d. Rayleigh fading must carry 12 bits per channel use, without channel code and with ML detection.</p>
<ol class="tex-list enum-lower-alpha enum-paren">
<li>With V-BLAST on the four antennas, how many bits does each symbol carry?</li>
<li>Same question with the orthogonal code of rate \(\frac34\) of Section 3.4, and with the repetition code.</li>
<li>Rule of thumb: one more bit per QAM symbol costs about 3 dB at a given error probability. Compare the SNR that the schemes need. What are their diversity gains, and what happens at very high SNR?</li>
</ol>""",
   "solution": r"""<ol class="tex-list enum-lower-alpha enum-paren">
<li>V-BLAST sends 4 symbols per channel use: \(12/4 = 3\) bits per symbol, a constellation of 8 points (8-PSK, for example).</li>
<li>The orthogonal code sends \(\frac34\) symbol per channel use: \(12/\frac34 = 16\) bits per symbol, that is 65536-QAM. The repetition code sends \(\frac14\) symbol: 48 bits per symbol, which no radio can do.</li>
<li>The orthogonal code needs 13 more bits per symbol than V-BLAST, about 39 dB more SNR: V-BLAST wins by far at any useful SNR. But V-BLAST has the diversity \(\nr = 4\), while the orthogonal code fulfils the rank criterion and has the diversity \(\nt\nr = 16\). Its error probability falls like \(\SNR^{-16}\) instead of \(\SNR^{-4}\), so the curves cross, at an SNR far beyond anything practical. At a high spectral efficiency, the multiplexing gain matters most; at a low one, the diversity gain does, as in the comparison at 4 bits per channel use.</li>
</ol>"""},
  {"title": "Alamouti with two receive antennas",
   "body": r"""<p>The Alamouti code is sent through a \(2\times2\) channel with the gains \(h_{kl}\) (from transmit antenna \(l\) to receive antenna \(k\)) and i.i.d. noise \(\CN{0}{\sigma^2}\). Each symbol has the energy \(P/2\).</p>
<ol class="tex-list enum-lower-alpha enum-paren">
<li>Write the signals \(y_k[1]\) and \(y_k[2]\) received by antenna \(k\) during the two symbol times.</li>
<li>Show that \(r_1 = \sum_{k=1}^{2}\bigl(h_{k1}^*y_k[1] + h_{k2}\,y_k[2]^*\bigr) = \|\mH\|_{\mathrm F}^2\,s_1 + w_1\), where \(w_1\) is \(\CN{0}{\|\mH\|_{\mathrm F}^2\sigma^2}\) given \(\mH\).</li>
<li>Deduce the SNR of \(s_1\) and the diversity gain. Compare with one transmit antenna and four receive antennas with maximum ratio combining.</li>
</ol>""",
   "solution": r"""<ol class="tex-list enum-lower-alpha enum-paren">
<li>\(y_k[1] = h_{k1}s_1 + h_{k2}s_2 + z_k[1]\) and \(y_k[2] = -h_{k1}s_2^* + h_{k2}s_1^* + z_k[2]\).</li>
<li>For each antenna \(k\), the terms \(h_{k1}^*h_{k2}s_2\) and \(-h_{k2}h_{k1}^*s_2\) cancel:
\[h_{k1}^*y_k[1] + h_{k2}\,y_k[2]^* = \bigl(|h_{k1}|^2+|h_{k2}|^2\bigr)s_1 + h_{k1}^*z_k[1] + h_{k2}\,z_k[2]^*.\]
Summing over \(k\) gives \(\|\mH\|_{\mathrm F}^2s_1\) plus a combination of four independent noise samples with the coefficients \(h_{k1}^*\) and \(h_{k2}\), whose variance is \(\sum_{k,l}|h_{kl}|^2\sigma^2 = \|\mH\|_{\mathrm F}^2\sigma^2\).</li>
<li>The SNR of \(s_1\) is \(\frac{\|\mH\|_{\mathrm F}^4\,P/2}{\|\mH\|_{\mathrm F}^2\sigma^2} = \frac{\|\mH\|_{\mathrm F}^2}{2}\SNR\). \(\|\mH\|_{\mathrm F}^2\) is a sum of four independent exponential variables, as for four receive antennas: the diversity gain is \(\nt\nr = 4\). One transmit antenna and four receive antennas give \(\|\mh\|^2\SNR\) with the same distribution of \(\|\mh\|^2\): the same diversity, 3 dB more power, because the receiver collects the energy of four antennas while the Alamouti transmitter splits its power between two.</li>
</ol>"""},
  {"title": "Which codes pass the rank criterion?",
   "body": r"""<p>Two transmit antennas, symbols from BPSK, \(s_i\in\{-1,+1\}\).</p>
<ol class="tex-list enum-lower-alpha enum-paren">
<li>Does the code \(\mX(\ms) = \begin{bmatrix} s_1 & s_2 \\ s_2 & s_1\end{bmatrix}\) fulfil the rank criterion?</li>
<li><em>Delay diversity</em>: the second antenna sends the stream of the first one, one symbol later. For a block of two symbols, \(\mX(\ms) = \begin{bmatrix} s_1 & s_2 & 0 \\ 0 & s_1 & s_2\end{bmatrix}\). What is its symbol rate? Does it fulfil the rank criterion?</li>
<li>Find two V-BLAST codewords \(\mX(\ms) = [s_1,\ s_2]^\T\) whose difference has rank 1. Which diversity does V-BLAST reach with ML detection on a \(2\times2\) channel?</li>
</ol>""",
   "solution": r"""<ol class="tex-list enum-lower-alpha enum-paren">
<li>With \(d_i = s_i-s_i'\in\{0,\pm2\}\), \(\det\mD = d_1^2-d_2^2\). For \(\ms = (1,1)\) and \(\ms' = (-1,-1)\), \(d_1 = d_2 = 2\) and \(\mD = \begin{bmatrix}2&2\\2&2\end{bmatrix}\) has rank 1. The code fails the criterion: this pair is confused whenever \(h_1+h_2\) is small, which happens as often as one gain being small. Its diversity is only \(\nr\).</li>
<li>Two symbols in three symbol times: the rate is \(\frac23\), and close to 1 for long blocks. The rows of \(\mD = \begin{bmatrix} d_1 & d_2 & 0 \\ 0 & d_1 & d_2\end{bmatrix}\) are independent unless \(d_1 = d_2 = 0\): if \(d_1\ne0\), the first entries show that no multiple of the first row gives the second; if \(d_1 = 0\), the rows are \([0,\ d_2,\ 0]\) and \([0,\ 0,\ d_2]\). It fulfils the criterion and reaches the diversity \(2\nr\). OFDM systems use a cyclic version of it (cyclic delay diversity): a delay in time is a phase ramp across subcarriers, which turns spatial diversity into frequency diversity for the channel code.</li>
<li>\(\ms = (1,1)\) and \(\ms' = (-1,1)\) give \(\mD = [2,\ 0]^\T\), of rank 1, like every V-BLAST difference. This error depends on the first column of \(\mH\) only, two independent gains: the diversity is \(\nr = 2\), not 4.</li>
</ol>"""},
  {"title": "Receive diversity: selection or combining?",
   "body": r"""<p>A receiver has \(\nr\) antennas with independent Rayleigh fading and the target rate is \(R = 2\) bits/s/Hz. With \(t = \frac{2^R-1}{\SNR}\), outage happens when the combined gain is below \(t\).</p>
<ol class="tex-list enum-lower-alpha enum-paren">
<li>With antenna selection, show that \(\Pout = (1-e^{-t})^{\nr}\). Compute it for \(\nr = 2\) and \(\SNR = 20\) dB, and compare with maximum ratio combining, \(\Pout = 1-e^{-t}(1+t)\) (Lecture 2).</li>
<li>For \(\nr = 2\), which SNR gives an outage probability of 1 % with each receiver?</li>
<li>For small \(t\), selection gives \(\Pout\approx t^{\nr}\) and combining \(\Pout\approx\frac{t^{\nr}}{\nr!}\). What is the SNR gain of combining at high SNR, for \(\nr = 2\) and \(\nr = 4\)?</li>
</ol>""",
   "solution": r"""<ol class="tex-list enum-lower-alpha enum-paren">
<li>The largest gain is below \(t\) if and only if every gain is, and the \(|h_i|^2\) are independent: \(\Pout = \prod_i\Prob{|h_i|^2 < t} = (1-e^{-t})^{\nr}\). With \(t = 0.03\): \(0.0296^2 = 8.7\times10^{-4}\) for selection, and \(4.4\times10^{-4}\) for combining, half as much.</li>
<li>Selection: \(1-e^{-t} = 0.1\), so \(t = 0.105\) and \(\SNR = 3/0.105 = 28.5\), that is 14.5 dB. Combining: \(t = 0.149\), so 13.0 dB (Lecture 2). Combining saves 1.5 dB.</li>
<li>For the same outage, combining allows a \(t\) larger by the factor \((\nr!)^{1/\nr}\): \(\sqrt2\), that is 1.5 dB, for \(\nr = 2\), and \(24^{1/4} = 2.2\), that is 3.4 dB, for \(\nr = 4\). Both receivers have the diversity \(\nr\): the curves are parallel. Combining adds a power gain, which grows with the number of antennas.</li>
</ol>"""},
 ],
}
