def knapsack_binary(weights, values, capacity):
    n = len(weights)
    max_value = 0
    best_set = []

    for i in range(1 << n):  # 0 to 2^n - 1
        total_w = total_v = 0
        chosen = []
        for j in range(n):
            if i & (1 << j):
                total_w += weights[j]
                total_v += values[j]
                chosen.append(j)
        if total_w <= capacity and total_v > max_value:
            max_value = total_v
            best_set = chosen

    print(f"Best Set (indices): {best_set}")
    print(f"Maximum Value: {max_value}")

weights = [2, 3, 4, 5, 9, 7]
values = [3, 4, 8, 8, 10, 6]
capacity = 15
knapsack_binary(weights, values, capacity)