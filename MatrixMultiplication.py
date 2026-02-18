# MatrixMultiplication.py
# Workload tambahan untuk dijalankan di GEM5

N = 3

A = [[1, 2, 3],
     [4, 5, 6],
     [7, 8, 9]]

B = [[9, 8, 7],
     [6, 5, 4],
     [3, 2, 1]]

C = [[0] * N for _ in range(N)]

for i in range(N):
    for j in range(N):
        for k in range(N):
            C[i][j] += A[i][k] * B[k][j]

print("Result of Matrix Multiplication:")
for row in C:
    print(row)
