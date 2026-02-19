first =  set(input("Введите элементы первого множества "
                   "через пробел: ").split())
second = set(input("Введите элементы второго множества "
                   "через пробел: ").split())
third = input("Введите число: ")
same_numbers = first.intersection(second)

if third in same_numbers:
    print("Число принадлежит пересечению множеств.")
else:
    print("Число не принадлежит пересечению множеств.")
