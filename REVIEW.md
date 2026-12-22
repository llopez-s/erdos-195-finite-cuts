# Scope of the review

Two separate Codex reviewers were asked to look for counterexamples and gaps without being given a verdict. They read the final mathematical text independently. Another reviewed prior work and challenged the scope of the contribution. No mathematical objection remained open at release. These checks are internal AI reviews. The result is offered for external scrutiny.

## Points checked and changes made

* **Prior work.** The qualitative obstruction to a 3AP-free remainder in a global 4AP-free completion was already proved by A. Ledesma Márquez. The note identifies which finite comparisons and global obstructions were known. The finite tradeoff allows internal 4APs and controls all three entries of each tail triple. No exhaustive priority claim is made.
* **Quantifiers.** The listing is one-sided and both increasing and decreasing progressions count. The tail in the theorem is an arbitrary finite order of all unused values in the stated window. The application to a 4AP-free enumeration is conditional. The bound is trivial if the anchor interval appears too late.
* **Parity.** The intact interval needs a margin. The clean progressions use distinct primes chosen afresh for each pair. The prime count uses an elementary binomial estimate valid for $m\ge100$. The two boundary leaves allow at most one exceptional pair per split.
* **Covering and counting.** The first terms of crossing 4APs are omitted from the triples. A minimum transversal marks some second terms and removes some tail entries. For a fixed early leaf, there are six tests per eligible late second term, and the two destination multiplicities are at most $3s$ and $2$. Before rounding the estimate is
$$
sW_i\ge(26/21)W_E-(40/21)(A_E+X_E)-20/9.
$$
* **Iteration.** The root weight is the average times the number of leaves. This is what allows the logarithm in $k$ to depend on $4m/r$. The lower bound exceeds $2m$ even when $k$ is fixed.
* **Sharpness.** Crossings over the core mean the union over all admissible intervals inside the core, counting each 4AP once. Disjoint intervals give a lower bound with no double counting. The two examples concern orders of growth for linear prefix length. No optimality of constants, window exponent or dependence on $m/r$ is claimed.

## What the script tests

The [recorded run](CHECKS.txt) covers all 3AP-free permutations of intervals of lengths 3 to 13. All 437,752 interior parity comparisons passed. The 7,254 disagreements outside the margin show why it matters. The script also checks 576,072 anchor choices at three translations, 21,158 arithmetic interpolations and 682 adjacent leaf pairs in twelve small samples, and 300 rational tree inequalities.

The interpolation checks construct intermediate residues, without asserting that any given sample arises from a full 3AP-free order. The two example orders are tested at smaller scales to check their structural properties. The program does not enumerate windows of radius $m^{100}$ or decide the infinite problem.
