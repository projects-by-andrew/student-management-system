
class Student:
    def __init__(self, name, grade):
        self.name = name
        self.grade = grade

    def is_passed(self):
        return self.grade >= 60

    def show_info(self):
        print("Студент:", self.name)
        print("Оценка:", self.grade)

        if self.is_passed():
            print("Студент проходит!")
        else:
            print("Студент не проходит!")

    def improve_grade(self):
        improvment = int(input("На сколько повысить: "))
        self.grade += improvment
        if self.grade > 100:
            self.grade = 100

    def change_grade(self, new_grade):
        if new_grade <= 100 and new_grade >= 0:
            self.grade = new_grade
        else:
            print("Ошибка: неправильная оценка!")

students = []

while True:
    print("=== МЕНЮ СТУДЕНТА ===")
    print("1. Показать информацию")
    print("2. Добавить студента")
    print("3. Повысить оценку")
    print("4. Изменить оценку")
    print("5. Удалить студента")
    print("6. Выход")
    choice = input("Введите команду: ")

    if choice == "1":
        if not students:
            print("Студентов в списке нет!")
        else:
            for student in students:
                student.show_info()
                print("----------")

    elif choice == "2":
        name = input("Введите имя студента: ")
        grade = int(input("Введите оценку студента: "))
        new_student = Student(name, grade)
        students.append(new_student)
        print("Студент добавлен!")

    elif choice == "3":
        if not students:
            print("Студентов в списке нет!")
            continue
        name_student = input("Введите имя студента: ")
        for student in students:
            if student.name == name_student:
                student.improve_grade()
                break
        else:
            print("Такого студента нет в списке!")

    elif choice == "4":
        if not students:
            print("Студентов в списке нет!")
            continue
        name_student = input("Введите имя студента: ")
        for student in students:
            if student.name == name_student:
                new_grade = int(input("Новая оценка: "))
                if new_grade >= student.grade and new_grade <= 100:
                    student.change_grade(new_grade)
                    print("Оценка изменина!")
                    break
                else:
                    print("Новая оценка ниже или выше прошлой!")
        else:
            print("Такого студента нет в списке!")

    elif choice == "5":
        if not students:
            print("Студентов в списке нет!")
            continue
        name_student = input("Введите имя студента: ")
        for student in students:
            if student.name == name_student:
                students.remove(student)
                print("Студента удаленно из списка!")
            else:
                print("Такого студента нет в списке!")

    elif choice == "6":
        break

    else:
        print("Неизвестная команда!")