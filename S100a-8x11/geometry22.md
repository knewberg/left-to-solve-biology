# Board count at p(K) = 22 in 8 × 11

This geometry check for the all-low case uses the same two compressed words and row generator as at 21. It does not test Q placement.

In the [Euler argument](geometry.md), replace E by 106 and F by 43. Require F = 43 and reject every hole of size one or two. For connected K the half-perimeter saving on filling any holes is at most three. For disconnected K, F = 43 implies that within some component there is a nonunit bounded face and therefore a hole. If the hole has size one or two, every one of its sites is adjacent to the component, so none can be occupied by any other component. It remains a hole of K. If it has size at least three, filling it saves at least four. This gives the impossible sum of half-perimeters at most 18 for at least two component sizes with total at least 67.

A singleton vacancy has four K neighbours. A domino consists of two adjacent vacancies each with at least three K neighbours. In the latter test all three other neighbours of each vacancy must be in K, which is exactly enclosure of the domino. For a,b the two colour words, the exclusion is implemented as follows.

```python
m, j = deg(b, 1)
l, k = deg(a, 0)
vacancy = ((j & ~a) | (k & ~b) | (m & ~a & nb(l & ~b, 1))) != 0
```

The independent [row transfer](transfer22.py) uses three excess runs divided between rows and columns. It packs three parts into the mask of forbidden next-row occupancies. The low byte records one-site horizontal gaps with their upper neighbour occupied. The second byte records those gaps continuing into the current row from the previous one, with both rows flanked by occupied sites. Closing either kind of gap below would create a singleton or vertical domino. The third byte records the starting columns of flanked two-site gaps with both sites occupied in the preceding row. Reoccupying both positions below one of these gaps would enclose a horizontal domino.

| Extra row runs | Before symmetry | Retained |
|---:|---:|---:|
| 0 | 1,236,671,692 | 311,290,069 |
| 1 | 1,816,174,302 | 455,814,627 |
| 2 | 851,532,300 | 213,627,973 |
| 3 | 129,729,394 | 32,541,473 |
| Total | 4,034,107,688 | 1,013,274,142 |

The [audit](restore22.py) reconstructs each retained board and weights the ties by the same 4/t rule as at 21. It checks the complete stream against the [independent transfer](transfer22.py) and records the [results](restore22.out). There are 6,818,159,694 raw paths, of which 1,624,918,725 survive the extreme-column and symmetry tests.
