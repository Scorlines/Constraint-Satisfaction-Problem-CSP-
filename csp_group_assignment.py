import random
import math

# Variabel dan domain
students = ['Ani', 'Budi', 'Citra', 'Dedi', 'Eka']
groups = ['K1', 'K2']

# Constraint Functions
def constraint_1(assignment):  # Ani dan Budi tidak boleh satu kelompok
    if 'Ani' in assignment and 'Budi' in assignment:
        return assignment['Ani'] != assignment['Budi']
    return True

def constraint_2(assignment):  # Citra dan Dedi harus satu kelompok
    if 'Citra' in assignment and 'Dedi' in assignment:
        return assignment['Citra'] == assignment['Dedi']
    return True

def constraint_3(assignment):  # Eka tidak boleh sendirian
    if 'Eka' not in assignment:
        return True
    eka_group = assignment['Eka']
    count = sum(1 for s in students if s in assignment and assignment[s] == eka_group)
    return count >= 2

def constraint_4(assignment):  # Setiap kelompok minimal 2 orang
    count_k1 = sum(1 for s in students if s in assignment and assignment[s] == 'K1')
    count_k2 = sum(1 for s in students if s in assignment and assignment[s] == 'K2')
    return count_k1 >= 2 and count_k2 >= 2

def is_valid(assignment):
    return all([
        constraint_1(assignment),
        constraint_2(assignment),
        constraint_3(assignment),
        constraint_4(assignment)
    ])

# --- BACKTRACKING DENGAN MRV & FORWARD CHECKING ---
def get_unassigned_vars(assignment):
    return [s for s in students if s not in assignment]

def mrv_heuristic(assignment, domains):
    unassigned = get_unassigned_vars(assignment)
    if not unassigned:
        return None
    # Pilih variabel dengan domain terkecil (MRV)
    min_size = float('inf')
    chosen_var = None
    for var in unassigned:
        size = len(domains[var])
        if size < min_size:
            min_size = size
            chosen_var = var
    return chosen_var

def forward_check(var, value, assignment, domains):
    new_domains = {v: list(d) for v, d in domains.items()}
    temp_assign = assignment.copy()
    temp_assign[var] = value

    for s in students:
        if s not in temp_assign:
            possible = []
            for g in groups:
                temp_assign[s] = g
                if is_valid(temp_assign):
                    possible.append(g)
                del temp_assign[s]
            new_domains[s] = possible
            if not new_domains[s]:
                return None  # Failure
    return new_domains

def backtrack(assignment, domains):
    if len(assignment) == len(students):
        return assignment if is_valid(assignment) else None

    var = mrv_heuristic(assignment, domains)
    if var is None:
        return None

    for value in domains[var]:
        assignment[var] = value

        new_domains = forward_check(var, value, assignment, domains)
        if new_domains is not None:
            result = backtrack(assignment, new_domains)
            if result:
                return result

        del assignment[var]

    return None

def solve_with_backtracking():
    domains = {s: ['K1', 'K2'] for s in students}
    assignment = {}
    return backtrack(assignment, domains)

# --- LOCAL SEARCH: HILL CLIMBING ---
def random_assignment():
    return {s: random.choice(groups) for s in students}

def count_violations(assignment):
    violations = 0
    if not constraint_1(assignment):
        violations += 1
    if not constraint_2(assignment):
        violations += 1
    if not constraint_3(assignment):
        violations += 1
    if not constraint_4(assignment):
        violations += 1
    return violations

def get_neighbors(assignment):
    neighbors = []
    for s in students:
        for g in groups:
            if assignment[s] != g:
                neighbor = assignment.copy()
                neighbor[s] = g
                neighbors.append(neighbor)
    return neighbors

def hill_climbing(max_iter=1000):
    current = random_assignment()
    for _ in range(max_iter):
        if is_valid(current):
            return current
        neighbors = get_neighbors(current)
        best = min(neighbors, key=count_violations)
        if count_violations(best) >= count_violations(current):
            # Tidak ada peningkatan, terjebak di local max
            break
        current = best
    return current if is_valid(current) else None

# --- LOCAL SEARCH: SIMULATED ANNEALING ---
def simulated_annealing(max_iter=1000, initial_temp=100, cooling_rate=0.95):
    current = random_assignment()
    if is_valid(current):
        return current

    T = initial_temp
    for _ in range(max_iter):
        if T <= 0:
            break
        neighbor = random.choice(get_neighbors(current))
        delta_e = count_violations(current) - count_violations(neighbor)

        if delta_e > 0 or random.random() < math.exp(delta_e / T):
            current = neighbor
            if is_valid(current):
                return current
        T *= cooling_rate
    return current if is_valid(current) else None

# --- EKSEKUSI ---
print("=== CSP: Pembagian Kelompok Mahasiswa ===")
print("Variabel:", students)
print("Domain:", groups)
print("Constraint:")
print("1. Ani dan Budi tidak boleh satu kelompok")
print("2. Citra dan Dedi harus satu kelompok")
print("3. Eka tidak boleh sendirian")
print("4. Setiap kelompok minimal 2 orang")
print()

while True:
    print("Pilih algoritma:")
    print("1. Backtracking dengan MRV dan Forward Checking")
    print("2. Local Search: Hill Climbing")
    print("3. Local Search: Simulated Annealing")
    print("4. Keluar")
    choice = input("Masukkan pilihan (1/2/3/4): ").strip()
    
    if choice == '1':
        print("\n--- Backtracking dengan MRV dan Forward Checking ---")
        solution = solve_with_backtracking()
        if solution:
            print("Solusi ditemukan:")
            for s, g in solution.items():
                print(f"  {s}: {g}")
        else:
            print("Tidak ditemukan solusi dengan Backtracking.")
    elif choice == '2':
        print("\n--- Local Search: Hill Climbing ---")
        solution = hill_climbing()
        if solution and is_valid(solution):
            print("Solusi ditemukan:")
            for s, g in solution.items():
                print(f"  {s}: {g}")
        else:
            print("Tidak ditemukan solusi (atau terjebak di local max).")
    elif choice == '3':
        print("\n--- Local Search: Simulated Annealing ---")
        solution = simulated_annealing()
        if solution and is_valid(solution):
            print("Solusi ditemukan:")
            for s, g in solution.items():
                print(f"  {s}: {g}")
        else:
            print("Tidak ditemukan solusi (atau tidak konvergen).")
    elif choice == '4':
        print("Keluar dari program.")
        break
    else:
        print("Pilihan tidak valid. Coba lagi.")
    print()
