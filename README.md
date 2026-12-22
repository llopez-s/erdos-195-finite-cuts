# Packing progressions across a finite cut in Erdős problem 195

**Partial result · Lidia López Sanz · 22 December 2026**

[Read the proof (PDF)](note.pdf) · [Read online](note.md) · [LaTeX source](note.tex) · [Python checks](check.py) · [Recorded output](CHECKS.txt) · [Review notes](REVIEW.md)

[Problem 195](https://erdosproblemaday.com/problem/195) asks for the longest arithmetic progression forced in subsequence order in every one-sided listing of the integers, allowing either sign of the common difference. Three terms are known to be unavoidable, and five can be avoided. **The question of four remains open here.**

## What the proof gives

As a concrete case, list the integers from $-r$ to $r$ in any order that puts the central interval of radius $\lfloor r/10000\rfloor$ first. Continue by listing all unused integers of absolute value at most $(2r+1)^{100}$ in any order. For sufficiently large $r$ at least one of the following must occur.

* The continuation has at least $r/24000$ pairwise disjoint three-term progressions.
* There are $\Omega(r^2)$ distinct four-term progressions starting in the central interval, with two terms in the prefix and two in the continuation.

Examples in the note attain both orders of magnitude. The general theorem allows arbitrary prefix entries outside the covered interval. If the prefix length is $m$, the window has radius $m^{100}$ regardless of the largest prefix value. The proof bounds the size of any set meeting all the triples from two families, one internal and one derived from the crossing progressions.

In particular, if a four-term-free listing covers $[-r,r]$ in polynomial time, then after that cut a polynomial window must contain $\Omega(r)$ disjoint three-term progressions for all sufficiently large $r$. The missing step is to force an extension of a triple in the correct order. The estimate can also become vacuous for very slow coverage.

## How this relates to earlier work

[Abraham Ledesma Márquez](https://zenodo.org/records/25447486) already obtained qualitative and local obstructions for global four-term-free completions. The proposed contribution is a finite quantitative inequality for arbitrary orders with scattered omissions, including a window controlled by prefix length and a bound that grows with the covered radius. See the [context and references](note.md#context-and-scope) for precise comparisons. Priority is subject to further review.

## Reproduce the checks

Use Python 3.10 or later with the standard library and assertions enabled. The recorded run used Python 3.12.4. The PDF was built with Tectonic 0.17.0.

~~~sh
python -I -B check.py
tectonic note.tex
~~~

Compare stdout from the first command with [CHECKS.txt](CHECKS.txt). The program enumerates small orders, tests the counting and congruence arguments, checks scaled examples, and uses rational arithmetic for the iteration. The proof is independent of the program.

## Disclosure

Lidia López Sanz initiated and authorized the project. OpenAI Codex (GPT-6) developed and wrote the mathematics, proof, code and supporting text. Separate Codex agents performed adversarial reviews and searched for prior work. There is no claim of human peer review, personal verification by the submitter or formal verification.
