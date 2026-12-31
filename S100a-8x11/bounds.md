# Connectivity and an upper bound without a search

For S100a, **C ≤ 50**, and **C ≥ 49 implies K is connected**. This holds in every rectangle, including cases where H or K has holes. It combines the earlier connectivity and 50-contact arguments by adjusting the half-perimeter for the number of components.

The definitions in the [case split](README.md) apply. The chain has 64 marked labels, 27 U labels with no P chain neighbour and 18 distinct Q arms. The lengths of the seven maximal marked blocks are 4, 12, 2, 30, 7, 5 and 4. All ordinary P runs have length at least two.

## Reduction to one inequality

Suppose either C ≥ 51 or C ≥ 49 with disconnected K. Write p = p(K), k for the number of components and δ = p(H) − p. Then p ≤ 22. A set of n sites has half-perimeter at least g(n) = ⌈2√n⌉ by its occupied rows and columns. Every component contains one or more whole blocks. For k ≥ 3, group the components into the smallest two and the rest. These groups have sizes at least 2, 4 and 4. Concavity of the square root makes the sum of the real bounds smallest at a permutation of 2, 4, 58 or 4, 4, 56. Even the first sum exceeds 22. Thus k is one or two.

For k = 2 the sum is at least g(2) + g(62) = 19. For smaller-side sizes 3 through 32 the unrounded sum exceeds 19 by monotonicity. For k = 1 we have p ≥ 16. Put

    b = p − 2(k − 1).

Then 16 ≤ b ≤ 20 and δ ≤ 20 − b by the supposed contact counts. Also b ≥ 17 for k = 2. This adjustment lets us use the same argument in both cases.


## How many square centres can K have?

A centre is a marked site with all eight other sites of its 3 × 3 square marked. For a connected set A with no holes and at least two sites, the number of centres satisfies

    |J(A)| ≥ |A| − 2p(A) + 4.

Draw a unit square about each site. Two diagonally opposite occupied quadrants alone at a vertex are impossible. A simple path of A joining the diagonal pair, closed through the shared vertex, would separate the two vacant quadrants, enclosing a hole. The boundary is therefore a simple rectilinear polygon, with four more convex corners than concave corners. A boundary site with j exposed sides supplies j−1 convex corners except for a site with two opposite neighbours, which supplies zero. Let T count the exceptions and V the concave corners. Summing gives |A| − 2p(A) + 4 + T + V interior sites. Each interior site that is not a centre has a missing diagonal. The corresponding 2 × 2 square supplies a concave corner, and that corner uniquely identifies the opposite occupied site. At most V interior sites are lost.

Write m, i for the number of degree-three and degree-four Q in K and f for the number of Q–Q edges. Since every Q has two H arms,

    m + 2i − f = δ,     s = m + 2i − 2f ≥ 0,     m + 2i ≤ 2δ.

For δ ≤ 3 we have i ≤ 2. The only other option, three degree-four Q with no degree-three Q and three Q–Q edges, requires a triangle. A centre must be U, Q or an arm since it has no ordinary P neighbour. No degree-two Q can touch a centre. A degree-three Q can touch only one, in the direction opposite the missing neighbour. Degree-four Q can supply two centre arms each.


A Q that is itself a centre has degree four. If it touches fewer than two Q, it uses at least one unit of the unused neighbour capacity s. Otherwise at least one of its two Q neighbours has degree three since i ≤ 2. This neighbour loses its only possible centre arm because the adjacent centre is Q. No degree-three Q can be used twice. Hence whenever i ≤ 2,

    |J(K)| ≤ 27 + m + 2i + s = 27 + 2δ.

If each component is hole-free, even if there is a hole formed jointly, sum the lower bounds over components. A full square lies in a single component. For b ≥ 17 this gives

    68 − 2b ≤ |J(K)| ≤ 27 + 2δ ≤ 67 − 2b,

