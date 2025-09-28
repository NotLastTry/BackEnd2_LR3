"Файл с функциями/методами"

def greet_default():
    "Функция без параметров"
    return "Привет!"

def repeat(text, times):
    "Функция с параметрами"
    return text * times

def join_strings(a, b=None, sep=", "):
    "Функция с несколькими параметрами со значениями по умолчанию"
    if b is None:
        b = ""
    return sep.join([a, b])

def add_numbers(a: int, b: int) -> int:
    "Функция с несколькими параметрами, у которых задан тип"
    return a + b

def sum_all(*args):
    "Функция с неопределённым количеством параметров (args)"
    total = 0
    for n in args:
        total += n
    return total

def build_person(**kwargs):
    "Функция с неопределённым количеством параметров (kwargs)"
    return ", ".join(f"{k}={v}" for k, v in kwargs.items())

def apply_twice(func, value):
    "Функция, вызывающая внутри себя другую функцию"
    return func(func(value))

def apply_with_logging(func, x):
    "Функция, принимающая функцию как параметр, прим. 1"
    print(f"Вызов {func.__name__} с {x}")
    return func(x)

def square(n):
    "Квадрат числа"
    return n * n

def increment(n):
    "Инкремент"
    return n + 1

def apply_three_args(func, a, b, c):
    "Функция, принимающая функцию как параметр, прим. 2"
    return func(a, b, c)

def apply_func(func, value):
    "Функция, принимающая функцию как параметр, прим. 3"
    return func(func(value))

def outer_counter(start=0):
    "Функция с объявленной внутри локальной функции, прим. 1"
    def inner():
        nonlocal start
        start += 1
        return start
    return inner

def make_multiplier(factor):
    "Функция с объявленной внутри локальной функции, прим. 2"
    def multiplier(x):
        return x * factor
    return multiplier

no_param_lambda = lambda: "Лямда без параметров" #Лямбда-выражение без параметров.

add_lambda = lambda x, y: x + y #Лямбда-выражение с параметрами.

def invoke_lambda(f, x):
    "Функция, принимающая лямбда-выражение как параметр, и вызывающая лямбда-выражение внутри себя"
    return f(x)
lambda_times_two = lambda z: z * 2 #Пример лямбда-выражения для функции.

def make_power(n):
    "Функция с замыканиями, прим. 1"
    def power(x):
        return x ** n
    return power

def make_adder(n):
    "Функция с замыканиями, прим. 2"
    def add(x):
        return x + n
    return add
def make_limit_checker(limit):
    "Функция с замыканиями, прим. 3"
    def is_within(x):
        return x <= limit
    return is_within
