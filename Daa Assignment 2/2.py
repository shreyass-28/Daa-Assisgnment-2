def combinations(elements,start_index,current_combination,k):
    if len(current_combination) == k:
        print(current_combination)
        return
    
    for i in range(start_index,len(elements)):
        current_combination.append(elements[i])
        combinations(elements,i+1,current_combination,k)
        current_combination.pop()
        
        
        
def generate_combinations(elements,k):
    if not elements or k<=0:
        return
    
    current_combination = []
    
    print(f"---Combinations of size {k} from {elements}---")
    combinations(elements,0,current_combination,k)
    
    
    
elements = [1,2,3,4,5,6]
k = 5
generate_combinations(elements,k)