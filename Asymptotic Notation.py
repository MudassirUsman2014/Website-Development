# ==========================================
# 1. Big-O in Action
# ==========================================
def first_middle_last(scores):
    if len(scores) == 0:
        return None, 0
    picks = [scores[0], scores[len(scores) // 2], scores[-1]]
    steps = 3
    return picks, steps


def sum_biggest_average(scores):
    if len(scores) == 0:
        return None, 0
    total = 0
    biggest = scores[0]
    steps = 2
    for score in scores:
        total = total + score
        if score > biggest:
            biggest = score
        steps = steps + 2
    average = total / len(scores)
    steps = steps + 1
    return average, steps


def compare_with_earlier(scores):
    not_bigger = 0
    steps = 0
    for i in range(len(scores)):
        for j in range(i + 1):
            steps = steps + 1
            if scores[j] <= scores[i]:
                not_bigger = not_bigger + 1
    return not_bigger, steps


def run_big_o_in_action():
    print("\n--- 1. Big-O in Action ---")
    print(f"{'n':>6} | {'O(1) steps':>11} {'/1':>4} | {'O(n) steps':>11} {'/n':>6} | {'O(n^2) steps':>13} {'/n^2':>8}")
    print("-" * 74)

    for n in [10, 100, 1000, 2000]:
        scores = list(range(1, n + 1))
        o1_steps = first_middle_last(scores)[1]
        on_steps = sum_biggest_average(scores)[1]
        on2_steps = compare_with_earlier(scores)[1]

        ratio_o1 = o1_steps / 1
        ratio_on = on_steps / n
        ratio_on2 = on2_steps / (n * n)

        print(f"{n:>6} | {o1_steps:>11} {ratio_o1:>4.0f} | {on_steps:>11} {ratio_on:>6.3f} | {on2_steps:>13} {ratio_on2:>8.4f}")


# ==========================================
# 2. Search Performance
# ==========================================
def linear_search(items, target):
    checks = 0
    for i in range(len(items)):
        checks = checks + 1
        if items[i] == target:
            return i, checks
    return -1, checks


def run_search_performance():
    print("\n--- 2. Search Performance ---")
    scores = [3, 7, 2, 9, 4, 1, 8, 5, 6]
    n = len(scores)
    all_checks = []

    for target in scores:
        index, checks = linear_search(scores, target)
        all_checks.append(checks)
        print(f"Target {target} found at index {index} in {checks} check(s)")

    missing = int(input("Pick a number that is not in the list: "))
    index, missing_checks = linear_search(scores, missing)
    print(f"Target {missing} -> index {index}, checks: {missing_checks}")

    average = sum(all_checks) / n
    print(f"Best case: {min(all_checks)} check")
    print(f"Worst case: {max(max(all_checks), missing_checks)} checks")
    print(f"Average case (found): {average:.1f} checks (formula (n + 1)/2 = {(n + 1) / 2:.1f})")


# ==========================================
# 3. Loop Complexity
# ==========================================
def two_loops_in_a_row(n):
    steps = 0
    for i in range(n):
        steps = steps + 1
    for j in range(n):
        steps = steps + 1
    return steps


def loop_inside_loop(n):
    steps = 0
    for i in range(n):
        for j in range(n):
            steps = steps + 1
    return steps


def fixed_inner_loop(n):
    steps = 0
    for i in range(n):
        for j in range(5):
            steps = steps + 1
    return steps


def triangle_loop(n):
    steps = 0
    for i in range(n):
        for j in range(i + 1):
            steps = steps + 1
    return steps


def run_loop_complexity():
    print("\n--- 3. Loop Complexity ---")
    shapes = [
        ("two loops in a row", two_loops_in_a_row),
        ("loop inside loop", loop_inside_loop),
        ("inner loop runs 5 times", fixed_inner_loop),
        ("inner loop runs i + 1 times", triangle_loop),
    ]

    print(f"{'Loop shape':<27} {'n=10':>5} {'n=100':>7} {'n=1000':>9}  {'x10 ratio':>8}  {'Big-O'}")
    print("-" * 74)

    for name, shape in shapes:
        steps_10, steps_100, steps_1000 = shape(10), shape(100), shape(1000)
        ratio = steps_1000 / steps_100 if steps_100 > 0 else 0
        label = "O(n)" if ratio < 30 else "O(n^2)"
        print(f"{name:<27} {steps_10:>5} {steps_100:>7} {steps_1000:>9}  x{ratio:>7.1f}  {label}")


def main():
    while True:
        print("\nAsymptotic Notation Lab")
        print("1. Big-O in Action")
        print("2. Search Performance")
        print("3. Loop Complexity")
        print("4. Run all")
        print("5. Exit")

        choice = input("Choose an option (1-5): ").strip()
        if choice == "1":
            run_big_o_in_action()
        elif choice == "2":
            run_search_performance()
        elif choice == "3":
            run_loop_complexity()
        elif choice == "4":
            run_big_o_in_action()
            run_search_performance()
            run_loop_complexity()
        elif choice == "5":
            break
        else:
            print("Invalid choice. Enter 1-5.")


if __name__ == "__main__":
    main()