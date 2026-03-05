def caching_fibonacci():
    # cache for storing calculated Fibonacci numbers
    cache = {}

    def fibonacci(n):
        # base cases
        if n <= 0:
            return 0
        if n == 1:
            return 1

        # check cache
        if n in cache:
            return cache[n]

        # recursive calculation
        cache[n] = fibonacci(n - 1) + fibonacci(n - 2)
        #print(cache)
        return cache[n]
        
    return fibonacci

fib = caching_fibonacci()

#print(fib(7))