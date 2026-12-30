# DSCM4L1 After Class Project: My Running Lap Tracker
# How to run: python3 lap_tracker.py, or paste into one Google Colab cell and press Run.
# Lap 1 earns 1 point, lap 2 earns 3, lap 3 earns 5: each lap earns 2 more than the
# one before, so lap k earns 2*k - 1 points. Find the total after n laps three ways.


def total_formula(n):
    """The odd numbers 1 + 3 + 5 + ... add up to n * n."""
    return n * n, 1


def total_loop(n):
    total, steps = 0, 0
    for lap in range(1, n + 1):
        total += 2 * lap - 1
        steps += 1
    return total, steps


def total_point_by_point(n):
    total, steps = 0, 0
    for lap in range(1, n + 1):
        for _ in range(2 * lap - 1):
            total += 1
            steps += 1
    return total, steps


for n in [5, 50]:
    print("Laps:", n)
    print("  Formula        total =", total_formula(n)[0], "  steps =", total_formula(n)[1])
    print("  Loop           total =", total_loop(n)[0], "  steps =", total_loop(n)[1])
    print("  Point by point total =", total_point_by_point(n)[0], "  steps =", total_point_by_point(n)[1])
    print()

print("Formula: O(1) time. Loop: O(n) time. Point by point: O(n^2) time.")
print("All three keep only a few numbers: O(1) extra space.")

# The running club app should use the formula version because it computes the total in 1 step (O(1) time) with O(1) extra space, even for hundreds of laps.