# Full squares and H components at 21 and 22

Consider S100a with 49 contacts. Assume K is connected and has no holes. The argument works in any bounding rectangle. Count a full square when all four vertices of a lattice unit square are present. These are 2 × 2 sets of sites, distinct from the 3 × 3 squares used to define centres.

**H has at most two components. If there are two, at least 26 of the 27 U labels have all four neighbours in H. In the one-edge case at 21, the M–M edge must lie in a full K square. At most one of the seven low Q can lack a full K square.**

## A local counting identity

Use nearest-neighbour graph components throughout. A low Q has two neighbours in K. An M has three. Each Q has two distinct H arms and no H is an arm of two Q. Let k count H components, s count singleton H components and q count full K squares with two Q. For H define

* I as the number of sites with four H neighbours,
* T as the number of sites with exactly two opposite H neighbours,
* V as the number of unit squares with three H,
* W as the number of those squares whose remaining site lies outside K.

At p(K) = 21 the Q comprise seven lows and an M–M edge, or eight lows and one M. At p(K) = 22 all nine Q are low. Every Q has an adjacent vacancy outside K. Since K has no hole, every site outside H can reach infinity without using H. Thus H has no hole. A bounded face of either lattice graph must be a unit square. Any closed lattice cycle surrounding an absent lattice site would trap it, and adjoining full squares have their common edge present. In particular there is no larger bounded face.

There are 88 edges on 55 H sites. By Euler's formula there are 33 + k full H squares. Counting unordered perpendicular pairs of H edges meeting at each H gives

    4(33 + k) + V = 2·88 − 55 + I + s − T.

Indeed the local counts at H degrees zero through four are 0, 0, 1, 2, 4, with 0 instead of 1 for the opposite pair. Therefore I = 11 + 4k + T + V − s. An interior H cannot have a P chain neighbour, so I ≤ 27.

No full K square contains diagonal Q. Such a pair would have two common H neighbours, because no third Q can occupy the square. At least one of the diagonal Q must be low, as the two M if present are adjacent. That low Q needs both common H as arms. The other Q then has at most one remaining H neighbour available. This is impossible.

The number of full K squares is 44 at 21 and 43 at 22 by the same Euler count, since K has 64 sites and 128 − p(K) edges. Subtract the full H squares and the q squares with two Q. The remainder is precisely V − W. Consequently

    (27 − I) + T + W = 5 − 3k + q + s       at 21,
    (27 − I) + T + W = 6 − 3k + s           at 22.

## Consequences for the M–M edge at 21

Every Q has exactly two H neighbours here. Hence each Q can contribute at most one square with three H. There are 11 − k − q such squares. If q ≤ 1 then 3k ≤ 6 + s. Since s ≤ k − 1, this gives k ≤ 2. If q = 0, the upper limit of nine such squares forces k = 2. Equality in that limit would give a square with three H at each Q. But the counting identity requires s ≥ 1. Any singleton H must be H6, H85 or H96 and hence must be an arm of a Q. Both H arms of any Q contributing a square with three H touch another H. This excludes q = 0.

If q = 1, there are 10 − k squares with three H. At most one Q lacks such a square and the unique possible singleton must be its arm. When k = 1 both high Q each have a square with three H. Their missing neighbours must therefore point to the same side of the edge. Each needs a perpendicular pair of H arms, precluding a missing neighbour on the line of the edge, and their shared square fixes the occupied side.

If q = 2, the M–M edge has an adjacent H–H edge on both sides. Neither M can contribute a square with three H, as its arms are opposite. There are 9 − k squares with three H among seven low Q. This implies k ≥ 2. No H touching either M is a singleton. A singleton must therefore be an arm of a low Q lacking a square. Each such Q can supply at most one singleton arm because S100a has no Q with two singleton H runs beside it. Hence s ≤ k − 2. Substituting this bound into the identity gives 3k ≤ 7 + k − 2, forcing k = 2, s = 0. All seven low Q contribute a square.

At k = 2 the right side of the identity is at most one, so I ≥ 26. If q = 1 and s = 0, equality forces I = 27 and T = W = 0.

## Other cases

At 21 with one M and no edge, q = 0 and 3k ≤ 5 + s. This gives k ≤ 2, and k = 2 forces s = 1 and I = 27. A degree-three M contributes at most two squares with three H. Hence at least seven of the eight lows contribute one each.

At 22, the identity gives 3k ≤ 6 + s, so k ≤ 2, and k = 2 implies I ≥ 26. All 10 − k squares with three H and one Q come from low Q. Thus at most one of the nine lows lacks a full square.

These restrictions are necessary conditions. No assertion of existence, optimality, or global exclusion follows solely from them.
