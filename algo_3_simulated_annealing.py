

import random
import math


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



def tsp_distance(tour, dist):
    return sum(dist[tour[i]][tour[i+1]] for i in range(len(tour)-1))

def tsp_2opt_swap(tour, i, j):
    return tour[:i] + tour[i:j+1][::-1] + tour[j+1:]

def kp_value(sol, items):
    return sum(items[i][2] for i in range(len(items)) if sol[i]==1)

def kp_weight(sol, items):
    return sum(items[i][1] for i in range(len(items)) if sol[i]==1)


# ══════════════════════════════════════════════
#  TSP — SIMULATED ANNEALING
# ══════════════════════════════════════════════

def tsp_simulated_annealing(dist,
                             T_initial=100,
                             T_min=0.01,
                             alpha=0.95,
                             iterations_per_T=100,
                             seed=42):
    """
    المعاملات:
    T_initial       : درجة الحرارة الابتدائية (عالية = قبول كل شيء)
    T_min           : درجة الحرارة الدنيا (نوقف عندها)
    alpha           : معدل التبريد (0.95 يعني T تنخفض 5% كل جولة)
    iterations_per_T: عدد المحاولات لكل درجة حرارة
    """
    random.seed(seed)
    n = len(dist)

    # الحل الابتدائي: مسار عشوائي
    cities = list(range(1, n))
    random.shuffle(cities)
    current_tour = [0] + cities + [0]
    current_dist = tsp_distance(current_tour, dist)

    best_tour = current_tour[:]
    best_dist = current_dist

    T = T_initial
    total_accepted = 0
    total_rejected = 0

    print("\n── TSP Simulated Annealing ──")
    print(f"  الحل الابتدائي: {' → '.join(CITY_NAMES[c] for c in current_tour)}")
    print(f"  المسافة الابتدائية: {current_dist}")
    print(f"  T_initial={T_initial}, alpha={alpha}, T_min={T_min}\n")

    phase = 0
    while T > T_min:
        phase += 1
        for _ in range(iterations_per_T):

            
            i = random.randint(1, n - 2)
            j = random.randint(i + 1, n - 1)
            new_tour = tsp_2opt_swap(current_tour, i, j)
            new_dist  = tsp_distance(new_tour, dist)

            delta = new_dist - current_dist  

            if delta < 0:
                
                current_tour = new_tour
                current_dist = new_dist
                total_accepted += 1
            else:
                
                probability = math.exp(-delta / T)
                if random.random() < probability:
                    current_tour = new_tour
                    current_dist = new_dist
                    total_accepted += 1
                else:
                    total_rejected += 1

            #
            if current_dist < best_dist:
                best_tour = current_tour[:]
                best_dist = current_dist

        
        if phase % 10 == 0 or T <= T_min * 1.1:
            print(f"  T={T:6.2f} | أفضل مسافة حتى الآن: {best_dist}")

       
        T *= alpha

    print(f"\n  إجمالي القبول: {total_accepted} | الرفض: {total_rejected}")
    print(f"  أفضل مسار: {' → '.join(CITY_NAMES[c] for c in best_tour)}")
    print(f"  أفضل مسافة: {best_dist}")
    return best_tour, best_dist

def kp_simulated_annealing(items, capacity,
                            T_initial=50,
                            T_min=0.01,
                            alpha=0.95,
                            iterations_per_T=100,
                            seed=42):
    random.seed(seed)
    n = len(items)

    current_sol = [0] * n
    current_val = 0

    best_sol = current_sol[:]
    best_val = current_val

    T = T_initial
    total_accepted = 0
    total_rejected = 0

    print("\n── Knapsack Simulated Annealing ──")
    print(f"  الحل الابتدائي: حقيبة فارغة، قيمة=0")
    print(f"  T_initial={T_initial}, alpha={alpha}, T_min={T_min}\n")

    phase = 0
    while T > T_min:
        phase += 1
        for _ in range(iterations_per_T):

            i = random.randint(0, n - 1)
            new_sol = current_sol[:]
            new_sol[i] = 1 - new_sol[i]

            if kp_weight(new_sol, items) > capacity:
                
                total_rejected += 1
                continue

            new_val = kp_value(new_sol, items)
            delta = new_val - current_val  # موجب = أفضل

            if delta > 0:
                
                current_sol = new_sol
                current_val = new_val
                total_accepted += 1
            else:
               
                probability = math.exp(delta / T)
                if random.random() < probability:
                    current_sol = new_sol
                    current_val = new_val
                    total_accepted += 1
                else:
                    total_rejected += 1

            # احتفظ بالأفضل
            if current_val > best_val:
                best_sol = current_sol[:]
                best_val = current_val

        if phase % 10 == 0 or T <= T_min * 1.1:
            print(f"  T={T:6.2f} | أفضل قيمة حتى الآن: {best_val}")

        T *= alpha

    print(f"\n  إجمالي القبول: {total_accepted} | الرفض: {total_rejected}")
    print(f"  العناصر المختارة: {[items[i][0] for i in range(n) if best_sol[i]==1]}")
    print(f"  أفضل قيمة: {best_val} | الوزن: {kp_weight(best_sol, items)}/{capacity}")
    return best_sol, best_val



if __name__ == "__main__":
    print("=" * 55)
    print("       SIMULATED ANNEALING — TSP")
    print("=" * 55)
    tsp_simulated_annealing(TSP_DISTANCES)

    print("\n" + "=" * 55)
    print("       SIMULATED ANNEALING — KNAPSACK")
    print("=" * 55)
    kp_simulated_annealing(KP_ITEMS, KP_CAPACITY)