a contradiction. The case b = 16 forces k = 1, p = 16 and a full 8 × 8 square.

## The square at p = 16

Here K is a full 8 × 8 square with 36 centres. If i ≤ 2, the charging proof still gives |J(K)| ≤ 27 + 2δ ≤ 35, because δ ≤ 3 was used there only to establish i ≤ 2.

Otherwise i ≥ 3. There are only four degree-two positions, so m + i ≥ 5. Also m + 2i ≤ 2δ ≤ 8. Hence i = 3, m = 2 and δ = 4. All four corners are Q and every Q has exactly two H neighbours. The five high Q have Q-neighbour counts 1, 2, 2, 2, 1. They form a single path, since a cycle would need at least four degree-four sites. Its two degree-three endpoints are on the square boundary. Neither can be adjacent to a corner Q. Neither can lie two steps from a corner, as the intervening H would be a required arm of both Q. Thus an endpoint occupies one of the two middle sites of a side. On the same side the endpoints would be adjacent, contradicting the path. On different sides their distance is at least six, exceeding the four available steps.

## Holes within components

Fill the finite complement components of each individual component. Filling saves the sum of the half-perimeters of the holes. For k = 1 the filled set has at least 65 sites and half-perimeter at least 17. For k = 2 the sum of the filled half-perimeters is at least 19 by the original sizes. Thus the combined saving is at most three. The only possible hole within a component is a singleton or a pair of adjacent sites, by the row and column bound. Such a hole cannot contain a site of another component since every site in it touches the enclosing component. No other component has a hole.

Let A be the union after filling. For a hole with r sites, the saving is r+1. Summing the lower bounds over the filled components gives

    |J(A)| ≥ 68 − 2b + r + 2(r+1).

The possible cases are a singleton with b = 19 or 20 and a domino with b = 20. A hole formed jointly by separate components need never be filled.
A centre of A can be a filled site, a Q, a Q arm, a U, or an H with an ordinary P chain neighbour in the hole. For any Q of degree two in A neither it nor its arms are centres. A Q of degree three in A supplies at most one centre arm, by the same missing-neighbour argument as before. A Q of degree four in A can contribute at most three centres counting itself and its two arms.

**Singleton at b = 20.** All Q have degree two in K. Every ordinary P has another ordinary P as a chain neighbour, so the single hole site must be unused. Only its four neighbours can increase in degree, each by one. Thus |J(A)| ≤ 27 + 1 + 4 = 32. The lower bound is 65 − 36 + 4 = 33.

**Singleton at b = 19.** Here δ ≤ 1, so there are at most two degree-three Q in K and no degree-four Q. Indeed m + 2i ≤ 2, and one degree-four Q alone cannot have a Q neighbour to lower the cost. The same filled site is unused. If no original degree-three Q touches it, at most six Q can contribute one centre arm each. Otherwise at most three low Q become degree-three sites in A. At most one original degree-three Q touches the filled site, since two such Q must be adjacent to one another and the lattice has no triangle. The upgraded Q and its two arms can contribute three centres. If it is a centre, any other original degree-three Q cannot supply a centre arm, because its sole possible adjacent centre is already the upgraded Q. If it is not a centre, these two Q together contribute at most three centres through their arms. Thus |J(A)| ≤ 27 + 1 + 3 + 3 = 34. The lower bound is 65 − 34 + 4 = 35.

**Domino at b = 20.** All Q have degree two in K. No site touches both members of a domino, so each affected Q can gain just one neighbour in A. The six edges around the domino account both for these Q and for any H with an ordinary P chain neighbour in the domino. They contribute at most six centres in all. Thus |J(A)| ≤ 27 + 2 + 6 = 35. The lower bound is 66 − 34 + 4 = 36.

This exhausts both hypotheses. Thus every C ≥ 49 fold has connected K, and every fold has at most 50 contacts. The argument requires only the sequence counts and no search over placements.
