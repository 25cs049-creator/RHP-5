matrix = [
    [10, 20, 30],
    [5, 15, 25],
    [40, 12, 8]
]

cols = len(matrix[0])

for j in range(cols):

    max_val = matrix[0][j]

    for i in range(len(matrix)):
        if matrix[i][j] > max_val:
            max_val = matrix[i][j]

    print("Maximum value in column", j+1, "=", max_val)