# Content of the TP4 page. Run by build.py (it only reads the PAGE dict).
# The notebook files/TP4_multiuser_massive_mimo.ipynb is built by build_tp4.py (kept privately, with the solutions, in the
# project files) from Lab 5 and Lab 6 of the course folder: Part 1 of Lab 5, Part II of Lab 6 with its code given,
# a new Part 3 on the TP1 recordings of the class, and Part 2 of Lab 5 as a bonus.
# files/tp4-class-synthetic.zip comes from tools/room_class_synthetic.py (30 seats in the room model of TP1).

PAGE = {
 "summary_title": "How the session runs",
 "summary": [
  r"Lectures 5 and 6, put to work. Part 1 (Lab 5): two users send to a base station with \(n_r\) antennas. You write the TDMA rates and compare TDMA, zero-forcing SDMA and the capacity of the multiple-access channel, in sum, per-user and symmetric rates (Q1 to Q3).",
  r"Part 2 (Lab 6, Part II): the uplink of a massive MIMO cell whose pilots are reused by six neighbouring cells. The code is given: run it, and read how the pilot length, the number of users \(K\) and the number of antennas \(M\) set the rates of maximum ratio and zero-forcing combining (Q4).",
  r"Part 3: sounding 1 of every seat, recorded in TP1, makes one array of microphones, one per seat, spread over the room. Average the gains of \(N\) seats and watch the channel harden as \(N\) grows, as Lecture 6 predicts (Q5 to Q7). Without the recordings of the class, use the synthetic class of the ZIP file below.",
  r"Bonus: Part 2 of Lab 5, the same comparison as Part 1 with \(K\) users.",
  r"Bring your laptop with Python (NumPy, Matplotlib) and Jupyter. Upload the notebook, completed and run, on Edunao by Monday 18 January 2027.",
 ],
 "files": [
  {"path": "files/TP4_multiuser_massive_mimo.ipynb", "name": "TP4 notebook (Labs 5 and 6, and the class array)"},
  {"path": "files/tp4-class-synthetic.zip", "name": "Synthetic class: 30 seats, for Part 3 (ZIP, WAV files)"},
  {"path": "files/lecture-5-notes.pdf", "name": "Lecture 5 notes"},
  {"path": "files/lecture-6-notes.pdf", "name": "Lecture 6 notes"},
 ],
 "notes_html": "content/tp-4-notes.html",
}
