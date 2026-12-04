# Content of the Lecture 4 page. Run by build.py (it only reads the PAGE dict).
# Math is MathJax: inline \( \), display \[ \]. Macros are in build.py (the notation of the slides).
PAGE = {
 # The notes are a draft that the lecturer reviews: the text that is not on the slides is shown with a bar.
 "draft": True,
 "summary": [
  r"Every linear space-time scheme becomes one vector channel \(\tilde\my = \tilde\mH\ms + \tilde\mz\) with white noise, after stacking the received matrix and, for the Alamouti code, conjugating its second column. The detector then solves \(\my = \mH\mx + \mz\) with QAM symbols \(\mx\).",
  r"Maximum likelihood detection finds the closest point: \(\hat\mx = \arg\min_{\mx\in\Xcal}\|\my-\mH\mx\|^2\). It is a rounding in the scalar case and in orthogonal channels (the Alamouti code), but an exhaustive search tries \(M^{\nt}\) points in general: \(4\times10^{17}\) distances per second for a 4-layer 256-QAM 5G carrier.",
  r"The sphere decoder only enumerates the points within a radius \(\rho\) of \(\my\). With \(\mH = \mQ\mR\), \(\|\my-\mH\mx\|^2 = \|\mR(\hat\mx-\mx)\|^2\) is a sum of layers, searched as a tree from \(x_n\) to \(x_1\). The radius comes from the noise statistics or from a suboptimal point; the complexity is exponential in the worst case.",
  r"Linear receivers: the matched filter maximizes the SNR of a single stream, \(P\|\mh\|^2/\sigma^2\), but saturates with interference. Zero-forcing nulls the interference, \(\hat\mx = \pinv{\mH}\my\), with \(\SNR_{\mathrm{zf},k} = P/(\sigma^2[(\mH^\H\mH)^{-1}]_{kk})\), and needs \(\nr\ge\nt\). MMSE is whitening plus matched filter, \((\SNR^{-1}\Id+\mH^\H\mH)^{-1}\mH^\H\): whitening makes the interference plus noise round, so that the matched filter is optimal. It is close to the matched filter at low SNR and to zero-forcing at high SNR.",
  r"MMSE is information lossless for one stream, and MMSE with successive interference cancellation for all of them: by the chain rule it reaches \(\log\det(\Id+\SNR\,\mH\mH^\H)\). The streams decoded last gain the most. Linear receivers lose diversity (zero-forcing has \(\nr-\nt+1\)), SIC suffers from error propagation, and ordering helps.",
  r"In products: phones run MMSE with interference rejection (MMSE-IRC, the MMSE receiver with a measured interference covariance), Wi-Fi chips MMSE or near-ML detectors, massive MIMO base stations linear MMSE, which is almost optimal with many more antennas than streams. Learned receivers are a research direction.",
 ],
 "files": [
  {"path": "files/lecture-4-notes.pdf", "name": "Lecture notes"},
 ],
 "notes_html": "content/lecture-4-notes.html",
 "contents": [
  ["4.1", "The receiver's problem"],
  ["4.2", "Maximum likelihood detection"],
  ["4.3", "Linear receivers: MF, ZF and MMSE"],
  ["4.4", "Successive interference cancellation"],
  ["4.5", "Receivers in today's products"],
 ],
 "quiz": [
  {"q": r"For the Alamouti code, the equivalent channel \(\tilde\mH = \begin{bmatrix} \mh_1 & \mh_2 \\ \mh_2^* & -\mh_1^*\end{bmatrix}\) satisfies \(\tilde\mH^\H\tilde\mH = \)…",
   "opts": [r"\(\bigl(\|\mh_1\|^2+\|\mh_2\|^2\bigr)\Id\)", r"\(\Id\)", r"\(\mH^\H\mH\)", r"\(\mZero\)"], "key": "A"},
  {"q": r"An exhaustive ML detector for 2 streams of 16-QAM compares \(\my\) with how many points \(\mH\mx\)?",
   "opts": ["32", "256", "16", "65 536"], "key": "B"},
  {"q": r"For a single QAM symbol, \(y = hx+z\), ML detection…",
   "opts": [r"needs to try all the \(M\) points", "needs a sphere decoder", r"rounds the real and imaginary parts of \(y/h\), whatever the size of the constellation", r"is impossible without knowing \(\sigma^2\)"], "key": "C"},
  {"q": r"Zero-forcing can separate \(\nt\) streams only if…",
   "opts": [r"the SNR is high", r"\(\mH\) is unitary", r"the symbols are BPSK", r"\(\nr\ge\nt\)"], "key": "D"},
  {"q": r"The zero-forcing estimate \(\hat\mx = (\mH^\H\mH)^{-1}\mH^\H\my\) is also…",
   "opts": [r"the solution of \(\min_{\mx\in\CC^{\nt}}\|\my-\mH\mx\|^2\): ML with the constellation relaxed to \(\CC^{\nt}\)", "the maximum likelihood estimate", "the best linear estimator in mean square error", "the output of a matched filter"], "key": "A"},
  {"q": r"With several streams, at high SNR, the SINR of the matched filter…",
   "opts": ["grows like the SNR", "saturates: the interference grows with the signal", "falls to zero", "equals the one of zero-forcing"], "key": "B"},
  {"q": r"At low SNR, the MMSE receiver \((\SNR^{-1}\Id+\mH^\H\mH)^{-1}\mH^\H\) is close to…",
   "opts": ["zero-forcing", "maximum likelihood", r"the matched filter, \(\SNR\,\mH^\H\)", "zero"], "key": "C"},
  {"q": r"The MMSE receiver of stream \(k\) is…",
   "opts": ["nulling followed by a matched filter", "a matched filter only", "an exhaustive search", "whitening of interference plus noise, followed by a matched filter"], "key": "D"},
  {"q": r"A sphere decoder finds no point inside its sphere. What should it do?",
   "opts": ["Declare that nothing was sent.", "Search again with a larger radius.", "Return the ZF estimate without rounding.", "Search again with a smaller radius."], "key": "B"},
  {"q": r"Zero-forcing with 2 streams and 4 receive antennas, i.i.d. Rayleigh fading: the diversity of each stream is…",
   "opts": ["1", "2", "3", "4"], "key": "C"},
  {"q": r"With Gaussian streams, MMSE with successive interference cancellation reaches…",
   "opts": [r"\(\log\det(\Id+\SNR\,\mH\mH^\H)\), the capacity without CSIT", r"the rate of zero-forcing", r"\(\nt\log(1+\SNR)\)", r"the capacity with waterfilling"], "key": "A"},
  {"q": r"Which receiver do the performance tests of LTE phones assume, since Release 11?",
   "opts": ["maximum likelihood", "zero-forcing", "the matched filter", "MMSE with interference rejection combining (MMSE-IRC)"], "key": "D"},
  {"q": r"Two real unit channels \(60^\circ\) apart, \(\SNR = 10\) dB, detecting \(x_1\): which ranking of the output SINR is right?",
   "opts": ["MMSE (8.9 dB), then zero-forcing (8.8 dB), then the matched filter (4.6 dB)", "zero-forcing, then MMSE, then the matched filter", "the matched filter, then MMSE, then zero-forcing", "the three are equal"], "key": "A"},
  {"q": r"MMSE-SIC on a \(4\times4\) i.i.d. Rayleigh channel at 20 dB. Compared with MMSE in parallel (4.3 bits per stream), which stream gains the most?",
   "opts": ["the first one decoded", "the last one decoded: 6.5 bits instead of 4.3", "they all gain the same", "none: SIC only removes errors"], "key": "B"},
  {"q": r"An exhaustive ML search for 4 layers of 256-QAM compares each received vector with…",
   "opts": ["1024 points", r"\(256\times4\) points", r"\(4^{256}\) points", r"\(256^4\approx4.3\times10^{9}\) points"], "key": "D"},
 ],
 "exercises": [
  {"title": "Three receivers on one channel",
   "body": r"""<p>Two streams of power \(P = 1\) are received by two antennas through a real channel with the columns \(\mh_1 = [2,\ 1]^\T\) and \(\mh_2 = [1,\ 1]^\T\), with white noise of variance \(\sigma^2 = 0.1\), so \(\SNR = 10\).</p>
<ol class="tex-list enum-lower-alpha enum-paren">
<li>Show that \(1/[(\mH^\T\mH)^{-1}]_{11} = \|\mh_1\|^2-\frac{(\mh_1^\T\mh_2)^2}{\|\mh_2\|^2}\), and compute the SNR of stream 1 after zero-forcing.</li>
<li>Compute the SINR of stream 1 after the matched filter. What does it tend to when the SNR grows?</li>
<li>Compute the SINR of stream 1 after MMSE, using \(\mh_1^\T\bigl(\SNR^{-1}\Id+\mh_2\mh_2^\T\bigr)^{-1}\mh_1 = \SNR\Bigl(\|\mh_1\|^2-\frac{\SNR\,(\mh_1^\T\mh_2)^2}{1+\SNR\|\mh_2\|^2}\Bigr)\). Rank the three receivers, and compare with the SNR of stream 1 without interference.</li>
</ol>""",
   "solution": r"""<ol class="tex-list enum-lower-alpha enum-paren">
<li>\(\mH^\T\mH = \begin{bmatrix} 5 & 3 \\ 3 & 2\end{bmatrix}\) has the determinant 1, so \([(\mH^\T\mH)^{-1}]_{11} = 2\). In general, \([(\mH^\T\mH)^{-1}]_{11} = \frac{\|\mh_2\|^2}{\|\mh_1\|^2\|\mh_2\|^2-(\mh_1^\T\mh_2)^2}\), whose inverse is the expression given: here \(5-\frac92 = 0.5\). The SNR after zero-forcing is \(10\times0.5 = 5\), that is 7.0 dB. The two columns are nearly aligned (\(\cos^2\theta = \frac{9}{10}\)), and nulling \(\mh_2\) keeps only 10 % of the power of stream 1.</li>
<li>\(\SNR_{\mathrm{mf},1} = \frac{\SNR\|\mh_1\|^4}{\|\mh_1\|^2+\SNR\,(\mh_1^\T\mh_2)^2} = \frac{10\times25}{5+10\times9} = 2.63\), that is 4.2 dB. When the SNR grows, it tends to \(\frac{\|\mh_1\|^4}{(\mh_1^\T\mh_2)^2} = \frac{25}{9} = 2.78\): the matched filter is limited by the interference.</li>
<li>\(10\bigl(5-\frac{10\times9}{1+10\times2}\bigr) = 10(5-4.29) = 7.14\), that is 8.5 dB. MMSE beats zero-forcing (7.0 dB), which beats the matched filter (4.2 dB). Without interference, stream 1 would get \(\SNR\|\mh_1\|^2 = 50\), that is 17 dB: the aligned columns cost 8.5 dB even to the best linear receiver.</li>
</ol>"""},
  {"title": "Two streams, one antenna",
   "body": r"""<p>Two Gaussian streams of power \(P\) reach a single antenna: \(y = h_1x_1+h_2x_2+z\), with \(z\sim\CN{0}{\sigma^2}\) and \(\SNR = P/\sigma^2\).</p>
<ol class="tex-list enum-lower-alpha enum-paren">
<li>Can zero-forcing separate the two streams? Why?</li>
<li>MMSE-SIC decodes \(x_1\) first, treating \(x_2\) as noise, then subtracts it and decodes \(x_2\). Give the SINR of each stage, and show that the sum of the two rates is \(\log\bigl(1+\SNR(|h_1|^2+|h_2|^2)\bigr)\).</li>
<li>Compute the two rates for \(|h_1|^2 = |h_2|^2 = 1\) at \(\SNR = 10\) dB. What changes if \(x_2\) is decoded first?</li>
</ol>""",
   "solution": r"""<ol class="tex-list enum-lower-alpha enum-paren">
<li>No. With one antenna, the received space has one dimension, and the null space of \(h_2\) is \(\{0\}\): nulling \(x_2\) also removes \(x_1\). Zero-forcing needs \(\nr\ge\nt\).</li>
<li>Stage 1: \(\mathrm{SINR}_1 = \frac{\SNR|h_1|^2}{1+\SNR|h_2|^2}\). Stage 2, without interference: \(\SNR|h_2|^2\). The sum of the rates is \(\log\frac{1+\SNR|h_1|^2+\SNR|h_2|^2}{1+\SNR|h_2|^2}+\log(1+\SNR|h_2|^2) = \log\bigl(1+\SNR(|h_1|^2+|h_2|^2)\bigr)\), which is \(\log\det(\Id+\SNR\,\mh\mh^\H)\) for \(\mh = [h_1,\ h_2]\): the capacity without CSIT.</li>
<li>Stage 1: \(\log(1+\frac{10}{11}) = 0.93\) bit/s/Hz. Stage 2: \(\log 11 = 3.46\) bits/s/Hz. Total: \(\log 21 = 4.39\) bits/s/Hz. Decoding \(x_2\) first swaps the two rates and keeps the total. If the two streams come from two different users, these are the two corners of the capacity region of the multiple-access channel (Lecture 5).</li>
</ol>"""},
  {"title": "Diversity of zero-forcing",
   "body": r"""<p>A receiver with \(\nr\) antennas separates \(\nt\le\nr\) streams by zero-forcing over an i.i.d. Rayleigh channel. The SNR of stream \(k\) is \(\SNR_{\mathrm{zf},k} = \SNR\,\|\bar\mU_k^\H\mh_k\|^2\), where the columns of \(\bar\mU_k\) are an orthonormal basis of the null space of the other columns of \(\mH\).</p>
<ol class="tex-list enum-lower-alpha enum-paren">
<li>What is the dimension of this null space?</li>
<li>Explain why \(\|\bar\mU_k^\H\mh_k\|^2\) is a sum of \(\nr-\nt+1\) independent exponential variables, and deduce the diversity of each stream. Give it for \(\nt = 2\) and \(\nr = 2\), 3 and 4.</li>
<li>A base station with 64 antennas receives 8 streams by zero-forcing. What is the diversity of each stream, and how does it compare with a single stream received by 64 antennas?</li>
</ol>""",
   "solution": r"""<ol class="tex-list enum-lower-alpha enum-paren">
<li>The other \(\nt-1\) columns span a subspace of dimension \(\nt-1\) (with probability 1), so the null space has the dimension \(\nr-\nt+1\).</li>
<li>\(\mh_k\) is independent of the other columns, hence of \(\bar\mU_k\), and its distribution \(\CN{\mZero}{\Id}\) is invariant by rotation. So \(\bar\mU_k^\H\mh_k\) has \(\nr-\nt+1\) i.i.d. \(\CN{0}{1}\) entries, and its squared norm is a sum of \(\nr-\nt+1\) independent exponential variables: each stream behaves like a SIMO channel with \(\nr-\nt+1\) antennas, with the diversity \(\nr-\nt+1\). For \(\nt = 2\): 1, 2 and 3.</li>
<li>\(64-8+1 = 57\), against 64 for a single stream: with many more antennas than streams, zero-forcing costs little diversity (and, at high SNR, little power). This is why massive MIMO base stations use linear receivers (Lecture 6).</li>
</ol>"""},
  {"title": "Radius of the sphere decoder",
   "body": r"""<p>The noise \(\mz\in\CC^n\) is \(\CN{\mZero}{\sigma^2\Id}\), and the sphere decoder keeps the transmitted point inside its sphere with the probability \(1-\beta(\rho)\), where \(\beta(\rho) = \Prob{\|\mz\|^2>\rho^2}\).</p>
<ol class="tex-list enum-lower-alpha enum-paren">
<li>For \(n = 1\), show that \(\beta(\rho) = e^{-\rho^2/\sigma^2}\), and find \(\rho\) for \(\beta = 10^{-2}\).</li>
<li>For \(n = 2\), \(\beta(\rho) = e^{-a}(1+a)\) with \(a = \rho^2/\sigma^2\). Check that \(\rho\approx2.6\,\sigma\) gives \(\beta\approx10^{-2}\).</li>
<li>For \(n = 8\), \(\beta = 10^{-2}\) needs \(\rho\approx4\,\sigma\). Why does the radius grow with \(n\), and what does this imply for the complexity?</li>
</ol>""",
   "solution": r"""<ol class="tex-list enum-lower-alpha enum-paren">
<li>\(|z|^2\) is exponential with the mean \(\sigma^2\): \(\Prob{|z|^2>\rho^2} = e^{-\rho^2/\sigma^2}\). For \(10^{-2}\), \(\rho^2 = \sigma^2\ln100 = 4.6\,\sigma^2\), so \(\rho = 2.15\,\sigma\).</li>
<li>\(a = 2.6^2 = 6.76\) gives \(e^{-6.76}\times7.76 = 0.0090\), about \(10^{-2}\) (the exact value, \(10^{-2}\), is reached at \(\rho = 2.58\,\sigma\)).</li>
<li>\(\EE\{\|\mz\|^2\} = n\sigma^2\): the noise vector gets longer as the dimension grows, so the radius must grow at least like \(\sqrt n\,\sigma\). The volume of the sphere grows like \(\rho^{2n}\), and so does the number of constellation points it holds, unless the SNR is high: the work grows exponentially with \(n\). This is why detectors with a fixed complexity (K-best) or linear ones take over for many streams.</li>
</ol>"""},
 ],
}
