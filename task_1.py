numbers = input("Введите последовательность натуральных "
                 "чисел через пробел: ")
number = input("Введите одно натуральное число: ")
numbers = set(numbers)
if number in numbers:
    print("Число принадлежит множеству.")
else:
    print("Число не принадлежит множеству.")
  
