# Counting connected K without holes at half-perimeter 21

The box is 8 × 11, with 64 K sites, 32 of each checkerboard colour. A hole means a finite component of the complement joined by horizontal and vertical unit steps. The test below concerns K. It does not require H to be connected or to have a particular complement.

## Two local tests

Let F count the fully occupied 2 × 2 squares in K. Call a vacant site surrounded if all four of its unit neighbours are in K. For this box and half-perimeter, K is connected without holes **if and only if F = 44 and no vacant site is surrounded**.

Draw the planar graph with the occupied sites as vertices and all occupied unit adjacencies as edges. There are 64 vertices and 2·64 − 21 = 107 edges. If connected it has 107 − 64 + 1 = 44 bounded faces by Euler's formula. Each filled square contributes a distinct unit face. Any nonunit bounded face encloses a vacant site. Indeed, the face is a union of elementary square interiors and the intervening parts of the grid. If it contains more than one such square, one separating grid edge is absent. At least one endpoint of that edge must be vacant. A walk on vacant sites cannot cross the occupied graph, so this vacancy lies in a hole. Hence connected K without holes passes both tests.

Conversely, suppose K passes both tests. If there are k > 1 connected components, summing their individual bounded-face counts gives 107 − 64 + k > 44. All filled squares are internal to one component. Thus some individual component has a nonunit bounded face and a hole in its own complement. A singleton hole there would have four neighbours in the component, hence could not be occupied by a different component. This would be a surrounded vacancy in K.

If such a hole has at least two sites, filling it decreases the component's half-perimeter by at least three. The sum of component half-perimeters would drop to at most 18 at a total size of at least 66. Count the filled component and all others separately, even if they overlap after filling. Each n-site set has half-perimeter at least twice the square root of n by the occupied row and column counts. The sum for two or more positive sizes totalling at least 66 is at least 2 + 2√65 > 18, by merging all but one size and minimizing at an endpoint. Both possibilities are impossible. Thus K is connected. Now filling its holes would leave a connected set still spanning 19 rows and columns in total, saving at most two. Any hole must be a singleton, already excluded.

For the compressed masks a and b of even and odd geometric colour, raw index x + 11y is stored at bit floor((x + 11y)/2). With the upper-left site at bit i in a, the right, lower and diagonal sites are at i, i+5 in b and i+6 in a. Starting in b gives i+1, i+6 in a and i+6 in b. Intersecting those four bits and counting them over both colours gives F. To detect a surrounded vacancy, intersect the four shifted neighbours of either colour and remove occupied sites of that colour. Three unused columns separate rows, so these shifts cannot create a square or surrounded vacancy across the row boundary.

## Independent transfer

The [audit](geometry.py) counts all connected boards without holes from whole rows. If r is the number of row runs in excess of eleven, the excess for columns is 2 − r. Thus r is 0, 1 or 2. The recursion starts with both excess counts available, both colour quotas of 32 and no previous row.

* Choose a nonempty row with at most the remaining row excess plus one runs. The mask of previously seen columns missing in the last row is called closed. Each chosen bit in a closed column consumes one column reopening. The new closed mask contains the formerly closed or previously present columns outside this row.
* Record each occupied component of the partial board by its sites in the last row. Begin the new frontier with the individual runs in the new row. For each previous component merge all frontier groups with an overlap in the corresponding columns. Reject if there is no overlap, since the component cannot reach any later row. The resulting disjoint masks record exactly the connected components still present.
* Record each vacancy in the new row flanked by occupied sites on both sides with an occupied site above. Forbid occupancy directly beneath any such vacancy. This excludes exactly the singleton holes. No larger hole is possible on a connected terminal board by the perimeter argument.
* Subtract the row's populations and swap the colour quotas because the row origin changes colour. If k rows remain, each quota is between 0 and 4k. The remaining area is at least k plus the remaining row excess. A closed column can occur again only by spending one reopening, giving the upper bound in the recursion.
* Accept precisely when all eight columns have appeared, both quotas and both excess counts are exhausted, and exactly one component remains.

The recursion uses Python integers. Its counts are compared with a second calculation on the search stream. The latter checks the two local tests, both colour totals, row and column excess counts, and the score from the first three rows under each of the four rectangular symmetries. If t transformations attain the minimum score including ties, each retained board in the orbit contributes 4/t to the count before symmetry. This holds even with a stabilizer of size b, since t/b of the 4/b distinct boards are retained. The code scales all these weights by twelve for pure integer arithmetic.

| Extra row runs | Independent count before symmetry | Retained after symmetry |
|---:|---:|---:|
| 0 | 286,925,104 | 72,250,740 |
| 1 | 255,688,112 | 64,188,450 |
| 2 | 56,535,212 | 14,195,415 |
| Total | 599,148,428 | 150,634,605 |

Of 186,108,272 generated tight boards including symmetry ties, 16,241,762 fail only the square count, 2,311,743 fail only the vacancy test and 16,920,162 fail both. The remaining 150,634,605 give precisely the three independent totals when weighted. The [recorded audit](geometry.out) checks the layout stage. Testing the chain labels and completions is a separate part of the proof.
