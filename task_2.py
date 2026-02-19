number_student = int(input("Введите количество студентов: "))
courses = set()

for i in range(number_student):
    course = input("Введите выбранные курсы через пробел: ")
    course = course.lower()
    courses.add(course)
print(len(courses))
