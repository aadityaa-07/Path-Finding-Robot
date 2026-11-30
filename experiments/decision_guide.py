
import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "results" / "multi_map_summary.csv"
OUT = ROOT / "results" / "decision_guide.md"

df = pd.read_csv(DATA)
lines = [
    "# P27: Pathfinding Algorithm Decision Guide",
    "",
    "## 1. Experimental setup",
    "",
    "Six MovingAI map families were tested with 50 scenarios each.",
    "Metrics include mean runtime, nodes expanded, and path cost.",
    "Results describe this benchmark and are not universal guarantees.",
    "",
    "## 2. Results by map family",
    "",
]

for map_type, group in df.groupby("map_type"):
    valid = group[group["success_rate"] > 0]
    if valid.empty:
        continue

    fastest = valid.loc[valid["mean_runtime_ms"].idxmin()]
    fewest = valid.loc[valid["mean_expanded"].idxmin()]
    # Compare path costs only among grid-constrained algorithms
    comparable = valid[
        ~valid["algorithm"].str.contains("Theta", case=False)
    ]
    optimal = comparable.loc[comparable["mean_path_cost"].idxmin()]

    lines += [
        f"### {str(map_type).upper()}",
        "",
        f"- **Fastest measured:** {fastest['algorithm']} "
        f"({fastest['mean_runtime_ms']:.4f} ms mean runtime).",
        f"- **Fewest expansions:** {fewest['algorithm']} "
        f"({fewest['mean_expanded']:.2f} mean nodes).",
        f"- **Lowest mean path cost (grid-constrained):** {optimal['algorithm']} "
        f"({optimal['mean_path_cost']:.3f}).",
        "",
    ]

lines += [
    "## 3. Practical decision guide",
    "",
    "- **A-star:** A strong default when an admissible heuristic and "
    "optimal paths are important.",
    "- **Dijkstra:** Useful as a heuristic-free optimal baseline; "
    "it may expand many more nodes.",
    "- **Weighted A-star:** Consider when runtime matters and a small "
    "increase in path cost is acceptable. Validate the trade-off.",
    "- **Bidirectional A-star:** Can reduce search in suitable problems, "
    "but implementation overhead may outweigh benefits.",
    "- **Theta-star:** Consider when any-angle paths are needed; this "
    "project has implemented and benchmarked it.",
    "",
    "Choose using the measured metrics, success rate, movement rules, "
    "and path-quality requirements—not runtime alone.",
    "",
    "## 4. Research-paper discussion",
    "",
    "**Moghadam, S. K., Ebrahimi, M., and Harabor, D. D. (2024).**",
    "*Guards: Benchmarks for weighted grid-based pathfinding.*",
    "Expert Systems with Applications, 249, Article 123719.",
    "",
    "Paper: https://doi.org/10.1016/j.eswa.2024.123719",
    "",
    "The paper investigates how different pathfinding algorithms "
    "perform on weighted grid maps, where cells have different "
    "traversal costs. Unlike ordinary binary grids, weighted maps "
    "represent environments in which moving through certain cells "
    "requires more cost than others.",

    "The authors introduce the Guards benchmark dataset to support "
    "systematic evaluation of weighted grid-based pathfinding. "
    "They examine how the distribution and complexity of terrain "
    "weights influence search performance and algorithm runtime. "
    "The study also discusses measures for characterising map "
    "weight complexity and comparing algorithm performance across "
    "different environments.",

    "An important takeaway is that no single pathfinding algorithm "
    "should be assumed to perform best on every map. The structure "
    "and cost distribution of the environment can influence the "
    "number of nodes explored and the computational effort required.",

    "This research is relevant to P27 because our project also "
    "compares pathfinding algorithms across different map families. "
    "We evaluate six MovingAI map families using 50 scenarios each "
    "and record runtime, expanded nodes, and path cost. This allows "
    "us to observe how algorithm performance changes with map type.",

    "However, our current experiments use binary obstacle/free-cell "
    "maps with uniform movement costs. Therefore, we do not reproduce "
    "the weighted-terrain experiments presented in the paper. "
    "A future extension could assign different traversal costs to "
    "free cells and investigate whether the algorithm rankings "
    "change under weighted conditions.",

    "Overall, the paper supports the importance of reproducible "
    "benchmarks and environment-specific algorithm evaluation. "
    "It provides a useful research foundation for extending P27 "
    "beyond uniform-cost grid environments.",
    "",
    "## 5. Limitations",
    "",
    "- Results cover six selected map families and 50 scenarios per family.",
    "- Runtime is affected by the computer, Python, and implementation details.",
    "- Equal mean costs do not prove every algorithm returned identical paths.",
    "- Theta* was tested, but its performance should be compared using "
    "the same scenarios and metrics as the other algorithms.",
    "",
]

OUT.write_text("\n".join(lines), encoding="utf-8")
print("Decision guide saved to:", OUT)
print("Map families included:", df["map_type"].nunique())
print("Algorithms represented:", df["algorithm"].nunique())
