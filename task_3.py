person = set(input("Введите предпочтения Сладкоежкина: ").lower().split())

number = int(input("Введите количество друзей: "))
preferences = set()

for i in range(number):
    friend = input(f"Введите предпочтения друга №{i + 1}: ").lower().split()

    preferences.update(friend)

only_sladkoezhkin = person.difference(preferences)

print(len(only_sladkoezhkin))
