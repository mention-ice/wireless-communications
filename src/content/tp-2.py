# Content of the TP2 page. Run by build.py (it only reads the PAGE dict).
# The notebook files/Lab2_space_time_multiplexing.ipynb is the student version of Lab 2 of the course folder, revised
# on 17 December 2026 (predictions, encoder and power checks, faster decoders, slopes). It is generated together with
# its solution, which is not in this repository.

PAGE = {
 "summary_title": "How the session runs",
 "summary": [
  r"Six transmission schemes over a \(2\times2\) Rayleigh channel, compared at the same spectral efficiency: SVD precoding with CSIT (two streams, or the best subchannel only), spatial multiplexing with ML detection, the Alamouti code, the Golden code and the repetition code. No channel code: hard decisions, bit and packet error rates.",
  r"Parts 1 to 4: symbol rate, spectral efficiency, the QAM modulator and the channel, then your predictions: the diversity of each scheme, with the rank criterion of Lecture 3, and two bets. Part 5: the encoders and decoders, with the Alamouti codeword to write. Part 6 checks that every scheme sends the same power.",
  r"Part 7 runs the comparison at 4 bits per channel use and measures the slope of each curve; Part 8, the main part, at 8 bits per channel use, with simulations that you write from those of Part 5. Answer the questions of Parts 7 and 8 with your curves: they are what you predicted, or not.",
  r"Fill in the missing code (marked with question marks) and answer the questions in the notebook. Upload the notebook, completed and run, on Edunao by Monday 4 January 2027.",
  r"You need Python with NumPy and Matplotlib, and Jupyter. The formulas are in the notes of Lecture 3 (symbol rate, Alamouti code, rank criterion) and Lecture 2 (SVD and parallel channels).",
 ],
 "files": [
  {"path": "files/Lab2_space_time_multiplexing.ipynb", "name": "TP2 notebook (Lab 2)"},
  {"path": "files/lecture-3-notes.pdf", "name": "Lecture 3 notes"},
  {"path": "files/lecture-2-notes.pdf", "name": "Lecture 2 notes"},
 ],
 "notes_html": "content/tp-2-notes.html",
}
