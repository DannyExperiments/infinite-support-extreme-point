# Q3450: an infinite-support extreme point in a combinatorial Banach space

## Source and scope

Sebastian Jachimek, *Combinatorial Banach Spaces*, University of Wrocław, [official thesis, Chapter 4, printed p. 65, PDF p. 67](https://bip.uni.wroc.pl/download/attachment/50013/rozprawa-doktorska-s_jachimek.pdf#page=67), paragraph after Problem 4.0.1: “we do not know whether each extreme point in related combinatorial spaces is necessarily finitely supported.” The paragraph discusses noncompact hereditary families. This packet answers that exact finite-support subquestion, not the broader request in Problem 4.0.1 to describe the entire extreme set for every family.

The answer is **no**, even for a positive vector with every coordinate nonzero, and with the proof using only finite norm-attaining constraints.

## Construction and proof

Index the coordinates by (n,j) with n≥1 and j∈{0,1,2}, identifying (n,j) with 3(n−1)+j+1 in N. Let E_n be the three coordinates in block n. For every n and every two-element subset P of E_n define the finite set

    F(n,P) = {(i,0): 1≤i<n} ∪ P.

Let F consist of all subsets of all the F(n,P). It is hereditary, consists of finite sets, and contains every singleton because each coordinate belongs to some pair in its block. The family is not compact in the product topology: choosing any one P in each block makes F(n,P) converge pointwise to the infinite set {(i,0):i≥1}, which is not in F.

Define x_(n,j)=2^{−n} for all n,j. Since ||u||_F≤||u||_1 on finite sequences and x∈ℓ₁, its truncations converge in X_F. Every generating set F(n,P) has x-sum

    ∑_{i=1}^{n−1}2^{−i} + 2·2^{−n} = 1,

so by positivity and heredity ||x||_F=1. Evaluation of each coordinate is continuous since its singleton is in F. The norm formula extends to the completion: each signed finite sum in the formula is bounded by the norm and extends continuously; conversely, their supremum gives the norm by c00 approximation. This also shows that if all coordinates of an element vanish, the element is zero.

Suppose x+h and x−h are in the unit ball. For each F(n,P), the two inequalities for its sums of absolute values imply

    1 ± ∑_{t∈F(n,P)} h_t ≤ 1,

since |s|≥s for every real s. Thus every such h-sum is zero. For n=1 the three pair equations h_(1,j)+h_(1,k)=0 imply every entry of block 1 is zero (subtract to obtain equality of all three entries, then use any pair). More generally, if all earlier blocks are zero, the prefix sum in F(n,P) vanishes, and exactly the same three pair equations force block n to vanish. By induction h=0. Hence x is an extreme point with infinite support.

No infinite support functional or formal limit of constraint equations is needed for extremality. The finite equations through block n already pin all its first 3n coordinates.

## Compact comparison

For contrast, for any compact hereditary family of finite sets the finite-support conclusion does hold. For x∈X_F the function A ↦ ∑_{i∈A}|x_i| on F is continuous: its finite-coordinate truncations converge uniformly because the X_F norms of tails tend to zero. If ||x||=1, and norming sets contained arbitrarily large support indices, choose such sets A_k with an index i_k→∞ in supp x. Pass to a subsequence converging to a finite norming set A in F. Eventually A⊆A_k and i_k∉A. This would make the A_k sum strictly greater than the A sum 1, a contradiction. Thus all norming sets together meet supp x in only finitely many indices. If supp x were infinite, choose one of its coordinates i outside that union. By compactness the clopen subcollection containing i has maximum x-sum strictly below 1. Perturb by ±εe_i for some ε>0 smaller than the resulting uniform gap. Both perturbations stay in the ball, contradicting extremality. The construction uses noncompactness of the family.

## Prior-art check (2026-11-29)

The official deposited thesis is the latest version located. The thesis explicitly states that it found no infinite-support extreme point for the noncompact case. [Beanland–Duncan–Holt–Quigley, *Extreme points for combinatorial Banach spaces*](https://doi.org/10.1017/S0017089518000319) establishes finite support for extreme points of spaces over regular families in Lemma 2.6. [Borodulin-Nadzieja–Farkas–Pelczar-Barwacz, *Geometric duality, perfect graphs, and the Sierpiński space*](https://arxiv.org/abs/2605.14072) uses finite active constraints in its primal extreme-point analysis (Theorem 8.2 and Corollary 8.3). The family here is outside the graph-clique setting: all three pairs in a block are admissible, while the triple is absent. Results describing extreme points of the *dual* balls are not answers to this primal-ball question. Searches by author, exact finite-support wording and related hereditary-family terminology found no explicit earlier example. The proof uses elementary finite active constraints; the construction of the positive infinite-support point and its hereditary family is the part not supplied by the located prior results. See the [priority audit](../audits/PRIORITY.md) for search scope.
