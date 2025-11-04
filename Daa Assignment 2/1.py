def permutations(elements,current_permutation,used):
    if(len(current_permutation)) == (len(elements)):
        print(current_permutation)
        return
    
    for i in range(len(elements)):
        if not used[i]:
            used[i] = True
            current_permutation.append(elements[i])
            
            permutations(elements,current_permutation,used)
            
            current_permutation.pop()
            used[i] = False
            

def generate_perm(elements):
    if not elements:
        return
    
    n = len(elements)
    used = [False] * n
    current_perm = []
    
    print(f"---Permutations for {elements}---")
    permutations(elements,current_perm,used)
    
    
elements = [1,2,3]
# used = [False] * len(elements)
# permutations(elements,[],used)
generate_perm(elements)