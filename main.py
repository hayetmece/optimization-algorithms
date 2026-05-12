
from algo_1_greedy import (
    tsp_greedy_deterministic,
    tsp_greedy_nondeterministic,
    knapsack_greedy_deterministic,
    knapsack_greedy_nondeterministic,
    TSP_DISTANCES, CITY_NAMES, KP_ITEMS, KP_CAPACITY
)
from algo_2_local_search import (
    tsp_local_search_first_improvement,
    tsp_local_search_best_improvement,
    kp_local_search_first_improvement,
    kp_local_search_best_improvement,
)
from algo_3_simulated_annealing import (
    tsp_simulated_annealing,
    kp_simulated_annealing,
)
from algo_4_genetic import (
    tsp_genetic_algorithm,
    kp_genetic_algorithm,
)


def run_all():
    tsp_results = {}
    kp_results  = {}

    # ─── TSP ───────────────────────────────────
    print("\n" + "╔" + "═"*53 + "╗")
    print("║" + "  TSP — TRAVELLING SALESMAN PROBLEM".center(53) + "║")
    print("╚" + "═"*53 + "╝")

    _, d = tsp_greedy_deterministic(TSP_DISTANCES)
    tsp_results["Greedy Det."]     = d

    _, d = tsp_greedy_nondeterministic(TSP_DISTANCES)
    tsp_results["Greedy Non-Det."] = d

    _, d = tsp_local_search_first_improvement(TSP_DISTANCES)
    tsp_results["Local Search FI"] = d

    _, d = tsp_local_search_best_improvement(TSP_DISTANCES)
    tsp_results["Local Search BI"] = d

    _, d = tsp_simulated_annealing(TSP_DISTANCES)
    tsp_results["Sim. Annealing"]  = d

    _, d = tsp_genetic_algorithm(TSP_DISTANCES)
    tsp_results["Genetic"]         = d

    # ─── Knapsack ──────────────────────────────
    print("\n" + "╔" + "═"*53 + "╗")
    print("║" + "  KNAPSACK PROBLEM".center(53) + "║")
    print("╚" + "═"*53 + "╝")

    _, v = knapsack_greedy_deterministic(KP_ITEMS, KP_CAPACITY)
    kp_results["Greedy Det."]     = v

    _, v = knapsack_greedy_nondeterministic(KP_ITEMS, KP_CAPACITY)
    kp_results["Greedy Non-Det."] = v

    _, v = kp_local_search_first_improvement(KP_ITEMS, KP_CAPACITY)
    kp_results["Local Search FI"] = v

    _, v = kp_local_search_best_improvement(KP_ITEMS, KP_CAPACITY)
    kp_results["Local Search BI"] = v

    _, v = kp_simulated_annealing(KP_ITEMS, KP_CAPACITY)
    kp_results["Sim. Annealing"]  = v

    _, v = kp_genetic_algorithm(KP_ITEMS, KP_CAPACITY)
    kp_results["Genetic"]         = v

    # ─── مقارنة النتائج ─────────────────────────
    print("\n\n" + "═"*55)
    print("   مقارنة النتائج — TSP (الأقل مسافة أفضل)")
    print("═"*55)
    best_tsp = min(tsp_results.values())
    for name, val in tsp_results.items():
        marker = "  ← أفضل " if val == best_tsp else ""
        print(f"  {name:<20} : {val}{marker}")

    print("\n" + "═"*55)
    print("  مقارنة النتائج — Knapsack (الأكبر قيمة أفضل)")
    print("═"*55)
    best_kp = max(kp_results.values())
    for name, val in kp_results.items():
        marker = "  ← أفضل " if val == best_kp else ""
        print(f"  {name:<20} : {val}{marker}")
    print()


if __name__ == "__main__":
    run_all()