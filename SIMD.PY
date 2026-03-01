import numpy as np
import time

n = 200
A = np.random.randint(1, 10, (n, n))
B = np.random.randint(1, 10, (n, n))

start = time.time()
C = np.dot(A, B)
end = time.time()

print("SIMD (NumPy) Time:", end - start)