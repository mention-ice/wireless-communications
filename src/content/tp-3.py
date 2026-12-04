# Content of the TP3 page. Run by build.py (it only reads the PAGE dict).
# The notebook files/Lab4_linear_receivers.ipynb is Lab 4 of the course folder (student version), with a new title,
# the due date, the slip of its introduction fixed (part 1 is uncoded) and Part 2 marked optional. Solutions stay in
# the course folder.

PAGE = {
 "summary_title": "How the session runs",
 "summary": [
  r"Detection of \(n\) streams over an \(n\times n\) Rayleigh channel without channel code: zero-forcing, MMSE, ZF-SIC and MMSE-SIC against a sphere decoder (maximum likelihood), in block error rate, for \(n = 2\), 4 and 8 and 4- to 64-QAM. Lecture 4, put to work.",
  r"Sections 0 to 3: QAM with Gray labeling, the receivers (you write the ZF and MMSE filters and the hard linear detector) and the sphere decoder, which is given. Section 4: complete the simulation and run it, then answer Q1 and Q2 with your curves.",
  r"Task T1: apply the same receivers to the Golden code of TP2, for 4-, 16- and 64-QAM, with the sphere decoder for comparison.",
  r"Part 2 is optional: a convolutional code with a soft Viterbi decoder, fed with the log-likelihood ratios of the linear receivers and of a coded SIC (Q3, Q4 and T2).",
  r"Bring your laptop with Python (NumPy, Matplotlib) and Jupyter: the session is in two classrooms, EC.001 and EC.002, not in a computer room. Upload the notebook, completed and run, on Edunao by Friday 15 January 2027.",
 ],
 "files": [
  {"path": "files/Lab4_linear_receivers.ipynb", "name": "TP3 notebook (Lab 4)"},
  {"path": "files/lecture-4-notes.pdf", "name": "Lecture 4 notes"},
 ],
 "notes_html": "content/tp-3-notes.html",
}
