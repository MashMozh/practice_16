import itertools

numbers = input("Введите множество натуральных чисел N через пробел: ").split()
K = int(input("Введите число K<=длины N: "))

def get_all_number(numbers):
    s_list = list(numbers)
    number = []
    for i in range(len(s_list) + 1):
        for n in itertools.combinations(s_list, i):
            number.append(set(n))
    return number

result = get_all_number(numbers)
finish = []

for j in result:
    if len(j) == K:
        finish.append(j)

print(finish)
