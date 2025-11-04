def combinations(elements, start_index, current_combination, k, all_combinations):
    if len(current_combination) == k:
        all_combinations.append(current_combination.copy())
        return

    for i in range(start_index, len(elements)):
        current_combination.append(elements[i])
        combinations(elements, i + 1, current_combination, k, all_combinations)
        current_combination.pop()


def generate_combinations(elements):
    all_combinations = []
    for k in range(1, len(elements) + 1):
        combinations(elements, 0, [], k, all_combinations)
    return all_combinations


def knap_sack(values,weights,max_weight):
    
    n = len(values)
    indices = [i for i in range(n)]
    
    all_combinations = generate_combinations(indices)
    
    max_value = 0
    best_combination = []
    
    for comb in all_combinations:
        tot_w = 0
        tot_v = 0
        
        for i in comb:
            tot_w = tot_w + weights[i]
            tot_v = tot_v + values[i]
            
        if tot_w <= max_weight and tot_v > max_value:
            max_value = tot_v
            best_combination = comb.copy()
            
    
    return best_combination,max_value



values = [10, 40, 30, 50, 35, 40]
weights = [5, 4, 6, 3, 7, 2]
max_weight = 12

print("=========== KNAPSACK (Brute Force) ===========")
print("Values :", values)
print("Weights:", weights)
print("Max Weight:", max_weight)

best_comb, max_val = knap_sack(values, weights, max_weight)

print("\nBest Combination (item indices):", best_comb)
print("Maximum Value:", max_val)
print("Items Included :", [values[i] for i in best_comb])