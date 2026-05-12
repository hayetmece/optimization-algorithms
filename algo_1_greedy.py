

import random
import math


# TSP: مصفوفة المسافات بين 5 مدن (0=A, 1=B, 2=C, 3=D, 4=E)
TSP_DISTANCES = [
    [0,  2,  9, 10,  7],
    [2,  0,  6,  4,  3],
    [9,  6,  0,  3,  5],
    [10, 4,  3,  0,  8],
    [7,  3,  5,  8,  0],
]
CITY_NAMES = ['A', 'B', 'C', 'D', 'E']

# Knapsack: قائمة عناصر (اسم, وزن, قيمة)
KP_ITEMS = [
    ('A', 5, 10),
    ('B', 4,  7),
    ('C', 3,  6),
    ('D', 2,  3),
    ('E', 6, 12),
]
KP_CAPACITY = 10  # سعة الحقيبة

#  TSP — GREEDY DETERMINISTIC


def tsp_greedy_deterministic(dist, start=0):
    n = len(dist)
    visited = [False] * n       
    tour = [start]              
    visited[start] = True

    print("\n── TSP Greedy Deterministic ──")
    print(f"نبدأ من المدينة: {CITY_NAMES[start]}")

    for step in range(n - 1):
        current = tour[-1]       # موقعنا الحالي
        nearest = -1
        nearest_dist = math.inf

       
        for city in range(n):
            if not visited[city] and dist[current][city] < nearest_dist:
                nearest = city
                nearest_dist = dist[current][city]

        tour.append(nearest)
        visited[nearest] = True
        print(f"  خطوة {step+1}: من {CITY_NAMES[current]} → {CITY_NAMES[nearest]} "
              f"(مسافة = {nearest_dist})")

    
    return_dist = dist[tour[-1]][start]
    tour.append(start)
    print(f"  عودة: من {CITY_NAMES[tour[-2]]} → {CITY_NAMES[start]} "
          f"(مسافة = {return_dist})")

    total = sum(dist[tour[i]][tour[i+1]] for i in range(len(tour)-1))
    print(f"\n  المسار: {' → '.join(CITY_NAMES[c] for c in tour)}")
    print(f"  المسافة الكلية: {total}")
    return tour, total


#  TSP — GREEDY NON-DETERMINISTIC


def tsp_greedy_nondeterministic(dist, start=0, k=2, seed=None):
    if seed is not None:
        random.seed(seed)

    n = len(dist)
    visited = [False] * n
    tour = [start]
    visited[start] = True

    print("\n── TSP Greedy Non-Deterministic ──")
    print(f"نبدأ من: {CITY_NAMES[start]}  |  k={k} (نختار عشوائياً من أقرب {k} مدن)")

    for step in range(n - 1):
        current = tour[-1]

        
        candidates = [
            (dist[current][city], city)
            for city in range(n) if not visited[city]
        ]
        candidates.sort()

        
        top_k = candidates[:k]
        chosen_dist, chosen = random.choice(top_k)

        tour.append(chosen)
        visited[chosen] = True
        print(f"  خطوة {step+1}: من {CITY_NAMES[current]} → اخترنا {CITY_NAMES[chosen]} "
              f"(من بين {[CITY_NAMES[c] for _,c in top_k]}, مسافة={chosen_dist})")

    return_dist = dist[tour[-1]][start]
    tour.append(start)
    print(f"  عودة: من {CITY_NAMES[tour[-2]]} → {CITY_NAMES[start]} "
          f"(مسافة = {return_dist})")

    total = sum(dist[tour[i]][tour[i+1]] for i in range(len(tour)-1))
    print(f"\n  المسار: {' → '.join(CITY_NAMES[c] for c in tour)}")
    print(f"  المسافة الكلية: {total}")
    return tour, total

#  KNAPSACK — GREEDY DETERMINISTIC


def knapsack_greedy_deterministic(items, capacity):
    print("\n── Knapsack Greedy Deterministic ──")
    print(f"  سعة الحقيبة: {capacity} kg\n")

    
    items_ratio = sorted(items, key=lambda x: x[2]/x[1], reverse=True)

    print("  الترتيب حسب نسبة القيمة/الوزن:")
    for name, w, v in items_ratio:
        print(f"    {name}: وزن={w}, قيمة={v}, نسبة={v/w:.2f}")

    selected = []
    total_weight = 0
    total_value  = 0

    print("\n  عملية الاختيار:")
    for name, w, v in items_ratio:
        if total_weight + w <= capacity:
            selected.append(name)
            total_weight += w
            total_value  += v
            print(f"     أخذنا {name} | وزن متراكم={total_weight} | قيمة متراكمة={total_value}")
        else:
            print(f"     تركنا {name} | وزنه={w} يتجاوز المتبقي={capacity - total_weight}")

    print(f"\n  العناصر المختارة: {selected}")
    print(f"  الوزن الكلي: {total_weight} / {capacity}")
    print(f"  القيمة الكلية: {total_value}")
    return selected, total_value

#  KNAPSACK — GREEDY NON-DETERMINISTIC

def knapsack_greedy_nondeterministic(items, capacity, k=2, seed=None):
    if seed is not None:
        random.seed(seed)

    print("\n── Knapsack Greedy Non-Deterministic ──")
    print(f"  سعة الحقيبة: {capacity} kg  |  k={k}\n")

    remaining = list(items)  # العناصر المتبقية
    selected = []
    total_weight = 0
    total_value  = 0

    while remaining:
        # فلتر: فقط العناصر التي تسع في الحقيبة
        feasible = [(n, w, v) for n, w, v in remaining
                    if total_weight + w <= capacity]
        if not feasible:
            break

        # رتب حسب نسبة v/w وخذ أفضل k
        feasible_sorted = sorted(feasible, key=lambda x: x[2]/x[1], reverse=True)
        top_k = feasible_sorted[:k]

        # اختر عشوائياً من أفضل k عناصر
        chosen = random.choice(top_k)
        name, w, v = chosen

        selected.append(name)
        total_weight += w
        total_value  += v
        remaining.remove(chosen)

        top_names = [x[0] for x in top_k]
        print(f"  اخترنا {name} من {top_names} | وزن={total_weight} | قيمة={total_value}")

    print(f"\n  العناصر المختارة: {selected}")
    print(f"  الوزن الكلي: {total_weight} / {capacity}")
    print(f"  القيمة الكلية: {total_value}")
    return selected, total_value


# ══════════════════════════════════════════════
#  تشغيل كل شيء
# ══════════════════════════════════════════════

if __name__ == "__main__":
    print("=" * 55)
    print("       GREEDY — TSP")
    print("=" * 55)
    tsp_greedy_deterministic(TSP_DISTANCES, start=0)
    tsp_greedy_nondeterministic(TSP_DISTANCES, start=0, k=2, seed=42)

    print("\n" + "=" * 55)
    print("       GREEDY — KNAPSACK")
    print("=" * 55)
    knapsack_greedy_deterministic(KP_ITEMS, KP_CAPACITY)
    knapsack_greedy_nondeterministic(KP_ITEMS, KP_CAPACITY, k=2, seed=42)