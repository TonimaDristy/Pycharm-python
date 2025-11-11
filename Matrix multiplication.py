# Taking input for the first matrix
rows1 = int(input("Enter number of rows for Matrix 1: "))
cols1 = int(input("Enter number of columns for Matrix 1: "))
matrix1 = []
for i in range(rows1):
    row = list(map(int, input(f"Enter row {i+1} of Matrix 1 (space-separated): ").split()))
    matrix1.append(row)

# Taking input for the second matrix
rows2 = int(input("Enter number of rows for Matrix 2: "))
cols2 = int(input("Enter number of columns for Matrix 2: "))
matrix2 = []
for i in range(rows2):
    row = list(map(int, input(f"Enter row {i+1} of Matrix 2 (space-separated): ").split()))
    matrix2.append(row)

# Check if multiplication is possible
if cols1 != rows2:
    print("Matrix multiplication is not possible. Number of columns of Matrix 1 must equal number of rows of Matrix 2.")
else:
    # Initialize the result matrix
    result = [[0 for _ in range(cols2)] for _ in range(rows1)]

    # Perform matrix multiplication
    for i in range(rows1):
        for j in range(cols2):
            for k in range(cols1):
                result[i][j] += matrix1[i][k] * matrix2[k][j]

    # Print the result matrix
    print("Result of Matrix Multiplication:")
    for row in result:
        print(row)
