

import random
import math

# ─────────────────────────────────────────────
#  نفس بيانات المثال
# ─────────────────────────────────────────────

TSP_DISTANCES = [
    [0,  2,  9, 10,  7],
    [2,  0,  6,  4,  3],
    [9,  6,  0,  3,  5],
    [10, 4,  3,  0,  8],
    [7,  3,  5,  8,  0],
]
CITY_NAMES = ['A', 'B', 'C', 'D', 'E']

KP_ITEMS    = [('A',5,10),('B',4,7),('C',3,6),('D',2,3),('E',6,12)]
KP_CAPACITY = 10


# ─────────────────────────────────────────────
#  دوال مساعدة للـ TSP
# ─────────────────────────────────────────────

def tsp_total_distance(tour, dist):
    """احسب المسافة الكلية للمسار"""
    total = 0
    for i in range(len(tour) - 1):
        total += dist[tour[i]][tour[i+1]]
    return total

def tsp_2opt_swap(tour, i, j):
    """
    2-opt swap: اقلب الجزء بين i و j في المسار
    مثال: [A,B,C,D,E,A] مع i=1,j=3 → [A,C,B,D,E,A]
    """
    new_tour = tour[:i] + tour[i:j+1][::-1] + tour[j+1:]
    return new_tour

def tsp_random_tour(n, seed=None):
    """أنشئ مسار عشوائي (الحل الابتدائي)"""
    if seed:
        random.seed(seed)
    cities = list(range(1, n))   
    random.shuffle(cities)
    return [0] + cities + [0]    


# ─────────────────────────────────────────────
#  دوال مساعدة للـ Knapsack
# ─────────────────────────────────────────────

def kp_value(solution, items):
    """احسب إجمالي القيمة للحل"""
    return sum(items[i][2] for i in range(len(items)) if solution[i] == 1)

def kp_weight(solution, items):
    """احسب إجمالي الوزن للحل"""
    return sum(items[i][1] for i in range(len(items)) if solution[i] == 1)

def kp_is_feasible(solution, items, capacity):
    """هل الحل ممكن (لا يتجاوز السعة)؟"""
    return kp_weight(solution, items) <= capacity

def kp_flip(solution, i):
    """اعكس البت i في الحل (0→1 أو 1→0)"""
    new_sol = solution[:]
    new_sol[i] = 1 - new_sol[i]
    return new_sol

def kp_random_initial(n, capacity, items, seed=None):
    """أنشئ حل ابتدائي عشوائي ممكن"""
    if seed:
        random.seed(seed)
    sol = [0] * n
    for i in random.sample(range(n), n):
        sol[i] = 1
        if not kp_is_feasible(sol, items, capacity):
            sol[i] = 0  
    return sol


#  TSP — LOCAL SEARCH FIRST-IMPROVEMENT


def tsp_local_search_first_improvement(dist, seed=42):
    n = len(dist)
    tour = tsp_random_tour(n, seed)
    current_dist = tsp_total_distance(tour, dist)

    print("\n── TSP Local Search — First Improvement ──")
    print(f"  الحل الابتدائي: {' → '.join(CITY_NAMES[c] for c in tour)}")
    print(f"  المسافة الابتدائية: {current_dist}\n")

    iteration = 0
    improved = True

    while improved:
        improved = False
        # جرب كل أزواج (i,j) للـ 2-opt
        for i in range(1, n - 1):
            for j in range(i + 1, n):
                new_tour = tsp_2opt_swap(tour, i, j)
                new_dist  = tsp_total_distance(new_tour, dist)

                if new_dist < current_dist:
                    iteration += 1
                    print(f"  تحسين {iteration}: swap({CITY_NAMES[tour[i]]},{CITY_NAMES[tour[j]]}) → "
                          f"مسافة {current_dist} → {new_dist}")
                    tour = new_tour
                    current_dist = new_dist
                    improved = True
                    break   

            if improved:
                break       

    print(f"\n  النتيجة النهائية: {' → '.join(CITY_NAMES[c] for c in tour)}")
    print(f"  المسافة النهائية: {current_dist}")
    return tour, current_dist


