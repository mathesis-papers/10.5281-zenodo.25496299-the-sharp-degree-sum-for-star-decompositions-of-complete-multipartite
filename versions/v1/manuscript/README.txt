The sharp degree sum for star decompositions of complete multipartite graphs
An answer to Juho Lee's question
Haobo Ma and Wenlin Zhang, 2026. CC BY 4.0.

Build with Tectonic 0.17.0 using
    tectonic note.tex
Alternatively, run pdflatex note.tex twice. The bibliography is included.

Run the two code blocks of Appendix A as one Python 3 program using
    python3 verify.py
Keep assertions enabled. No extra packages or input files are needed.
The columns give k, the initial number of part lists, the number after
deletion, and the number requiring explicit scores after Lemma 3.
The expected rows are
    4 411 45 12
    5 240 88 15
    6 649 187 0
    7 1589 372 0
    8 3588 703 0

Sections 2 to 5 prove the classification at k squared minus one, with
27 finite score lists in Appendix A. Section 6 links the Lean results
for sufficiency at k squared, the tripartite obstruction, the bipartite
upper bound and the prescribed-score criterion.
