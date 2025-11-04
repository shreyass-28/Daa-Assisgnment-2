# Function to get input of matrix:
def get_matrix(rows,columns):
    print("\nEnter elements of Matrix:")
    matrix = []
    for i in range(rows):
        row = []
        for j in range(columns):
            val = int(input(f"Matrix[{i}][{j}]: "))
            row.append(val)
        matrix.append(row)
    
    return matrix

#  Function for multiplication of matrix
def multiply_matrix(A,B):
    A_rows,A_columns=len(A), len(A[0])
    B_rows,B_columns=len(B), len(B[0])
    
    if(A_columns != B_rows):
        print("Cannot Multiplyyyy")
        return None

    
  # Create result matrix with zeros
    result = [[0 for i in range(B_columns)] for j in range(A_rows)]
    
    # Multiplication of A and B:
    for i in range(A_rows):
        for j in range(B_columns):
            for k in range(A_columns):
                result[i][j] = result[i][j] + A[i][k] * B[k][j]
    return result    



r1 = int(input("Enter rows of A: "))
c1 = int(input("Enter columns of A: "))
A = get_matrix(r1,c1)

r2 = int(input("\nEnter rows of second matrix: "))
c2 = int(input("Enter columns of second matrix: "))
B = get_matrix(r2,c2)


print("\nMatrix A: ")
for row in A:
    print(row)
    
print("\nMatrix B: ")
for row in B:
    print(row)
    

result = multiply_matrix(A,B)
if(result):
    print("\nResult matrix:")
    for row in result:
        print(row)