#  TSP — LOCAL SEARCH BEST-IMPROVEMENT
def tsp_local_search_best_improvement(dist, seed=42):
    n = len(dist)
    tour = tsp_random_tour(n, seed)
    current_dist = tsp_total_distance(tour, dist)

    print("\n── TSP Local Search — Best Improvement ──")
    print(f"  الحل الابتدائي: {' → '.join(CITY_NAMES[c] for c in tour)}")
    print(f"  المسافة الابتدائية: {current_dist}\n")

    iteration = 0

    while True:
        best_tour = tour
        best_dist = current_dist

        for i in range(1, n - 1):
            for j in range(i + 1, n):
                new_tour = tsp_2opt_swap(tour, i, j)
                new_dist  = tsp_total_distance(new_tour, dist)

                if new_dist < best_dist:
                    best_tour = new_tour
                    best_dist = new_dist
                

        if best_dist < current_dist:
            iteration += 1
            print(f"  جولة {iteration}: أفضل تحسين وجدناه → مسافة {current_dist} → {best_dist}")
            tour = best_tour
            current_dist = best_dist
        else:
            break   

    print(f"\n  النتيجة النهائية: {' → '.join(CITY_NAMES[c] for c in tour)}")
    print(f"  المسافة النهائية: {current_dist}")
    return tour, current_dist

#  KNAPSACK — LOCAL SEARCH FIRST-IMPROVEMENT


def kp_local_search_first_improvement(items, capacity, seed=42):
    n = len(items)
    sol = kp_random_initial(n, capacity, items, seed)
    current_val = kp_value(sol, items)

    print("\n── Knapsack Local Search — First Improvement ──")
    print(f"  الحل الابتدائي: {[items[i][0] for i in range(n) if sol[i]==1]}")
    print(f"  القيمة الابتدائية: {current_val} | الوزن: {kp_weight(sol,items)}\n")

    iteration = 0
    improved = True

    while improved:
        improved = False
        for i in range(n):
            new_sol = kp_flip(sol, i)

            
            if kp_is_feasible(new_sol, items, capacity):
                new_val = kp_value(new_sol, items)
                if new_val > current_val:
                    action = "أضفنا" if new_sol[i] == 1 else "حذفنا"
                    iteration += 1
                    print(f"  تحسين {iteration}: {action} {items[i][0]} → قيمة {current_val} → {new_val}")
                    sol = new_sol
                    current_val = new_val
                    improved = True
                    break   

    print(f"\n  النتيجة: {[items[i][0] for i in range(n) if sol[i]==1]}")
    print(f"  القيمة النهائية: {current_val} | الوزن: {kp_weight(sol,items)}/{capacity}")
    return sol, current_val

#  KNAPSACK — LOCAL SEARCH BEST-IMPROVEMENT


def kp_local_search_best_improvement(items, capacity, seed=42):
    n = len(items)
    sol = kp_random_initial(n, capacity, items, seed)
    current_val = kp_value(sol, items)

    print("\n── Knapsack Local Search — Best Improvement ──")
    print(f"  الحل الابتدائي: {[items[i][0] for i in range(n) if sol[i]==1]}")
    print(f"  القيمة الابتدائية: {current_val} | الوزن: {kp_weight(sol,items)}\n")

    iteration = 0

    while True:
        best_sol = sol
        best_val = current_val

        for i in range(n):
            new_sol = kp_flip(sol, i)
            if kp_is_feasible(new_sol, items, capacity):
                new_val = kp_value(new_sol, items)
                if new_val > best_val:
                    best_val = new_val
                    best_sol = new_sol
                    

        if best_val > current_val:
            iteration += 1
            print(f"  جولة {iteration}: أفضل flip في هذه الجولة → قيمة {current_val} → {best_val}")
            sol = best_sol
            current_val = best_val
        else:
            break

    print(f"\n  النتيجة: {[items[i][0] for i in range(n) if sol[i]==1]}")
    print(f"  القيمة النهائية: {current_val} | الوزن: {kp_weight(sol,items)}/{capacity}")
    return sol, current_val


if __name__ == "__main__":
    print("=" * 55)
    print("       LOCAL SEARCH — TSP")
    print("=" * 55)
    tsp_local_search_first_improvement(TSP_DISTANCES)
    tsp_local_search_best_improvement(TSP_DISTANCES)

    print("\n" + "=" * 55)
    print("       LOCAL SEARCH — KNAPSACK")
    print("=" * 55)
    kp_local_search_first_improvement(KP_ITEMS, KP_CAPACITY)
    kp_local_search_best_improvement(KP_ITEMS, KP_CAPACITY)