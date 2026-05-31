class Student:
    def __init__(self, name, second_name, gender):
        self.name = name
        self.second_name = second_name
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}

    def add_courses(self, course_name):
        self.finished_courses.append(course_name)

    def rate_lecture(self, lecturer, course, grade):
        if isinstance(lecturer, Lecturer) and course in lecturer.courses_attached:
            if course in lecturer.grades:
                lecturer.grades[course] += [grade]
            else:
                lecturer.grades[course] = [grade]
        else:
            return "Error"

    def get_average_grade(self):
        all_grades = []
        for course_grades in self.grades.values():
            all_grades.extend(course_grades)
        return sum(all_grades) / len(all_grades) if all_grades else 0

    def __lt__(self, other):
        if isinstance(other, Student):
            return self.get_average_grade() < other.get_average_grade()
        return NotImplemented

    def __le__(self, other):
        if isinstance(other, Student):
            return self.get_average_grade() <= other.get_average_grade()
        return NotImplemented

    def __gt__(self, other):
        if isinstance(other, Student):
            return self.get_average_grade() > other.get_average_grade()
        return NotImplemented

    def __ge__(self, other):
        if isinstance(other, Student):
            return self.get_average_grade() >= other.get_average_grade()
        return NotImplemented

    def __eq__(self, other):
        if isinstance(other, Student):
            return self.get_average_grade() == other.get_average_grade()
        return NotImplemented

    def __ne__(self, other):
        if isinstance(other, Student):
            return self.get_average_grade() != other.get_average_grade()
        return NotImplemented

    def __str__(self):
            return f'''Имя: {self.name} 
Фамилия: {self.second_name}
Средняя оценка за домашнее задание: {self.get_average_grade()} 
Курсы в процессе изучения: {self.courses_in_progress}
Завершенные курсы: {self.finished_courses}'''



class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []

    def __str__(self):
        return f'''Имя: {self.name} 
Фамилия: {self.surname}'''


class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}

    def get_average_grade(self):
        all_grades = []
        for course_grades in self.grades.values():
            all_grades.extend(course_grades)
        return sum(all_grades) / len(all_grades) if all_grades else 0

    def __lt__(self, other):
        if isinstance(other, Lecturer):
            return self.get_average_grade() < other.get_average_grade()
        return NotImplemented

    def __le__(self, other):
        if isinstance(other, Lecturer):
            return self.get_average_grade() <= other.get_average_grade()
        return NotImplemented

    def __gt__(self, other):
        if isinstance(other, Lecturer):
            return self.get_average_grade() > other.get_average_grade()
        return NotImplemented

    def __ge__(self, other):
        if isinstance(other, Lecturer):
            return self.get_average_grade() >= other.get_average_grade()
        return NotImplemented

    def __eq__(self, other):
        if isinstance(other, Lecturer):
            return self.get_average_grade() == other.get_average_grade()
        return NotImplemented

    def __ne__(self, other):
        if isinstance(other, Lecturer):
            return self.get_average_grade() != other.get_average_grade()
        return NotImplemented

    def __str__(self):
        return f'''Имя: {self.name} 
Фамилия: {self.surname}
Средняя оценка за лекции: {self.get_average_grade()}'''


class Reviewer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)

    def rate_hw(self, student, course, grade):
        if isinstance(student, Student) and course in self.courses_attached and course in student.courses_in_progress:
            if course in student.grades:
                student.grades[course] += [grade]
            else:
                student.grades[course] = [grade]
        else:
            return "Error"


def get_average_grade_for_course_students(students_list, course_name):
    all_grades = []

    for student in students_list:
        if isinstance(student, Student):
            if course_name in student.grades:
                all_grades.extend(student.grades[course_name])
    if all_grades:
        return sum(all_grades) / len(all_grades)
    else:
        return 0

def get_average_grade_for_course_lectors(lectors_list, course_name):
    all_grades = []

    for lecturer in lectors_list:
        if isinstance(lecturer, Lecturer):
            if course_name in lecturer.grades:
                all_grades.extend(lecturer.grades[course_name])
    if all_grades:
        return sum(all_grades) / len(all_grades)
    else:
        return 0

lecturer = Lecturer('Эрон', 'Егерь')
lecturer2 = Lecturer('Леви', 'Аккерман')
reviewer = Reviewer('Ягами', 'Лайт')
reviewer2 = Reviewer('Ичиго', 'Курасаки')
student = Student('Наруто', 'Узумаки', 'М')
student2 = Student('Луффи', 'Мугивара', 'М')

student.courses_in_progress += ['Python', 'Git']
student2.courses_in_progress += ['Python', 'Git']
student.finished_courses += ['Введение в программирование']
student2.finished_courses += ['Введение в программирование']
lecturer.courses_attached += ['Python', 'C++']
lecturer2.courses_attached += ['Python', 'C++']
reviewer.courses_attached += ['Python', 'C++']

students = [student, student2]
lectors = [lecturer, lecturer2]

print(student.rate_lecture(lecturer, 'Python', 10))
print(student.rate_lecture(lecturer2, 'Python', 9))
print(student.rate_lecture(lecturer, 'Python', 10))
print(student.rate_lecture(lecturer, 'Java', 8))
print(student.rate_lecture(lecturer, 'C++', 8))
print(student.rate_lecture(reviewer, 'Python', 8))
print(reviewer.rate_hw(student, "Python", 9))
print(reviewer.rate_hw(student2, "Python", 7))

print(lecturer.grades)
print(reviewer)
print(lecturer)
print(lecturer2)
print(student)
print(student2)
print(get_average_grade_for_course_students(students, 'Python'))
print(get_average_grade_for_course_lectors(lectors, 'Python'))
print(student.get_average_grade())
print(student2.get_average_grade())
print(lecturer > lecturer2)
print(student > student2)