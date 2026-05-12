
import random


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


# ─── Fitness ────────────────────────────────
def tsp_fitness(chromosome, dist):
    """
    الـ fitness = المسافة الكلية للمسار
    (نريد تقليلها، لذلك الأقل هو الأفضل)
    """
    n = len(chromosome)
    total = 0
    for i in range(n):
        total += dist[chromosome[i]][chromosome[(i+1) % n]]
    return total

# ─── Init Population ────────────────────────
def tsp_init_population(pop_size, n_cities, seed=42):
    """أنشئ مجموعة من المسارات العشوائية"""
    random.seed(seed)
    population = []
    for _ in range(pop_size):
        chrom = list(range(n_cities))
        random.shuffle(chrom)
        population.append(chrom)
    return population

# ─── Selection: Tournament ──────────────────
def tsp_tournament_selection(population, dist, k=3):
    """
    اختر k أفراد عشوائياً، أعِد الأفضل بينهم
    (الأقل مسافة)
    """
    competitors = random.sample(population, k)
    return min(competitors, key=lambda c: tsp_fitness(c, dist))

# ─── Crossover: Order Crossover (OX) ────────
def tsp_ox_crossover(parent1, parent2):
    """
    Order Crossover (OX):
    1. خذ جزءاً عشوائياً من الأب
    2. أكمل بباقي مدن الأم بالترتيب (بدون تكرار)

    مثال:
    أب:    [A, B, | C, D, E |, A]
    أم:    [C, A, E, B, D]
    جزء محمول: [C, D, E]
    من الأم بالترتيب: A, B
    النتيجة: [A, B, C, D, E]
    """
    n = len(parent1)
    # اختر نقطتي قطع عشوائيتين
    start, end = sorted(random.sample(range(n), 2))

    # الجزء المحمول من الأب
    child = [None] * n
    child[start:end+1] = parent1[start:end+1]

    # أكمل من الأم بالترتيب
    pointer = (end + 1) % n
    for gene in parent2[end+1:] + parent2[:end+1]:
        if gene not in child:
            child[pointer] = gene
            pointer = (pointer + 1) % n

    return child

# ─── Mutation: Swap ─────────────────────────
def tsp_swap_mutation(chromosome, mutation_rate=0.1):
    """
    بادل مدينتين عشوائيتين باحتمال mutation_rate
    """
    chrom = chromosome[:]
    if random.random() < mutation_rate:
        i, j = random.sample(range(len(chrom)), 2)
        chrom[i], chrom[j] = chrom[j], chrom[i]
    return chrom


def tsp_genetic_algorithm(dist,
                           pop_size=20,
                           generations=100,
                           mutation_rate=0.1,
                           tournament_k=3,
                           seed=42):
    random.seed(seed)
    n = len(dist)

    
    population = tsp_init_population(pop_size, n, seed)

    
    best_chrom = min(population, key=lambda c: tsp_fitness(c, dist))
    best_dist  = tsp_fitness(best_chrom, dist)

    print("\n── TSP Genetic Algorithm ──")
    print(f"  المجتمع: {pop_size} فرد | الأجيال: {generations}")
    print(f"  أفضل حل ابتدائي: {[CITY_NAMES[c] for c in best_chrom]} → مسافة={best_dist}\n")

    for gen in range(generations):
        new_population = []

        
        elite = min(population, key=lambda c: tsp_fitness(c, dist))
        new_population.append(elite[:])

        
        while len(new_population) < pop_size:
           
            parent1 = tsp_tournament_selection(population, dist, tournament_k)
            parent2 = tsp_tournament_selection(population, dist, tournament_k)

          
            child = tsp_ox_crossover(parent1, parent2)

           
            child = tsp_swap_mutation(child, mutation_rate)

            new_population.append(child)

        population = new_population

       
        gen_best = min(population, key=lambda c: tsp_fitness(c, dist))
        gen_dist = tsp_fitness(gen_best, dist)
        if gen_dist < best_dist:
            best_chrom = gen_best[:]
            best_dist  = gen_dist

       
        if (gen + 1) % 20 == 0:
            print(f"  الجيل {gen+1:3d}: أفضل مسافة = {best_dist}")

    print(f"\n  أفضل مسار: {[CITY_NAMES[c] for c in best_chrom]} + عودة للبداية")
    print(f"  أفضل مسافة: {best_dist}")
    return best_chrom, best_dist


# ─── Fitness ────────────────────────────────
def kp_fitness(chromosome, items, capacity):
    """
    الـ fitness = القيمة الكلية إن كان الوزن ممكناً
    إذا تجاوز الوزن → عقوبة (penalty) كبيرة
    """
    total_weight = sum(items[i][1] for i in range(len(items)) if chromosome[i]==1)
    total_value  = sum(items[i][2] for i in range(len(items)) if chromosome[i]==1)

    if total_weight > capacity:
       
        penalty = (total_weight - capacity) * 10
        return total_value - penalty
    return total_value

