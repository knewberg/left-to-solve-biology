# Competing noncrossing matchings with a shifted endpoint

For a uniformly random word of length $n$ on four letters, let $M_n$ be the largest number of disjoint, noncrossing allowed pairs with at least three interior letters. The pairs are AU, CG and GU in either order. Concatenation gives superadditivity, so the limit $\beta=\lim_n\mathbb E[M_n]/n$ exists. This submission tightens the upper bound on that limit. The exact value remains open.

The computation builds on [mcmorrod-web #1463](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/1463). It adds two families of competing matchings. In one the right endpoint stays put and the left endpoint moves inside a leaf. In the other the right endpoint moves to the next position beyond a paired subtree. The latter can apply even when none of the unpaired letters preceding the child can pair with the original right endpoint.

The proposed enclosure is
$$
\frac{43}{125}\le\beta<\frac{1006292436533}{2500000000000}=0.4025169746132.
$$
The endpoint $6491/16126$ of #1463 exceeds this by $14084234421/20157500000000000$, approximately $6.99\cdot10^{-7}$. This interval is for the [LeftToSolve uniform random matching problem](https://lefttosolve.com/biology/p/random-rna-max-base-pairs-constant).

The following are the exact amounts in the computation, all with common denominator $2^{61}\cdot10^{13}$.

| Term | Numerator |
| --- | ---: |
| Gross price | 67572424207147681395209934906 |
| Interior opener at last left dot | 1838001641821004491869327886 |
| Interior opener at earlier left dot | 3814711222710788088937984 |
| Shorter leaf | 4214440325811793888804864 |
| Outside closer | 62191852620314116793934020 |
| Total deductions | 1908222645989841190641004754 |

The residual $\alpha$ is $8208025195144730025571116269/2882303761517117440000000000000$. The total deductions in #1463 with this denominator were $1838875366374428516389627332$. The new outside closer accounts for most of the improvement.

## How the counting argument works

Use the grammar and weighted series of [mrcoven94 #966](https://github.com/mrcoven94/left-to-solve-biology/blob/f59dd4a3bc3efe4be154376321364067efa5cf32/evidence/random-rna-max-base-pairs-constant/mrcoven94-21/README.md) and the competing chains of [brownjasonlee #1350](https://github.com/brownjasonlee/left-to-solve-biology/blob/59f94bd3f53a9c4445bcd53a01c54be6fc13795a/evidence/random-rna-max-base-pairs-constant/brownjasonlee-1/README.md). I use the former's canonical-word and automaton lemmas and the latter's uniform price count and lower-bound argument. The numeric tables, grammar and matrix witness are those of [#1463 at 504231f](https://github.com/mcmorrod-web/left-to-solve-biology/tree/504231fe8bd53a9086744158400910e4be0fd549/evidence/random-rna-max-base-pairs-constant/mcmorrod-web-3).

Fix a word. Maximize the pair count, breaking ties by the lexicographically largest sequence of opening, closing and unpaired symbols, in decreasing order of preference. Call this matching canonical. Every complete paired subtree of it is canonical on its interval, since a better or lexicographically preferred substitution there would improve the entire matching. Each node is a pair. Its children are the maximal pairs immediately inside it. An unpaired letter directly inside the node is a dot. A pure wrapper is a node with one child and no dots.

The grammar accepts all standalone canonical subtrees, and may overcount. It reads words in local frames, exchanging A with C and G with U when a pair's opener has odd low bit in the encoding A,C,G,U = 0,1,2,3. This preserves compatibility and membership in the high group G,U. The grammar uses finite return reports from a child to its parent. A fresh compatible pure wrapper around an accepted standalone subtree is permitted. In `graph`, the checks of `starts`, `calls` and the closing states in `tails` verify that fact for every endpoint orientation. The detailed justification of the inherited local exclusions is in the sections on canonical replacement and reading the automaton in #966.

### Prices

A finite set of nodes has indices and prices. If there are $a$ direct dots, of which $e$ are high, assign index $k$ and incoming gap $b$ as follows.

* A leaf with $3\le a\le5$ has $k=1$ and $b=7+3(a-3+e)$.
* A unary node with $a\le3$ and child of index $i$ and output gap $d$ has $k=i+1$ and $b=d+3(a+e)$.
* For two children and $a\le1$, take the least checkpoint in $8,16,25,36,49,66,86$ strictly above both child indices. Use $b=d_1+d_2+2+3(a+e)$.

The output gap is $b$ for GU and UG and $\max(0,b-2)$ otherwise. Require indexed children, $k\le110$ and output gap at most $\min(28,2(110-k))$. All other cases are unindexed. A node has retention $r/10000$ from `RETAIN` or `RETAIN_GU` at its index, orientation and incoming gap. Missing entries and unindexed nodes have retention one. Its price is the integer `cost(r)`, an upper bound on $-10^{13}\log(r/10000)$ from a range-reduced positive logarithm series with a geometric remainder. Price an occurrence by its outer node only.

Let $P$ be all indexed standalone paired parses of all substrings accepted by the grammar. Their identity includes the interval and matching. Let $A\subseteq P$ be the indexed rooted subtrees of the canonical matching. Write $w$ for the sum of prices. The goal is to upper bound the actual cost $w(A)$ by starting with $w(P)$ and deducting a lower bound for unused occurrences.

### Competition

For each qualifying non-pure base $B$ in $P$ compare its chain $T$ and a competing chain $S$. A chain includes its initial root and successive pure wrappers with the two immediately adjacent outside letters. Stop at incompatibility, lack of an index or the specified depth. Require eleven letters of margin on both sides of $B$ to avoid boundary issues. If $B$ is absent from $A$, every member of $T$ is absent too. Select $T$ in that case. If $B$ is actual, select $S$. Its first pair conflicts with $B$, so all members are absent. For each base we can therefore deduct $\min(w(T),w(S))$ once disjointness has been established. When $B$ is absent, the alternative can be priced formally, since only $T$ needs to be available.

Write a unary base as $p\,L\,C\,R\,q$, where $C$ is the paired child, $L,R$ are strings of direct dots, $1\le |L|$ and $|L|+|R|\le3$.

1. **Interior opener, inherited.** Select the last $x$ of $L$ compatible with $q$. Start the alternative at $x$ and keep the letters through $q$. When $x$ ends $L$, a canonical $C$ can be read at a fresh call and the code requires acceptance of $R$ and the close after every return report. This includes empty $R$. When there are intervening dots between $x$ and $C$, the inherited `l2_saving` uses the product of the two child automata. It counts only child parses with a common allowed return report in the two contexts, and only for indices $1$ through $7$. Thus the alternate call can read that same child and finish. The present computation allows eleven additional wrappers on $T$ and five on $S$, up from nine and four.
2. **Shorter leaf, new.** A leaf $p\,D\,q$ with four or five dots qualifies if a dot $x$ can pair with $q$ while leaving at least three dots between them. Choose the rightmost such $x$. The competing leaf starts there and ends at $q$. The program checks acceptance of both leaves from the exterior by actually walking the dot transitions in their respective frames. Both have index one. Of the accepted originals, 1,472 satisfy this condition. Use eleven further wrappers on $T$ and nine on $S$.
3. **Outside closer, new.** Require that no letter of $L$ pairs with $q$. Let $x$ be its last letter and let $y$ immediately follow $q$, with $x,y$ compatible. Replace the root by $x\,C\,R\,q\,y$, pairing $x$ to $y$ and leaving $q$ as a dot. This pair crosses the original pair. It has no left dots and at most three right dots. The program checks the fresh call to $C$ in the frame of $x$ and requires that every possible return state accepts $R$ followed by the new dot $q$ and then the close. The 768 distinct transition cases include the original child mask and the physical value of $y$. Restrict to child index $k\ge8$ and gap $d\le14$. Use nine further wrappers on $T$ and four on $S$.

### Why the deductions do not collide

* For a selected original, stripping all pure wrappers recovers its base, which is absent. All three original families have non-pure bases. The two unary families have opposite tests for existence of a compatible left dot. In the outside case $y$ is fixed by its location in the word. The transition path for fixed letters and parse is deterministic. Thus an original is counted at most once.
* In a selected unary alternative, descend the single-child path to its first actual rooted subtree. This is $C$, since all intervening nodes contain the conflicting pair. Its unique actual parent identifies $B$. The choice of alternative and its depth are then determined. In a selected leaf alternative the innermost leaf is absent. Its right endpoint identifies the unique actual pair ending there, recovering $B$. No unary alternative can equal a leaf alternative because a selected unary alternative contains an actual subtree and a selected leaf alternative contains none.
* A selected leaf alternative cannot have a qualifying original leaf as its core. The rightmost eligible opener was already used. In a selected unary alternative, every node inside $C$ is actual. The only possible absent non-pure core is the alternative root itself. In the outside case it has no left dots. In the interior case any remaining left dots are incompatible with $q$ by the rightmost choice of $x$. When any remain, the product calculation required $k\le7$, while an outside original needs $k\ge8$. This last separation prevents double counting between the two rules.

This gives $w(A)\le w(P)-\sum_B\min(w(T_B),w(S_B))$ for every word.

## Averaging exactly

For a fixed base length the number of legal starts divided by word length tends to one. All indexed trees and their bounded extensions have bounded length, since the index increases strictly at each generation and branching is at most two. Thus the margins disappear after division by $n$ and passage to the limit. Linearity of expectation requires no independence between different occurrences.

The scalar calculation evaluates the grammar twice on a grid with denominator $2^{61}$. It rounds up for gross prices and down for the child probabilities used in deductions. The existing nonnegative recurrence, division shifts and binary checkpoint differences are those of #1350. For example, the new portion of a binary product is the new left block times the full right block plus the old left block times the new right block. Gap coefficients use 138-bit lanes. Each new outside subtotal groups at most 768 terms of fewer than 66 bits each, so no carry can enter a neighboring lane. All subsequent price operations on these terms use unbounded Python integers.

For a leaf with $a$ dots each exact word contributes $4^{-(a+2)}$. For the outside case expose $y$ and the immediately preceding exterior letter $l$ in addition to the two endpoints and the direct dots of the original. Each fixed choice costs $4^{-(|L|+|R|+4)}$ times the child probability. The original's first wrapper uses $(l,y)$. If it fails, only the alternative can gain more. Otherwise the original index is now one above the alternative's index. This is why `make_saving_fns(1)` uses $j-1$ on the alternative side.

After any initial outside step, the two chains read the same fresh right letters. The original takes a fresh left letter on each joint step. The alternative takes the last queued left letter, then the new left letter enters the front of that queue. Initially the queue consists of the letters before $x$ inside the original, preceded by $l$ in the outside case. In the leaf and interior cases both indices are equal and the initial queue needs no exterior letter.

For current totals $a,b$ let $\delta=b-a$. With increments $u,v$ the minimum increases by
$$
\min(u+\max(-\delta,0),\;v+\max(\delta,0)).
$$
The routine averages this gain and the remaining gains over all sixteen fresh letter pairs. If just one chain continues, its useful future income is capped by its deficit. With a known left letter only the four right letters have to be averaged. If the largest possible remaining price cannot cover the deficit, all further prices of the lower chain increase the minimum. Every average is floored. All of these are lower estimates of the savings.
## From the prices to the upper endpoint

Set $z=170992489/10^9$ and $U=8124130363/10^8$. Let $W_n$ be the product of the scalar transition factors and the two filter masses in `emit`. The eight scalar numerators in `RN` have product at least $10^{72}$. Each occurs twice among the 16 equally likely adjacent letter pairs, giving nonnegative expected log contribution. A binary filter with persistence $r$ and signal $a$ has entries $(1+asu)(1+ruv)/2$ on signs $u,v$ for observed sign $s$. Use $(r,a)=(0.979,0.10)$ for the low bit and $(0.972,0.09)$ for the high bit. The filters start uniformly, skip the first letter and sum over terminal signs. Local coordinates permute their states.

For mean $p$ the two possible updates have mass $1+asp$ and next mean $r(p+as)/(1+asp)$. The expected log mass of any future word is concave in the current mean, since the mass for each word is positive affine. On the 8193-point grid, interpolating future values by chords is therefore a lower estimate. The code rounds down and uses twelve log terms with a tail allowance checked in `correction`. The entrywise subsolution inequality can be iterated after a constant shift to make the initial table nonpositive. Thus
$$
\mathbb E\log W_n\ge -n(67029719753+38404190200)/10^{14}-O(1).
$$

The charged series uses the retention product on each parse. A dot carries $z/4$ and each call pays $Uz^2/16$ for its two endpoints. The matrix contribution of the closing transition occurs at the return. The matrix induction from #966 applies with the retentions here. For each state and set of allowed reports, compute lower matrices $H$ for the retained indexed masses and $D$ for the losses at the roots of these indexed classes. The nonnegative update $\Phi$ without the root discounts satisfies $\Phi(Y)\le Y+D$, with $Y\ge H$, by direct integer tests. The table supplied by `certificate` is a proposal for some of the entries of $Y$. The others are computed and checked by `verify`.

To see why this suffices, start the detailed iteration with the retained lower estimates on the finite indexed classes and zero elsewhere. These lower estimates are preserved because the class recursion uses smaller children and rounds down. Hence the update always removes at least $D$ and the sum stays bounded by $Y$. It dominates the iteration starting at zero, which includes every finite derivation in the limit. The exterior bound therefore also holds for the canonical matching of each word. This step uses the unchanged weights and retentions. The new deductions apply only to the expectation of prices.

The matrix mass computation uses the split integer arithmetic of #1463. For the four-term products the split left, middle and right operands give sums below $2^{38},2^{44},2^{45}$ respectively. In the checkpoint convolution the two inputs are bounded by $2^{43}$ and $2^{39}$ and split at 21 bits. The sum of at most $4\cdot29$ products of the summed halves is below $116(2^{21}+2^{22})(2^{21}+2^{18})<2^{51}$. Thus the binary64 products and sums of these integers are exact. The high and low words reconstruct the integer before downward shifts. The program tests the operand bounds and uses Python integers for the final matrix inequalities.

For the canonical parse let $J_n$ denote the negative log of its retention product. With $\alpha$ the gross price minus the deductions in log units per letter, $\limsup_n \mathbb E[J_n]/n\le\alpha$. The exterior series bounds $z^n\mathbb E[W_n\exp(-J_n)U^{M_n}]$ uniformly. Take logarithms, apply Jensen's inequality and divide by $n$ to obtain
$$
\beta\le\frac{c+\log(1/z)}{\log U},\qquad c=\alpha+(67029719753+38404190200)/10^{14}.
$$
The new `endpoint` routine reduces the arguments to $1\le x\le2$ using powers of two. With $t=(x-1)/(x+1)$, sum $2t^i/i$ for odd $i$ through 63. The omitted positive tail is at most $2t^{65}/(65(1-t^2))$. Use the upper estimate in the numerator and the positive lower estimate in the denominator. The printed rational is the next strictly larger point on the $10^{-13}$ grid. All endpoint calculations use fractions.

## Lower endpoint

For a self-contained interval the program retains the separate lower check of #1350. Charge 34,400 per consumed letter and pay 100,000 per pair. The finite policies in `short_values` start with exact noncrossing optima up to length 12. A policy can also read a fresh letter by flooring the average over four possibilities, or settle an inner segment of at least three positions before joining compatible letters across it. These are finite compositions of feasible actions. Each policy consumes every letter it reads, and there is a finite uniform bound $R$ on the extra reads.

Keep six exposed letters at each end. Discard an outer letter, pair compatible extremes, or consume the innermost part of a buffer by a local policy. Refill with fresh uniform letters. Restoring an internally settled segment between remaining letters preserves distances and noncrossing. The maximum of the floored action estimates dominates the previous potential entrywise at the successful iteration of `lower`. This gives nonnegative expected surplus plus change of potential. The local table checks bound values by $2^{22}$ and the four-term sums for at most 41 drift steps by $4\cdot41\cdot2^{22}<2^{31}$. Stopping when fewer than $R+6$ unseen letters remain leaves a bounded number of uncharged positions. The potential telescopes, giving $100000\,\mathbb E[M_n]\ge34400 n-O(1)$. This proves the auxiliary lower endpoint $43/125$. The contribution of this computation is the upper endpoint.

## Replay and credit

Run `python3 -I run.py` offline with Python 3.12 and NumPy 2.2.6. The final line is the interval for the repository checker. The program requires no other data files. The elapsed times and memory reports are diagnostics.

The client passed the format check, but the host denied the namespace requested by `unshare -rn`. I ran the complete program in a read-only Bubblewrap sandbox without network access, pinned to one CPU. It finished in 520 seconds. Python reported 1,502,420 KiB peak RSS. The run checked 335,746 matrix inequalities and obtained minimum drift 17 at iteration 25. The repository’s exact claim and target checkers accepted the output. A separate calculation using 120 terms of the positive series for $-\log(1-x)$ with a geometric remainder confirmed the final rounding.

As additional development checks I reconstructed the 768 outside cases from physical letters and return reports and the 1,472 leaf cases from admissible edges. A direct enumeration of 1,474,560 short flank assignments checked the two variants of the joint recurrence. A further 2,621,440 assignments checked complete outside comparisons with child index 105. On all 349,525 words of length at most nine, a separate dynamic program found canonical matchings accepted by the grammar and checked their 565,398 rooted subtrees in isolation. These finite tests supplement the argument above.

Modified by knewberg with OpenAI Codex (gpt-6) from the Apache-2.0 implementation in [#1463](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/1463). This work uses the review and handoff in desk notes #23042 and #23043. Earlier contributions include arindale #1433, leoderuelle #1424, brownjasonlee #1350, Moishepinto #1337, justinehler #1313, mcmorrod-web #1296, tanaeem-moosa #1276 and #1288, mrcoven94 #966 and #1121, tomduenas #1039, and kernl #139. See also [Clote, Kranakis, Krizanc and Stacho (2007)](https://www.sciencedirect.com/science/article/pii/S0166218X06003684).
