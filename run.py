"Вызов функций"
import functions

def main():
    """Вызов процедуры.""" 
    print(functions.greet_default())

    print(functions.repeat("ab", 3))

    print(functions.join_strings("Hello", "World"))

    print(functions.add_numbers(5, 7))

    print(functions.sum_all(1, 2, 3, 4, 5))

    print(functions.build_person(name="Артём", age=30, city="Красногорск"))

    print(functions.apply_twice(lambda x: x * 3, 2))

    print(functions.square(4))

    print(functions.increment(10))

    print(functions.apply_with_logging(functions.square, 5))  #Пример с логом.

    c = functions.outer_counter()
    print(c())  # 1
    print(c())  # 2

    multiplier = functions.make_multiplier(3)
    print(multiplier(6))  # 18

    no_param = functions.no_param_lambda()
    add_l = functions.add_lambda(2, 3)
    print(no_param)
    print(add_l)

    f = functions.lambda_times_two
    print(functions.invoke_lambda(f, 7))

    pw = functions.make_power(2)
    print(pw(5))  # 25

    adder5 = functions.make_adder(5)
    print(adder5(10))  # 15

    limit_checker = functions.make_limit_checker(10)
    print(limit_checker(9), limit_checker(11))

if __name__ == "__main__":
    main()