# ─── Init Population ────────────────────────
def kp_init_population(pop_size, n, seed=42):
    random.seed(seed)
    return [[random.randint(0,1) for _ in range(n)] for _ in range(pop_size)]

# ─── Selection: Tournament ──────────────────
def kp_tournament_selection(population, items, capacity, k=3):
    competitors = random.sample(population, k)
    return max(competitors, key=lambda c: kp_fitness(c, items, capacity))

# ─── Crossover: Single-Point ─────────────────
def kp_single_point_crossover(parent1, parent2):
    """
    Single-Point Crossover:
    اختر نقطة قطع عشوائية، خذ ما قبلها من الأب وما بعدها من الأم

    مثال:
    أب: [1, 0, 1, | 0, 1]
    أم: [0, 1, 0, | 1, 1]
    نقطة القطع = 3
    الابن: [1, 0, 1, 1, 1]
    """
    n = len(parent1)
    point = random.randint(1, n - 1)
    return parent1[:point] + parent2[point:]


def kp_bit_flip_mutation(chromosome, mutation_rate=0.1):
    """اعكس كل بت باحتمال mutation_rate"""
    return [1 - gene if random.random() < mutation_rate else gene
            for gene in chromosome]

def kp_repair(chromosome, items, capacity):
    """
    إذا تجاوز الوزن → احذف العنصر الأقل نسبة v/w
    حتى يصبح الحل ممكناً
    """
    chrom = chromosome[:]
    while True:
        total_w = sum(items[i][1] for i in range(len(items)) if chrom[i]==1)
        if total_w <= capacity:
        
         selected = [(items[i][2]/items[i][1], i) for i in range(len(items)) if chrom[i]==1]
        if not selected:
            break
        _, worst_idx = min(selected)
        chrom[worst_idx] = 0  # احذفه
    return chrom

def kp_genetic_algorithm(items, capacity,
                          pop_size=20,
                          generations=100,
                          mutation_rate=0.1,
                          seed=42):
    random.seed(seed)
    n = len(items)

    
    population = kp_init_population(pop_size, n, seed)
    
    population = [kp_repair(c, items, capacity) for c in population]

    best_chrom = max(population, key=lambda c: kp_fitness(c, items, capacity))
    best_val   = kp_fitness(best_chrom, items, capacity)

    print("\n── Knapsack Genetic Algorithm ──")
    print(f"  المجتمع: {pop_size} فرد | الأجيال: {generations}")
    sel = [items[i][0] for i in range(n) if best_chrom[i]==1]
    wt  = sum(items[i][1] for i in range(n) if best_chrom[i]==1)
    print(f"  أفضل حل ابتدائي: {sel} → قيمة={best_val}, وزن={wt}\n")

    for gen in range(generations):
        new_population = []

     
        elite = max(population, key=lambda c: kp_fitness(c, items, capacity))
        new_population.append(elite[:])

        while len(new_population) < pop_size:
           
            parent1 = kp_tournament_selection(population, items, capacity)
            parent2 = kp_tournament_selection(population, items, capacity)

         
            child = kp_single_point_crossover(parent1, parent2)

            
            child = kp_bit_flip_mutation(child, mutation_rate)

          
            child = kp_repair(child, items, capacity)

            new_population.append(child)

        population = new_population

        gen_best = max(population, key=lambda c: kp_fitness(c, items, capacity))
        gen_val  = kp_fitness(gen_best, items, capacity)
        if gen_val > best_val:
            best_chrom = gen_best[:]
            best_val   = gen_val

        if (gen + 1) % 20 == 0:
            print(f"  الجيل {gen+1:3d}: أفضل قيمة = {best_val}")

    sel = [items[i][0] for i in range(n) if best_chrom[i]==1]
    wt  = sum(items[i][1] for i in range(n) if best_chrom[i]==1)
    print(f"\n  أفضل تركيبة: {sel}")
    print(f"  أفضل قيمة: {best_val} | الوزن: {wt}/{capacity}")
    return best_chrom, best_val


# ══════════════════════════════════════════════
#  تشغيل
# ══════════════════════════════════════════════

if __name__ == "__main__":
    print("=" * 55)
    print("       GENETIC ALGORITHM — TSP")
    print("=" * 55)
    tsp_genetic_algorithm(TSP_DISTANCES)

    print("\n" + "=" * 55)
    print("       GENETIC ALGORITHM — KNAPSACK")
    print("=" * 55)
    kp_genetic_algorithm(KP_ITEMS, KP_CAPACITY)