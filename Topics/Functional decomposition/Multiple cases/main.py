def f1(x):
    return f(x)


def f2(x):
    return f(x)


def f3(x):
    return f(x)


def f(x):
    if x <= 0:
        return x ** 2 + 1
    elif 0 < x < 1:
        return 1 / x ** 2
    else:
        return x ** 2 - 1