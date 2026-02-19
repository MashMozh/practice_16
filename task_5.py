number = int(input("Введите натуральное число: "))
primes = set(range(2, number))

variable = 2
while variable * variable < number:
    if variable in primes:
        i = variable * variable
        while i < number:
            primes.discard(i)
            i += variable
    variable += 1

print(sorted(list(primes)))
