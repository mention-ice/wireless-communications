# Content of the TP1 page. Run by build.py (it only reads the PAGE dict).
# The notebook files/Lab1_mimo_capacity_outage.ipynb is Lab 1 of the course folder (Parts 1 and 2) with Part 0 (record the room, look,
# listen) and Part 3, the classroom as a fading channel. Parts 0 and 3 and their solution are made by build_tp1.py in the notes sources
# (tp1/, kept private because it holds the solutions); the synthetic recordings by tools/room_synthetic.py.
# The recording procedure is in content/tp-1-notes.html and in section 0.1 of the notebook: keep them in step.

PAGE = {
 "summary_title": "How the session runs",
 "summary": [
  r"First 20 minutes, all together (Part 0 of the notebook): the teacher sounds the room three times with Bit2Noisy, and you record each sounding with your laptop or your phone, as explained below. Then you look at the fading at your own seat and you listen to it: bring earphones.",
  r"Then Parts 1 and 2 of the notebook: the capacity of MIMO channels, waterfilling, the outage probability and the diversity gain, by simulation.",
  r"Part 3, the classroom as a fading channel, comes back to your three recordings: how fast you can signal in this room, its Rayleigh fading, its outage and the diversity of two microphones. Start it in class if you have time, and finish it at home.",
  r"Fill in the missing code (marked <code>?????</code>) and answer the questions in the notebook. Upload it with your three WAV files on Edunao within one week, by Monday 14 December 2026.",
  r"You need Python with NumPy and Matplotlib, and Jupyter. The formulas are in the notes of Lecture 2.",
 ],
 "files": [
  {"path": "files/Lab1_mimo_capacity_outage.ipynb", "name": "TP1 notebook (Lab 1)"},
  {"path": "files/tp1-room-synthetic.zip", "name": "Synthetic recordings (9 WAV files)"},
  {"path": "files/lecture-2-notes.pdf", "name": "Lecture 2 notes"},
 ],
 "links": [
  {"url": "https://mention-ice.github.io/Bit2Noisy/?view=lab", "name": "Bit2Noisy, Lab view"},
 ],
 "notes_html": "content/tp-1-notes.html",
}
