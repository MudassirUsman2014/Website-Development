import sys

# ==========================================
# PART 1: Three algorithms, one problem
# Problem: Find the sum of numbers from 1 to n
# ==========================================

def sum_formula(n):
    """Algorithm 1: Math formula (O(1) time)"""
    steps = 1  # Just one calculation
    total = n * (n + 1) // 2
    return total, steps

def sum_loop(n):
    """Algorithm 2: Single loop (O(n) time)"""
    total = 0
    steps = 0
    for i in range(1, n + 1):
        total += i
        steps += 1
    return total, steps

def sum_double_loop(n):
    """Algorithm 3: Double loop (O(n^2) time)"""
    total = 0
    steps = 0
    for i in range(1, n + 1):
        for j in range(1, i + 1):
            total += 1
            steps += 1
    return total, steps

print("=== PART 1: Three Algorithms, One Problem ===")
n_test = 10
res1, s1 = sum_formula(n_test)
res2, s2 = sum_loop(n_test)
res3, s3 = sum_double_loop(n_test)

print(f"Target n = {n_test}")
print(f"1. Formula     -> Sum: {res1} | Steps: {s1}")
print(f"2. Single Loop -> Sum: {res2} | Steps: {s2}")
print(f"3. Double Loop -> Sum: {res3} | Steps: {s3}")
print()


# ==========================================
# PART 2: What happens as n gets bigger?
# Compare how step counts change when n doubles
# ==========================================

print("=== PART 2: What happens as n gets bigger? ===")
print(f"{'n':<6} | {'Formula (O(1))':<15} | {'Loop (O(n))':<12} | {'Double Loop (O(n^2))':<20}")
print("-" * 62)

# Doubling n each time: 10 -> 20 -> 40 -> 80 -> 160
for n in [10, 20, 40, 80, 160]:
    _, steps_f = sum_formula(n)
    _, steps_l = sum_loop(n)
    _, steps_d = sum_double_loop(n)
    print(f"{n:<6} | {steps_f:<15} | {steps_l:<12} | {steps_d:<20}")
print()


# ==========================================
# PART 3: Memory grows with n
# Compare memory used by a running total vs. a list
# ==========================================

def memory_comparison(n):
    # O(1) Space: Just a single running total variable
    running_total = 0
    for i in range(1, n + 1):
        running_total += i
    mem_total = sys.getsizeof(running_total)

    # O(n) Space: Storing all numbers in a list
    numbers_list = []
    for i in range(1, n + 1):
        numbers_list.append(i)
    mem_list = sys.getsizeof(numbers_list)

    return mem_total, mem_list

print("=== PART 3: Memory grows with n ===")
print(f"{'n':<8} | {'Running Total (bytes)':<22} | {'List (bytes)':<15}")
print("-" * 52)

for n in [10, 100, 1000, 10000]:
    mem_var, mem_lst = memory_comparison(n)
    print(f"{n:<8} | {mem_var:<22} | {mem_lst:<15}")