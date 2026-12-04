from api.models import Department, Teacher, Student, Course, Enrollment

deps = {}
for name, desc, building in [
    ('КНІТ', 'Кафедра комп\'ютерних наук та інформаційних технологій', '5'),
    ('ПЗ', 'Кафедра програмного забезпечення', '5'),
    ('ОТ', 'Кафедра обчислювальної техніки', '4'),
    ('ЗІ', 'Кафедра захисту інформації', '4'),
    ('ВМ', 'Кафедра вищої математики', '1'),
]:
    deps[name], _ = Department.objects.get_or_create(
        name=name, defaults={'description': desc, 'building': building})

teachers = {}
for first, last, email, spec, exp, dep in [
    ('Олег', 'Коваленко', 'kovalenko@vntu.edu.ua', 'Програмування', 12, 'КНІТ'),
    ('Ірина', 'Мельник', 'melnyk@vntu.edu.ua', 'Вища математика', 20, 'ВМ'),
    ('Андрій', 'Бондар', 'bondar@vntu.edu.ua', 'Комп\'ютерні мережі', 8, 'ОТ'),
    ('Наталія', 'Ткачук', 'tkachuk@vntu.edu.ua', 'Веб-технології', 6, 'ПЗ'),
    ('Віктор', 'Шевчук', 'shevchuk@vntu.edu.ua', 'Кібербезпека', 15, 'ЗІ'),
]:
    teachers[last], _ = Teacher.objects.get_or_create(
        email=email, defaults={'first_name': first, 'last_name': last,
        'specialization': spec, 'experience': exp, 'department': deps[dep]})

courses = []
for name, desc, credits, teacher, dep in [
    ('Основи програмування', 'Python, алгоритми, базові структури даних', 6, 'Коваленко', 'КНІТ'),
    ('Алгоритми та структури даних', 'Сортування, дерева, графи', 5, 'Коваленко', 'КНІТ'),
    ('Вища математика', 'Лінійна алгебра і матаналіз', 7, 'Мельник', 'ВМ'),
    ('Дискретна математика', 'Множини, логіка, графи', 5, 'Мельник', 'ВМ'),
    ('Комп\'ютерні мережі та хмарні технології', 'Cisco Packet Tracer, OSPF, хмари', 5, 'Бондар', 'ОТ'),
    ('Веб-технології', 'HTML, CSS, PHP, AJAX, JSON', 4, 'Ткачук', 'ПЗ'),
    ('Бази даних', 'SQL, проєктування БД', 5, 'Ткачук', 'ПЗ'),
    ('Основи кібербезпеки', 'Криптографія і захист інформації', 4, 'Шевчук', 'ЗІ'),
]:
    c, _ = Course.objects.get_or_create(
        name=name, defaults={'description': desc, 'credits': credits,
        'teacher': teachers[teacher], 'department': deps[dep]})
    courses.append(c)

students = []
for first, last, email, dob in [
    ('Максим', 'Кравчук', 'kravchuk@student.vntu.edu.ua', '2008-03-14'),
    ('Дмитро', 'Савчук', 'savchuk@student.vntu.edu.ua', '2008-07-22'),
    ('Анна', 'Поліщук', 'polishchuk@student.vntu.edu.ua', '2008-11-02'),
    ('Владислав', 'Мороз', 'moroz@student.vntu.edu.ua', '2007-12-30'),
    ('Юлія', 'Лисенко', 'lysenko@student.vntu.edu.ua', '2008-05-18'),
]:
    s, _ = Student.objects.get_or_create(
        email=email, defaults={'first_name': first, 'last_name': last,
        'date_of_birth': dob, 'enrollment_date': '2026-09-01'})
    students.append(s)

import random
statuses = ['In Progress', 'Completed', 'Failed']
for s in students:
    for c in random.sample(courses, 4):
        status = random.choice(statuses)
        grade = None if status == 'In Progress' else (random.randint(30, 59) if status == 'Failed' else random.randint(60, 100))
        Enrollment.objects.get_or_create(student=s, course=c, defaults={'status': status, 'grade': grade})

print('Готово!')
