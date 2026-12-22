# The sharp degree sum for star decompositions of complete multipartite graphs. An answer to Juho Lee’s question

**Authors:** Haobo Ma, Wenlin Zhang

We answer Juho Lee’s question (arXiv:2611.24973v1, §6(i), p. 12) affirmatively by orienting complete multipartite graphs with adjacent degree sums at least k² to obtain star decompositions with sizes k and k+1 for every integer k ≥ 4. We classify all failures one unit below this threshold. Lee’s tripartite example is the only one for k ≥ 5, and his table for k = 4 gives the sole additional graph. The proof combines half-degree rounding, cyclic allocation, parity and a finite check.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25496300](https://doi.org/10.5281/zenodo.25496300)
- Concept DOI: [https://doi.org/10.5281/zenodo.25496299](https://doi.org/10.5281/zenodo.25496299)
- License: CC-BY-4.0
- Version: 1
- Mathesis record: [lee-2026-multipartite-star-decomposition](https://mathesis-omega-research.apps.chrono-ai.fun/papers/lee-2026-multipartite-star-decomposition?version=1)

## How to cite

Haobo Ma, Wenlin Zhang (2026). The sharp degree sum for star decompositions of complete multipartite graphs. An answer to Juho Lee’s question. Mathesis, version 1. https://doi.org/10.5281/zenodo.25496300

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/f6d6a7e11b5d914e9591a32f5f6f939bc32496c7/D5/S3/Combinatorics/Graph/StarDecompositions/LeeThreshold.lean) | No public receipt |
| Lemma (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/f6d6a7e11b5d914e9591a32f5f6f939bc32496c7/D5/S3/Combinatorics/Graph/StarDecompositions/LeeThreshold.lean) | No public receipt |
| Lemma (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/f6d6a7e11b5d914e9591a32f5f6f939bc32496c7/D5/S3/Combinatorics/Graph/StarDecompositions/LeeThreshold.lean) | No public receipt |
| Corollary (s4) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/f6d6a7e11b5d914e9591a32f5f6f939bc32496c7/D5/S3/Combinatorics/Graph/StarDecompositions/LeeThreshold.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
