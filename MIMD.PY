import multiprocessing
import random
import time

def generate_matrix(n):
    return [[random.randint(1, 10) for _ in range(n)] for _ in range(n)]

def compute_row(args):
    A, B, i = args
    n = len(B)
    row = []
    for j in range(n):
        total = 0
        for k in range(n):
            total += A[i][k] * B[k][j]
        row.append(total)
    return row

if __name__ == "__main__":
    n = 200
    A = generate_matrix(n)
    B = generate_matrix(n)

    start = time.time()

    pool = multiprocessing.Pool()
    result = pool.map(compute_row, [(A, B, i) for i in range(n)])
    pool.close()
    pool.join()

    end = time.time()

    print("MIMD Time:", end - start)