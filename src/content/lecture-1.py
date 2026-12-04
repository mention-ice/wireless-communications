# Content of the Lecture 1 page. Run by build.py (it only reads the PAGE dict).
# Math is MathJax: inline \( \), display \[ \]. Macros are in build.py (the notation of the slides).
PAGE = {
 # The notes are a draft that the lecturer reviews: the text that is not on the slides is shown with a bar.
 "draft": True,
 "summary": [
  r"A signal of bandwidth \(W\) has \(W\) complex degrees of freedom per second. Sampled at this rate, the band-limited Gaussian channel becomes \(y[i] = x[i] + \tilde z[i]\), with a signal energy \(P/W\) and a noise energy \(N_0\) per sample: \(\SNR = \frac{P}{N_0W}\).",
  r"The capacity \(C = \max_{p(x)} I(X;Y)\) is the largest rate, in bits per channel use, at which communication is reliable. Counted in bits/s/Hz, it is the spectral efficiency. Since turbo codes (1993), LDPC and polar codes, practical codes come within a fraction of a dB of it: capacity is a design target.",
  r"AWGN channel: \(C_{\mathrm{awgn}} = \log(1+\SNR)\) bits/s/Hz, that is \(C = W\log\bigl(1+\frac{P}{N_0W}\bigr)\) bits per second.",
  r"Low SNR, power-limited: \(C\approx\frac{P}{N_0}\log e\), set by the power and insensitive to the bandwidth. Voyager 1, one light-day away, receives \(P/N_0\approx 1.2\) kHz and can never exceed 1.8 kbit/s; any link needs \(E_b/N_0 > \ln 2\), that is \(-1.59\) dB.",
  r"High SNR, bandwidth-limited: \(C\approx W\log\frac{P}{N_0W}\), linear in the bandwidth and logarithmic in the power: 3 dB buy one more bit per channel use. This is why Wi-Fi 7 doubled its band to 320 MHz.",
  r"Rates grew mostly through degrees of freedom. \(W_s\) parallel sub-channels with equal power give \(C = W\,W_s\log\bigl(1+\frac{P}{N_0WW_s}\bigr)\): what counts is \(W' = W\,W_s\), from the spectrum, from antennas, or from more cells. From 802.11g to Wi-Fi 7, the degrees of freedom grew 128 times and the bits per degree of freedom 3.3 times.",
  r"When the sub-channels are unequal, the best power allocation is waterfilling: \(P_j^* = \bigl(\frac{1}{\mu}-\frac{\sigma^2}{\lambda_j}\bigr)^+\), with \(\mu\) such that \(\sum_j P_j^* = P\). At high power it is close to equal power; at low power everything goes to the strongest sub-channel.",
 ],
 "files": [
  {"path": "files/lecture-1-notes.pdf", "name": "Lecture notes"},
 ],
 "notes_html": "content/lecture-1-notes.html",
 "contents": [
  ["1.1", "The communication problem"],
  ["1.2", "Degrees of freedom of a signal"],
  ["1.3", "Shannon's capacity: the ultimate limit"],
  ["1.4", "The road to higher data rates"],
  ["1.5", "Power allocation among sub-channels: waterfilling"],
 ],
 "quiz": [
  {"q": r"A baseband signal occupies a band of \(W = 20\) MHz. How many complex degrees of freedom does it have per second?",
   "opts": ["10 million", "20 million", "40 million", "it depends on the transmit power"], "key": "B"},
  {"q": r"A channel has a transmit power \(P\), a noise power spectral density \(N_0\) and a bandwidth \(W\). After sampling at \(W\) symbols per second, the signal-to-noise ratio per sample is…",
   "opts": [r"\(P/N_0\)", r"\(PW/N_0\)", r"\(P/(N_0W)\)", r"\(P/(N_0W^2)\)"], "key": "C"},
  {"q": r"What does the capacity \(C\) of a channel say?",
   "opts": ["It is the largest rate at which the error probability can be made as small as we want, with long enough codes.",
            "It is the rate of the largest constellation that the receiver can detect without coding.",
            "It is the rate above which not a single bit gets through.",
            "It is the number of bits per channel use that arrive without error when no code is used."], "key": "A"},
  {"q": r"Which of these codes have been proved to reach the capacity of channels with a binary input?",
   "opts": ["turbo codes (1993)", "convolutional codes (1955)", "Reed–Solomon codes (1960)", "polar codes (2009)"], "key": "D"},
  {"q": r"An AWGN channel has \(\SNR = 15\). What is its capacity?",
   "opts": ["15 bits/s/Hz", r"\(\log 15\approx 3.9\) bits/s/Hz", "8 bits/s/Hz", "4 bits/s/Hz"], "key": "D"},
  {"q": r"A system works at high SNR. Its transmit power is doubled, 3 dB more. Its capacity…",
   "opts": [r"grows by about one bit per channel use, that is \(W\) bits per second", "doubles", "grows by about 3 bits per channel use", "does not change"], "key": "A"},
  {"q": r"A system works at low SNR. Its bandwidth is doubled, with the same power \(P\). Its capacity…",
   "opts": ["doubles", "is halved, since the SNR is halved", r"hardly changes: it stays close to \(\frac{P}{N_0}\log e\)", "grows by one bit per channel use"], "key": "C"},
  {"q": r"Voyager 1 is received on Earth with \(P/N_0\approx 1.2\) kHz. Whatever its bandwidth, its rate cannot exceed…",
   "opts": ["1.2 kbit/s", "160 bit/s", r"\(1.2\times\log e\approx 1.8\) kbit/s", r"any limit: the capacity grows without bound with \(W\)"], "key": "C"},
  {"q": r"A link has a spectral efficiency of 4 bits/s/Hz in a band of 20 MHz. What is its rate?",
   "opts": ["5 Mbit/s", "24 Mbit/s", "160 Mbit/s", "80 Mbit/s"], "key": "D"},
  {"q": r"At high SNR, a transmitter with total power \(P\) replaces one channel of band \(W\) by \(W_s = 4\) parallel sub-channels of band \(W\), with equal power. With \(\SNR = \frac{P}{N_0W}\), its capacity becomes…",
   "opts": [r"\(W\log(1+4\,\SNR)\): two more bits per channel use", r"\(4W\log(1+\SNR/4)\): almost four times as large", "exactly four times as large", "the same: each sub-channel has only a quarter of the power"], "key": "B"},
  {"q": r"Wi-Fi 7 sends 3 920 data subcarriers in 320 MHz, with 4096-QAM, a code of rate \(5/6\) and one OFDM symbol every \(13.6~\mu\text{s}\). What is the rate of one stream?",
   "opts": ["3.46 Gbit/s", "2.88 Gbit/s", "23 Gbit/s", "1.20 Gbit/s"], "key": "B"},
  {"q": r"A 5G NR carrier of 100 MHz has 3 276 subcarriers, and sends 28 000 OFDM symbols per second on each. How many of its 100 million degrees of freedom per second does it use?",
   "opts": ["about 9 million", "about 92 million", "all 100 million", "about 330 million"], "key": "B"},
  {"q": r"In waterfilling, a sub-channel gets no power when…",
   "opts": [r"its gain \(\lambda_j\) is below the average gain", r"the total power \(P\) is below the noise variance \(\sigma^2\)", r"its floor \(\sigma^2/\lambda_j\) is above the water level \(1/\mu\)", "never: every sub-channel gets some power"], "key": "C"},
  {"q": r"Two sub-channels have \(\sigma^2 = 1\), \(\lambda_1 = 1\) and \(\lambda_2 = \frac13\), and the total power is \(P = 4\). The waterfilling allocation \((P_1^*, P_2^*)\) is…",
   "opts": [r"\((2,\ 2)\)", r"\((4,\ 0)\)", r"\((3.5,\ 0.5)\)", r"\((3,\ 1)\)"], "key": "D"},
 ],
 "exercises": [
  {"title": "A band of 20 MHz",
   "body": r"""<p>A link has a bandwidth \(W = 20\) MHz and a signal-to-noise ratio \(\SNR = \frac{P}{N_0W}\) of 20 dB.</p>
<ol class="tex-list enum-lower-alpha enum-paren">
<li>What is its capacity, in Mbit/s?</li>
<li>The operator wants twice this rate in the same band. By how many dB must the transmit power grow?</li>
<li>Instead, the band is doubled to 40 MHz, with the same power. What is the new capacity?</li>
<li>Is this link in the low SNR regime (power-limited) or in the high SNR regime (bandwidth-limited)?</li>
</ol>""",
   "solution": r"""<ol class="tex-list enum-lower-alpha enum-paren">
<li>\(\SNR = 100\), so \(C = 20\log(101) = 20\times 6.66 = 133\) Mbit/s.</li>
<li>Twice the rate needs \(\log(1+\SNR') = 2\log(1+\SNR)\), that is \(1+\SNR' = (1+\SNR)^2 = 10201\). So \(\SNR' = 10200\), or 40.1 dB: 20 dB more, a hundred times the power.</li>
<li>The same power in twice the band halves the SNR: \(\SNR = 50\) and \(C = 40\log(51) = 40\times 5.67 = 227\) Mbit/s. The rate is multiplied by 1.7 at no cost in power.</li>
<li>High SNR, so bandwidth-limited. Power buys bits logarithmically, bandwidth buys them almost linearly.</li>
</ol>"""},
  {"title": "The wideband limit and the energy per bit",
   "body": r"""<ol class="tex-list enum-lower-alpha enum-paren">
<li>Show that \(C(W) = W\log\bigl(1+\frac{P}{N_0W}\bigr)\) increases with \(W\), and that it tends to \(\frac{P}{N_0}\log e\) when \(W\to\infty\).</li>
<li>A system sends \(R\) bits per second with a power \(P\): it spends \(E_b = P/R\) joules per bit. Deduce from (a) that reliable communication needs \(\frac{E_b}{N_0} > \ln 2\), that is \(-1.59\) dB, whatever the bandwidth.</li>
</ol>""",
   "solution": r"""<ol class="tex-list enum-lower-alpha enum-paren">
<li>Let \(a = P/N_0\) and \(x = a/W\), so that \(C = a\,\frac{\log(1+x)}{x}\). The derivative with respect to \(W\) is
\[\frac{\mathrm{d}C}{\mathrm{d}W} = \log(1+x) - \frac{x}{1+x}\log e \ \ge\ 0,\]
because \(\ln(1+x)\ge\frac{x}{1+x}\) for \(x\ge 0\). So \(C\) increases with \(W\). When \(W\to\infty\), \(x\to 0\) and \(\frac{\log(1+x)}{x}\to\log e\): the capacity tends to \(\frac{P}{N_0}\log e\) and never exceeds it.</li>
<li>Reliable communication needs \(R < C(W) < \frac{P}{N_0}\log e\). Hence \(\frac{E_b}{N_0} = \frac{P}{RN_0} > \frac{1}{\log e} = \ln 2\approx 0.693\), which is \(10\log_{10}(0.693) = -1.59\) dB. Bandwidth alone cannot replace energy.</li>
</ol>"""},
  {"title": "Voyager 1, ten years on",
   "body": r"""<p>Today Voyager 1 is 25.9 billion km away. It is received with \(P/N_0\approx 1.2\) kHz and sends 160 bit/s, that is \(E_b/N_0 = 8.9\) dB (Section 1.4 of the notes). In 2036 it will be about 31 billion km away, with the same transmitter and the same antennas.</p>
<ol class="tex-list enum-lower-alpha enum-paren">
<li>By how many dB will the received power have dropped?</li>
<li>Keeping the same \(E_b/N_0\), which rate can it then send?</li>
<li>Would a wider band help? What would?</li>
</ol>""",
   "solution": r"""<ol class="tex-list enum-lower-alpha enum-paren">
<li>In free space the received power falls as \(1/d^2\): \(20\log_{10}\frac{31}{25.9} = 1.6\) dB.</li>
<li>\(E_b/N_0 = \frac{P}{N_0R}\) is fixed, so the rate is proportional to the power: \(R = 160\times\bigl(\frac{25.9}{31}\bigr)^2\approx 112\) bit/s.</li>
<li>Hardly. The link is power-limited: whatever the band, \(R < C < \frac{P}{N_0}\log e\), here \(1.8\times 0.70 = 1.25\) kbit/s. Today it sends 160 bit/s in about 320 Hz, that is 0.5 bit/s/Hz, where the Shannon limit is \(E_b/N_0 > -0.82\) dB; an unlimited band only lowers it to \(-1.59\) dB, less than 1 dB against the 1.6 dB lost. Only more received power helps: a larger antenna on Earth, or several antennas combined.</li>
</ol>"""},
  {"title": "Power or degrees of freedom?",
   "body": r"""<p>A transmitter has a signal-to-noise ratio \(\SNR = \frac{P}{N_0W}\). It can either</p>
<ol class="tex-list enum-lower-roman enum-paren">
<li>multiply its power by 4, or</li>
<li>open \(W_s = 4\) parallel sub-channels of band \(W\), and split its power \(P\) equally among them.</li>
</ol>
<p>Compute the capacity, in bits per second per hertz of the band \(W\), of the original link and of the two options, for \(\SNR = 20\) dB and then for \(\SNR = -10\) dB. Conclude.</p>""",
   "solution": r"""<div class="table-wrap"><table class="tex-table">
<tr class="ht hb"><td class="al-left"></td><td class="al-center">original: \(\log(1+\SNR)\)</td><td class="al-center">(i) \(\log(1+4\,\SNR)\)</td><td class="al-center">(ii) \(4\log(1+\SNR/4)\)</td></tr>
<tr><td class="al-left">\(\SNR = 100\) (20 dB)</td><td class="al-center">6.66</td><td class="al-center">8.65</td><td class="al-center">18.8</td></tr>
<tr class="hb"><td class="al-left">\(\SNR = 0.1\) (\(-10\) dB)</td><td class="al-center">0.138</td><td class="al-center">0.485</td><td class="al-center">0.142</td></tr>
</table></div>
<p>At 20 dB, four times the power adds two bits, whereas four sub-channels multiply the capacity by 2.8. At \(-10\) dB it is the opposite: four times the power multiplies the capacity by 3.5, and four sub-channels add 4 %. At high SNR a system needs degrees of freedom, at low SNR it needs power.</p>"""},
  {"title": "Wi-Fi 6 and Wi-Fi 7 against Shannon",
   "body": r"""<p>In the example of Section 1.4 of the notes, the best mode carries \(\log 1024\times\frac56\) bits per subcarrier and per symbol in Wi-Fi 6, and \(\log 4096\times\frac56\) in Wi-Fi 7. Both send one OFDM symbol every \(13.6~\mu\text{s}\), guard interval of \(0.8~\mu\text{s}\) included: Wi-Fi 6 on 1 960 data subcarriers in 160 MHz, Wi-Fi 7 on 3 920 in 320 MHz.</p>
<ol class="tex-list enum-lower-alpha enum-paren">
<li>On an AWGN channel, what is the smallest SNR at which an ideal code could carry each of these two numbers of bits? How many dB does the gain of 20 % cost?</li>
<li>How many data subcarriers per second does each standard send? Compare with the degrees of freedom of its band.</li>
<li>Where does the gain from 1.20 to 2.88 Gbit/s per stream come from?</li>
</ol>""",
   "solution": r"""<ol class="tex-list enum-lower-alpha enum-paren">
<li>\(\log(1+\SNR) = 8.33\) gives \(\SNR = 2^{8.33}-1\approx 322\), or 25.1 dB. \(\log(1+\SNR) = 10\) gives \(\SNR = 2^{10}-1 = 1023\), or 30.1 dB. The 1.67 extra bits cost 5 dB: 3 dB per bit, as always at high SNR.</li>
<li>Wi-Fi 6 sends \(1960/13.6~\mu\text{s} = 144\) million data subcarriers per second, 90 % of the \(W = 160\) million degrees of freedom per second of its band. Wi-Fi 7 sends 288 million, again 90 % of 320 million. The guard interval takes \(0.8/13.6 = 6\) % of the time, and the pilots and the edges of the band about 4 % of the subcarriers.</li>
<li>The gain is \(2.4 = 2\times 1.2\): twice the degrees of freedom, and 20 % more bits per degree of freedom, for 5 dB more SNR.</li>
</ol>"""},
  {"title": "Waterfilling with three sub-channels",
   "body": r"""<p>Three sub-channels have \(\sigma^2 = 1\) and the gains \(\lambda_1 = 4\), \(\lambda_2 = 1\), \(\lambda_3 = \frac14\).</p>
<ol class="tex-list enum-lower-alpha enum-paren">
<li>For which values of the total power \(P\) is only the strongest sub-channel used? For which values are all three used?</li>
<li>For \(P = 2\), compute the waterfilling allocation and its rate. Compare with equal power.</li>
</ol>""",
   "solution": r"""<ol class="tex-list enum-lower-alpha enum-paren">
<li>The floors \(\sigma^2/\lambda_j\) are \(\frac14\), \(1\) and \(4\). The water reaches the second floor when \(P = 1-\frac14 = \frac34\), and the third one when \(P = (4-\frac14)+(4-1) = 6.75\). So only the strongest sub-channel is used for \(P\le\frac34\), and all three for \(P > 6.75\).</li>
<li>\(P = 2\) is between the two: two sub-channels are used, and the level is \(\frac12\bigl(2+\frac14+1\bigr) = 1.625\). Hence \(P_1^* = 1.375\), \(P_2^* = 0.625\), \(P_3^* = 0\), and the rate is
\[\log(1+1.375\times 4)+\log(1+0.625) = \log(6.5)+\log(1.625) = 3.40 \text{ bits}.\]
With \(P/3\) on each sub-channel, the rate is \(\log\bigl(1+\tfrac83\bigr)+\log\bigl(1+\tfrac23\bigr)+\log\bigl(1+\tfrac16\bigr)\), that is \(1.87+0.74+0.22 = 2.83\) bits: waterfilling gains 0.57 bit, or 20 %.</li>
</ol>"""},
  {"title": "Equal power at high power",
   "body": r"""<p>Two sub-channels have the floors \(a = \sigma^2/\lambda_1\) and \(b = \sigma^2/\lambda_2\), with \(a < b\), and the power \(P > b-a\) is large enough for both to be used.</p>
<ol class="tex-list enum-lower-alpha enum-paren">
<li>Show that the waterfilling rate is \(C_{\mathrm{wf}} = \log\frac{\ell^2}{ab}\), where \(\ell = \frac12(P+a+b)\) is the water level.</li>
<li>Show that equal power loses \(C_{\mathrm{wf}}-C_{\mathrm{eq}} = -\log\bigl(1-\frac{d^2}{\ell^2}\bigr)\), where \(d = \frac12(b-a)\).</li>
<li>Evaluate this loss for the example of the notes (\(a = \frac12\), \(b = 2\)) with \(P = 10\). What happens when \(P\to\infty\)?</li>
</ol>""",
   "solution": r"""<ol class="tex-list enum-lower-alpha enum-paren">
<li>The powers are \(P_1^* = \ell-a\) and \(P_2^* = \ell-b\), and they sum to \(P\). So \(C_{\mathrm{wf}} = \log\bigl(1+\frac{\ell-a}{a}\bigr)+\log\bigl(1+\frac{\ell-b}{b}\bigr) = \log\frac{\ell}{a}+\log\frac{\ell}{b}\).</li>
<li>With \(P/2\) on each sub-channel, \(C_{\mathrm{eq}} = \log\frac{(a+P/2)(b+P/2)}{ab}\). Since \(a+\frac P2 = \ell-d\) and \(b+\frac P2 = \ell+d\), this is \(\log\frac{\ell^2-d^2}{ab}\), and the difference is \(\log\frac{\ell^2}{\ell^2-d^2}\).</li>
<li>\(\ell = 6.25\) and \(d = 0.75\): the loss is \(-\log(1-0.0144) = 0.021\) bit, out of 5.29. When \(P\to\infty\), \(\ell\) grows like \(P/2\) and the loss vanishes like \(1/P^2\): at high power, equal power is near-optimal.</li>
</ol>"""},
 ],
}
