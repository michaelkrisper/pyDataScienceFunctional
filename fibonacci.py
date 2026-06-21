from itertools import repeat, accumulate


def iterate(f, x):
    return accumulate(repeat(x), lambda fx, _: f(fx))


def fib():
    return (y for _, y in iterate(lambda xy: (xy[1], sum(xy)), (0, 1)))


def fib2():
    yield 1
    yield 1
    a, b = 1, 1
    while True:
        yield a+b
        a, b = b, a+b,

fi = fib()
for _ in range(30):
    print(next(fi))
