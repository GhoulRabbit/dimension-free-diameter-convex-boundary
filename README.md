# Dimension-free diameter bounds for manifolds with nonnegative Ricci curvature and uniformly convex boundary

Zirun Nie · Qiuzhen College, Tsinghua University · Version 1.0, 26 December 2026

[Paper](paper.pdf) · [Source](paper.tex) · [Checksums](SHA256SUMS)

Under nonnegative Ricci curvature and boundary principal curvatures at least one, we improve an O(√n) diameter bound to a strict bound below four in every dimension and find the sharp joint limit for small inradius.

Yan and Zhu settled Li’s compactness conjecture. This paper asks for quantitative bounds on diameter. The optimal dimension-independent constant is still open.

## Verification

Compile paper.tex with XeLaTeX until the references stabilize. The fonts are Times New Roman and TeX Gyre Termes Math. The paper gives mathematical proofs. This version does not include a Lean formalization.

Run `python check_polynomials.py` with Python 3 to check all polynomial signs in the local perturbation argument by exact arithmetic.

## Problem and version links

[Fujitani, equation (15), following Li’s Conjecture 1.3 and its solution by Yan and Zhu](https://arxiv.org/pdf/2611.04866#page=8) · [Paper page](https://ghoulrabbit.github.io/dimension-free-diameter-convex-boundary/) · [Version 1.0](https://github.com/GhoulRabbit/dimension-free-diameter-convex-boundary/tree/v1.0) · [Citation](CITATION.cff)

Is the diameter of a complete manifold with nonnegative Ricci curvature and uniformly convex boundary bounded independently of dimension? We assume connectedness and smooth nonempty boundary, in dimension at least two. As n tends to infinity and r tends to zero, the largest possible diameter with inradius at most r is asymptotic to π√(1 − exp(−nr)). Strictly convex balls with positive Ricci curvature attain this asymptotic. In every dimension at least three there are arbitrarily small perturbations of the unit ball with diameter greater than two.

非负 Ricci 曲率、边界主曲率至少为一时，直径有没有与维数无关的上界？直径严格小于四。维数 n 趋于无穷、内半径上限 r 趋于零时，直径上确界等价于 π√(1−exp(−nr))，对 nr 的极限没有要求。

Zirun Nie. Dimension-free diameter bounds for manifolds with nonnegative Ricci curvature and uniformly convex boundary. Preprint, version 1.0, 26 December 2026. https://github.com/GhoulRabbit/dimension-free-diameter-convex-boundary/tree/v1.0
