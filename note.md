# Packing progressions across a finite cut in Erdős problem 195

Lidia López Sanz · Research note · 22 December 2026

A progression in an order means distinct terms $a,a+d,\ldots$ in that order, with either sign of $d$. We write 3AP and 4AP for lengths three and four. All intervals below are integer intervals. [Problem 195](https://erdosproblemaday.com/problem/195) asks for the longest length forced in every one-sided listing of $\mathbb Z$ without repetition. The possibilities are 3 and 4. We give a **partial result**. We do not decide whether a listing avoiding length four exists.

## The finite theorem

Take any word $P$ of $m$ distinct integers. Suppose it contains $[-r,r]$ for a positive integer $r$. Append **any** linear order of the unused integers in $[-m^{100},m^{100}]$, called the tail. The values in $P$ can be arbitrarily large. We impose no condition of extendibility to a listing of all integers.

Let $k$ be the least power of two at least $100\log(4m/r)$ (natural logarithm). Take any interval $I$ of $6k$ consecutive integers inside $[-r,r]$, and write $t$ for the position in $P$ by which all of $I$ first appear (positions start at one).

Form a family of three-element sets using two rules.

* Include the three entries of each tail 3AP.
* For every 4AP $(a,b,c,d)$ with $a\in I$, with $b$ in $P$ after position $t$, and with $c,d$ in the tail in that order, include $\{b,c,d\}$. Call these 4APs crossings for $I$. First terms may repeat.

Write $\rho$ for the least size of a set meeting all the triples, and $\mu$ for the maximum number of pairwise disjoint triples chosen jointly from the two types. Write $\tau$ and $\nu_I$ for the separate matching numbers of the first and second types, respectively.

**Theorem.** For every choice of the data above,
$$
     r/2000\ \le\ t+\rho\ \le\ t+3\mu\ \le\ t+3\tau+3\nu_I.
$$
Only the first inequality needs proof. The union of a maximum disjoint family meets all triples, and separating the two types gives the last bound. The result allows 4APs within the prefix and within the tail. Since $m\ge 2r+1$, every instance has $m\ge 6k>100$.

## Consequences

**Counting crossings.** Suppose all of $[-u,u]$, with $u$ an integer and $3k\le u\le r$, appears by position $r/4000$. Then either there are at least $r/24000$ disjoint tail triples or there are at least
$$
          \left\lfloor\frac{2u+1}{6k}\right\rfloor\,r/24000
$$
**distinct** crossing 4APs in total. Indeed each interval $I$ in this core gives $\tau+\nu_I\ge r/12000$. When $\tau<r/24000$, use disjoint intervals $I$ and add the counts of 4APs with different first-term ranges. Disjointness across these families is not asserted.

**A hypothetical 4AP-free listing.** Let $T(r)$ be the number of initial entries needed to cover $[-r,r]$. Set $m=T(r)$. If $r\ge 3k$, every reordering of the finite remainder $[-m^{100},m^{100}]\setminus P$ that keeps the **combined** order 4AP-free has at least $(r/2000-T(3k))/3$ disjoint triples in the tail. Use $I=[-3k,3k-1]$. This bound is positive when $r>2000T(3k)$, and the triples may depend on the order.

In particular, if $T(r)=O(r^A)$ for fixed $A\ge1$, then $T(3k)=O((\log r)^A)=o(r)$. Restrict the actual listing after position $T(r)$ to the window. It must have $\Omega(r)$ disjoint triples there, with **all three values** in a polynomial window in $r$, for every sufficiently large $r$.

## Sharpness at linear prefix length

Choose $P$ listing $[-r,r]$ with $[-u,u]$ first, where $u=\lfloor r/10000\rfloor$. For large $r$ the counting hypothesis holds, $m=2r+1$ and $k=256$. Fix any permitted $I$ inside $[-u,u]$. Both alternatives have the right order of magnitude.

1. Order the tail recursively by parity, even before odd, then use the same rule after removing the lowest bit. This avoids every 3AP. In any proposed triple, at the lowest bit where the common difference is nonzero the two endpoints agree and the middle term differs, with all lower bits common. Thus $\tau=0$ and $r/12000\le\nu_I\le m$ because the second terms are disjoint. The total number of distinct crossings over the core is $\Theta(r^2)$ by the counting bound and the upper bound $(2u+1)m$ from the first two terms.
2. First order the $8r$ points with $r<|x|\le5r$ by decreasing absolute value, breaking ties arbitrarily. Order the rest recursively by parity. Every possible crossing would have $|c|\le3r$, $|d|\le5r$ and $|d|=|(3c-a)/2|>|c|$ since $|c|>r\ge|a|$. Hence $d$ would precede $c$, so $\nu_I=0$. Every tail triple touches the first $8r$ points. Thus $r/12000\le\tau\le8r$.

## Context and scope

The lower bound 3 follows from the positive-integer theorem of Davis, Entringer, Graham and Simmons by restriction to the positive terms. [Adenwalla, Theorem 1](https://arxiv.org/abs/2211.04451) gives the upper bound 4. [Ho](https://arxiv.org/abs/2609.12780) used 3AP-free orders on the remainder to solve the positive-integer analogue. See also [Thompson, Definition 3 and Theorem 4](https://arxiv.org/abs/2609.13350) on binary-tail certificates, [Rosales](https://erdosproblemaday.com/submission/pvdzm4) on limitations of safe extensions, and [Martini](https://erdosproblemaday.com/submission/mzs8b5) on rank growth.

A direct antecedent is Abraham Ledesma Márquez's [Erdos195 development](https://doi.org/10.5281/zenodo.25447486). [RigidTail](https://github.com/AbrahamCete/erdos-195-lean/blob/a5c9023399edfbafa54a6162ae64ccf6c2a9e1b6/Erdos195/RigidTail.lean#L125-L140) already rules out 3AP-free remainders for global 4AP-free completions at all sufficiently late cuts. [LocalTail](https://github.com/AbrahamCete/erdos-195-lean/blob/a5c9023399edfbafa54a6162ae64ccf6c2a9e1b6/Erdos195/LocalTail.lean#L22-L39) gives arbitrarily many disjoint triples, for each fixed target count and all sufficiently late cuts, in a window depending on the maximum magnitude of the prefix and that count. Compare also [StripPacking](https://github.com/AbrahamCete/erdos-195-lean/blob/a5c9023399edfbafa54a6162ae64ccf6c2a9e1b6/Erdos195/StripPacking.lean#L48-L62) on control of the centres. We make no claim to the qualitative obstruction, the single possible reversal in the global parity argument, or the invertibility of the endpoint map.

The contribution proposed here is the uniform finite tradeoff above. Its proof handles scattered deletions in a fixed polynomial window, counts six possible first terms for each second term and target residue, then amplifies the inequalities down a binary tree. The window depends only on the **length** of the prefix, even with arbitrarily distant entries. We have not proved that a 4AP-free listing exists.

## 1. Parity in a finite interval with holes

We recall the interval comparison from [Sharma, Theorems 2.1–2.2](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v16i1r63/pdf/), including a proof to specify the margin. See also Ledesma Márquez's [Chord](https://github.com/AbrahamCete/erdos-195-lean/blob/a5c9023399edfbafa54a6162ae64ccf6c2a9e1b6/Erdos195/Chord.lean) and [Interpolation](https://github.com/AbrahamCete/erdos-195-lean/blob/a5c9023399edfbafa54a6162ae64ccf6c2a9e1b6/Erdos195/Interpolation.lean) for prior finite comparisons.

First consider a 3AP-free linear order on an intact integer interval (or on its affine image, using the progression indices as coordinates). All adjacent pairs have the same parity first, since consecutive comparisons alternate. For an interior comparison between $z$ and $z+D$ with $D$ odd, the same parity rule applies if $[z-D,z+D]$ is intact, taking $D>0$. Indeed $z-i,z+i$ must lie on the same side of $z$ in the order. The side cannot switch between $i$ and $i+2$ for positive odd $i$. Suppose there is a switch and choose the least such odd $i$. Reverse the order if necessary so the inner two come before $z$ and the outer two after. By minimality $z\pm(i-2)$ also come before $z$ (for $i=1$ they are the inner two). For $i=1$ either ordering of the inner pair gives a monotone triple with an outer point. For $i\ge3$, the triples with indices $i-2,i,i+2$ and $-i+2,-i,-i-2$ would require both $z+i$ before $z+i-2$ and $z-i$ before $z-i+2$. These are opposite requirements on the alternating adjacent comparisons on the step-two progression, since $i$ is odd and the two edges start $i-1$ steps apart. This proves the assertion. This local argument is related to Goh and Zhao's proof for cyclic groups of order a power of two ([Theorem 8](https://math.colgate.edu/~integers/v89/v89.pdf)).

**Lemma.** Let $m\ge100$. Delete at most $2m$ points from $[-m^{100},m^{100}]$ and give the rest a 3AP-free linear order. Put $B=10m^{81}$. At any node of the binary residue tree down to modulus $k$ (a node modulo $p=2^j<k$ splits into its two children modulo $2p$), we can name the children early and late so that, among surviving points of $[-B,B]$, all early points precede all late points with at most **one exceptional pair** at that node.

*Proof.* Take a power of two $H$ with $2B<H\le4B$. Use all the splits up to modulus $H$. There is an intact interval of length $100 H m^3$ inside the given window, since the survivors form at most $2m+1$ runs and $(2m+1)100 H m^3< 2m^{100}+1-2m$. Its middle tenth gives a common orientation at every split, by reading adjacent comparisons on each node progression. Any comparison within the middle tenth across that split agrees with the orientation by the intact-interval observation.

For each surviving central point $x$ choose an odd prime $q_x$ between $m^2$ and $m^3$ such that the progression $x+q_x\mathbb Z$ in the window contains no deletion. Indeed each deleted $y$ excludes at most 51 primes since $0<|x-y|\le 2m^{100}$, and there are more than $102m+2$ candidate primes. Make the choices afresh for each pair of central points, taking the two primes distinct.

For the prime count, set $n=\lfloor m^3/2\rfloor$. Each prime $p\le 2n$ contributes at most a factor of $2n$ to the central binomial coefficient, since its exponent is a sum of terms $\lfloor 2n/p^j\rfloor-2\lfloor n/p^j\rfloor$ in $\{0,1\}$ for $1\le j\le\log_p(2n)$. Thus, writing $\pi(v)$ for the number of primes up to $v$,
$$
  (2n)^{\pi(2n)}\ge\binom{2n}{n}\ge 2^{2n}/(2n+1).
$$
For $m\ge100$, $\log(2n)\le3\log m\le0.15m$ and $2n\log 2-\log(2n+1)\ge0.6m^3$. Hence $\pi(2n)\ge4m^2$, leaving at least $3m^2>102m+2$ primes above $m^2$.

On this clean progression the same orientations apply to pairs in $[-m^{90},m^{90}]$ that split by depth $\log_2 H$. In fact, for a node of modulus $p$ take its intersection with the progression, of step $p q_x$. Consecutive terms in that intersection alternate children since $q_x$ is odd. There are consecutive terms in the intact middle tenth above. Their comparison fixes the adjacent rule everywhere on the intersection. The intact-interval observation in progression coordinates applies to the pair under consideration because reflecting either endpoint in the other stays in $[-3m^{90},3m^{90}]$ inside the window.

Order the leaves modulo $H$ recursively, putting every early child before its late sibling. Suppose $x$ is in the early child and $y$ in the late one. If there is a leaf modulo $H$ strictly between their leaves in the induced tree order, choose $z$ in that leaf, congruent to $x\bmod q_x$ and to $y\bmod q_y$. The Chinese remainder theorem gives $|z|\le Hm^6<m^{90}$. It survives and the two clean progressions give $x\prec z\prec y$. The only remaining possibility is the last leaf of the early child paired with the first leaf of the late child. Each contains at most one central point. This proves the lemma.

## 2. Counting forced comparisons

Take a minimum set meeting all the triples. It uses only tail entries and prefix entries after $t$. Write $X$ for its tail part. Mark its prefix part and the first $t$ prefix entries. Write $A$ for the marked set. Assume for contradiction that $|A|+|X|=t+\rho<r/2000$. Deleting $X$ and the entries of $P$ from the window leaves a 3AP-free order with at most $2m$ deletions, so use the lemma. Work with the $k$ leaves (residues modulo $k$).

For every integer $b$ put
$$
        w(b)=(1+|b|/m)^{-1/40}.
$$
Let $N_i$ be the weight of the prefix in leaf $i$, $X_i$ the number of deleted tail points there, and $W_i=N_i+X_i$. Use subscripts on sets of leaves for totals. Let $A_i$ count marked entries there. Then $W_i\ge r/(2k)=:b_0$ since the central interval supplies at least $\lfloor(2r+1)/k\rfloor$ points per leaf of weight at least $1/2$. Prefix entries with $|b|>m^{81}$ have total weight at most $m\cdot m^{-2}=1/m\le1$.

At any split write $E$ for the **late** child with $s=k/(2p)$ leaves, and fix any leaf $i$ in the early child. For each unmarked prefix entry $b$ in $E$ with $|b|\le m^{81}$, use as anchors the six integers $a$ in $I$ satisfying
$$
      a\equiv 2b-i\pmod k .
$$
Each is in the early child. Set $c=2b-a,\ d=3b-2a$. Thus $c$ is in leaf $i$, $d$ in $E$, and both are central for the lemma. The progression starts in prefix order. Unless $c$ or $d$ lies in $P\cup X$, we must have $d$ before $c$, since otherwise the crossing would give a triple missed by the chosen set. Thus this can happen only for the exceptional pair at that split. A pair $(c,d)$ uniquely recovers $(a,b)=(3c-2d,2c-d)$.

Charge each test weight $w(b)$. For any fixed $c$ in leaf $i$, admissible anchors must satisfy $a=2b-c$ with $b$ in a single residue modulo $2p$. This allows at most $6k/(4p)=3s$ anchors, each determining $b$. For fixed $d$ in $E$ we have $b=2c-d\equiv 2i-d\bmod k$. Thus $a$ is fixed modulo $k$, and $d\equiv-2a\bmod 3$ fixes it modulo 3, giving at most two choices. For either destination $z$, we have $w(z)\le1$ and $w(b)\le 5^{1/40}w(z)<(21/20)w(z)$ since $|a|\le m$. We obtain
$$
    6(N_E-A_E-1)\le (21/20)(3s W_i+2 W_E)+1 .
$$
Consequently with $\beta=6/5$ and $\overline W_E=W_E/s$,
$$
    W_i \ge \beta\overline W_E - D_E,\qquad
    D_E=2(A_E+X_E+2)/s.                         \tag{1}
$$
Indeed the unrounded coefficient is $40/21-2/3=26/21$. Since $W_i\ge b_0$, (1) gives
$$
      \beta\overline W_E\le W_i+D_E\le W_i(1+D_E/b_0)\le W_i\exp(D_E/b_0).
$$

## 3. Iteration

Define $F_0=1$ and $F_{j+1}=F_j(1+\beta F_j)/2$. For any height-$j$ subtree in which all leaves have weights at least $u>0$, its average is at least
$$
       u F_j \exp\left(-\sum D_E/b_0\right),
$$
summing over the splits within it. This follows by induction. Apply the result first to the late child with floor $u$. In the early child use the floor $\beta\overline W_E\exp(-D_E/b_0)$ from (1). Averaging the two lower bounds and charging all exponential losses to both terms gives the assertion.

For $j\ge4$ we have $\log F_j\ge 2^j/50$. Indeed $F_4>2.37$, $\log(0.6 F_4)>16/50$, and $0.6 F_{j+1}\ge (0.6 F_j)^2$. Over all splits $\sum D_E\le4(|A|+|X|)+4k$ by summing $1/s$ geometrically along ancestor paths. Since $|A|\ge t\ge 6k$, the loss $\sum D_E/b_0$ is at most $10k(|A|+|X|)/r < k/200$. The root average is therefore at least $b_0\exp(3k/200)$. Multiplying by the number of leaves gives
$$
    W_{\rm root}\ge (r/2)\exp(3k/200)
        \ge (r/2)(4m/r)^{3/2}>2m .
$$
This contradicts $W_{\rm root}\le m+|X|\le2m$, and proves the theorem.

## Provenance and checks

Lidia López Sanz initiated and authorized this project. OpenAI Codex (GPT-6) developed and wrote the mathematics, exposition and code. Separate Codex agents attempted to refute the argument and checked related work. The accompanying program tests finite instances of individual steps. No human peer review, personal verification by the submitter or formal verification is claimed.
