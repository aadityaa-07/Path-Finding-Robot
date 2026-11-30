# P27: Pathfinding Algorithm Decision Guide

## 1. Experimental setup

Six MovingAI map families were tested with 50 scenarios each.
Metrics include mean runtime, nodes expanded, and path cost.
Results describe this benchmark and are not universal guarantees.

## 2. Results by map family

### DA2

- **Fastest measured:** Weighted A* (w=3) (0.0321 ms mean runtime).
- **Fewest expansions:** Theta* (11.42 mean nodes).
- **Lowest mean path cost (grid-constrained):** A* (12.340).

### DAO

- **Fastest measured:** Weighted A* (w=3) (0.0298 ms mean runtime).
- **Fewest expansions:** Theta* (10.60 mean nodes).
- **Lowest mean path cost (grid-constrained):** A* (12.200).

### MAZE

- **Fastest measured:** Weighted A* (w=3) (0.0353 ms mean runtime).
- **Fewest expansions:** Weighted A* (w=3) (18.10 mean nodes).
- **Lowest mean path cost (grid-constrained):** A* (10.960).

### RANDOM

- **Fastest measured:** Weighted A* (w=3) (0.0329 ms mean runtime).
- **Fewest expansions:** Theta* (12.36 mean nodes).
- **Lowest mean path cost (grid-constrained):** A* (12.280).

### ROOM

- **Fastest measured:** Weighted A* (w=3) (0.0426 ms mean runtime).
- **Fewest expansions:** Weighted A* (w=3) (19.12 mean nodes).
- **Lowest mean path cost (grid-constrained):** A* (11.500).

### SC1

- **Fastest measured:** Weighted A* (w=3) (0.0328 ms mean runtime).
- **Fewest expansions:** Theta* (10.76 mean nodes).
- **Lowest mean path cost (grid-constrained):** A* (12.640).

## 3. Practical decision guide

- **A-star:** A strong default when an admissible heuristic and optimal paths are important.
- **Dijkstra:** Useful as a heuristic-free optimal baseline; it may expand many more nodes.
- **Weighted A-star:** Consider when runtime matters and a small increase in path cost is acceptable. Validate the trade-off.
- **Bidirectional A-star:** Can reduce search in suitable problems, but implementation overhead may outweigh benefits.
- **Theta-star:** Consider when any-angle paths are needed; this project has implemented and benchmarked it.

Choose using the measured metrics, success rate, movement rules, and path-quality requirements—not runtime alone.

## 4. Research-paper discussion

**Moghadam, S. K., Ebrahimi, M., and Harabor, D. D. (2024).**
*Guards: Benchmarks for weighted grid-based pathfinding.*
Expert Systems with Applications, 249, Article 123719.

Paper: https://doi.org/10.1016/j.eswa.2024.123719

The paper investigates how different pathfinding algorithms perform on weighted grid maps, where cells have different traversal costs. Unlike ordinary binary grids, weighted maps represent environments in which moving through certain cells requires more cost than others.
The authors introduce the Guards benchmark dataset to support systematic evaluation of weighted grid-based pathfinding. They examine how the distribution and complexity of terrain weights influence search performance and algorithm runtime. The study also discusses measures for characterising map weight complexity and comparing algorithm performance across different environments.
An important takeaway is that no single pathfinding algorithm should be assumed to perform best on every map. The structure and cost distribution of the environment can influence the number of nodes explored and the computational effort required.
This research is relevant to P27 because our project also compares pathfinding algorithms across different map families. We evaluate six MovingAI map families using 50 scenarios each and record runtime, expanded nodes, and path cost. This allows us to observe how algorithm performance changes with map type.
However, our current experiments use binary obstacle/free-cell maps with uniform movement costs. Therefore, we do not reproduce the weighted-terrain experiments presented in the paper. A future extension could assign different traversal costs to free cells and investigate whether the algorithm rankings change under weighted conditions.
Overall, the paper supports the importance of reproducible benchmarks and environment-specific algorithm evaluation. It provides a useful research foundation for extending P27 beyond uniform-cost grid environments.

## 5. Limitations

- Results cover six selected map families and 50 scenarios per family.
- Runtime is affected by the computer, Python, and implementation details.
- Equal mean costs do not prove every algorithm returned identical paths.
- Theta* was tested, but its performance should be compared using the same scenarios and metrics as the other algorithms.
