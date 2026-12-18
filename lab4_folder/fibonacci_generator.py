def gen_fibonacci(n):
    a, b = 0, 1
    for i in range(n):
        yield a
        a,b = b, a + b

for index, value in enumerate(gen_fibonacci(5), start= 1):
    print (f"Fibonacci {index}: {value}")