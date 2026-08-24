def fib(n):
    """Return the n-th Fibonacci number."""
    if n <= 0:
        return 0
    elif n == 1:
        return 1
    else:
        a, b = 0, 1
        for _ in range(2, n + 1):
            old_a = a
            a, b = b, a + b
            # print(f"for n = {_}: {old_a} + {a} = {b}")
        return b
    
def fib_recursive(n):
    """Return the n-th Fibonacci number using recursion."""
    # print("n=",n, sep="", end=' ')
    if n <= 0:
        # print('returns 0.')
        return 0
    elif n == 1:
        # print('returns 1.')
        return 1
    else:
        result = fib_recursive(n - 1) + fib_recursive(n - 2)
        # print('returns result:', result)
        return result

def memoized_fib(n, memo={}):
    """Return the n-th Fibonacci number using memoization."""
    if n in memo:
        return memo[n]
    if n <= 0:
        return 0
    elif n == 1:
        return 1
    else:
        # print("n",n)
        memo[n] = memoized_fib(n - 1, memo) + memoized_fib(n - 2, memo)
        # print("memo",memo)
        return memo[n]
    
# print(fib(10000))
print(fib_recursive(999))
# print(memoized_fib(1000))