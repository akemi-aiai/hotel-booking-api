# Hotel Booking API

REST API для системы бронирования отеля, реализованная на Django и Django REST Framework.

---

- Python 3.11+
- Django
- Django REST Framework
- PostgreSQL
- django-filter

---

## Установка и запуск

### Клонировать репозиторий

```bash
git clone https://github.com/akemi-aiai/hotel-booking.git
cd hotel-booking

## Создать виртуальное окружение
python -m venv venv
source venv/bin/activate  # Mac/Linux
# venv\Scripts\activate   # Windows
pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver


Проект будет доступен по адресу:
http://127.0.0.1:8000/


Админ-панель:
http://127.0.0.1:8000/admin/

# Особенности

- Проверка пересечения бронирований
- Пользователь видит только свои брони
- Администратор видит все брони
- Фильтрация комнат через django-filter