#To  calculation the finbonacci sequence.

import time
from functools import lru_cache
@lru_cache(maxsize=None)
def fib(n):
    if n<2:
        return n
    return fib(n-1) + fib(n-2)
start = time.time()
result = fib(100)
end = time.time()
print(result)
print("Time taken", end - start , "second")