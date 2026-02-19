import itertools

numbers = input("Введите числа через пробел: ").split()
numbers = sorted([int(x) for x in numbers])

numbers_sort = itertools.permutations(numbers)

for n in numbers_sort:
    # Объединяем числа в строку для красивого вывода
    print(" ".join(map(str, n)))
