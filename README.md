# University API

REST API інформаційної системи університету. Через нього можна працювати зі студентами, викладачами, кафедрами, курсами та записами на курси.

## Стек

- Python
- Django
- Django REST Framework

## Запуск (Windows)

```powershell
py -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
```

У файлі `.env` замість `change-me` постав свій секретний ключ. Згенерувати його можна так:

```powershell
py -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

Далі міграції:

```powershell
py manage.py migrate
```

Якщо треба одразу заповнити базу тестовими даними:

```powershell
Get-Content seed.py -Encoding UTF8 | py manage.py shell
```

Після цього запускаємо сервер:

```powershell
py manage.py runserver
```

API буде доступне за адресою http://127.0.0.1:8000/api/. Адмінка — http://127.0.0.1:8000/admin/, для неї спочатку треба створити суперкористувача:

```powershell
py manage.py createsuperuser
```

## Ендпоінти

Views написані на `APIView`, а всі адреси прописані вручну в `api/urls.py`. Для списку і створення є окремий клас, для одного запису — інший (перегляд, повне оновлення через PUT, часткове через PATCH і видалення).

У браузері на сторінках API є форма. Якщо зручніше працювати з JSON, відкрий вкладку Raw data, встав дані і відправ запит.

Для всіх сутностей є повний CRUD: список, створення, перегляд, оновлення і видалення.

- `/api/students/` — студенти
- `/api/students/{id}/` — один студент
- `/api/students/{id}/courses/` — курси студента і його оцінки
- `/api/teachers/` — викладачі
- `/api/teachers/{id}/` — один викладач
- `/api/teachers/{id}/courses/` — курси викладача
- `/api/departments/` — кафедри
- `/api/departments/{id}/` — одна кафедра
- `/api/departments/{id}/teachers/` — викладачі кафедри
- `/api/courses/` — курси
- `/api/courses/{id}/` — один курс
- `/api/courses/{id}/students/` — студенти курсу
- `/api/enrollments/` — записи на курси
- `/api/enrollments/{id}/` — один запис

Курси можна відфільтрувати за кафедрою і знайти за назвою:

- `/api/courses/?department=1`
- `/api/courses/?search=математика`

Оцінку і статус запису змінюємо через `PATCH /api/enrollments/{id}/`, наприклад:

```json
{"grade": 95, "status": "Completed"}
```

Можливі статуси: `In Progress`, `Completed`, `Failed`. Оцінка має бути від 0 до 100.

Повторно записати того самого студента на той самий курс не вийде. У моделі `Enrollment` стоїть обмеження `UniqueConstraint` на пару студент + курс, і API в такому випадку поверне помилку 400.
