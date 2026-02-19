import itertools

numbers = input("Введите натуральные числа через пробел: ").split()

def get_all_number(numbers):
    s_list = list(numbers)
    number = []
    for i in range(len(s_list) + 1):
        for n in itertools.combinations(s_list, i):
            number.append(set(n))
    return number

result = get_all_number(numbers)
print(result)
