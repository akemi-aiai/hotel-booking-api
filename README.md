# Hotel Booking API

![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-Backend%20Framework-092E20?logo=django&logoColor=white)
![DRF](https://img.shields.io/badge/Django%20REST%20Framework-REST%20API-A30000)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-Database-4169E1?logo=postgresql&logoColor=white)
![Auth](https://img.shields.io/badge/Auth-User%20%7C%20Admin%20Access-orange)
![Filtering](https://img.shields.io/badge/Filtering-django--filter-7C5CFF)
![Bookings](https://img.shields.io/badge/Logic-Availability%20%26%20Overlap%20Checks-green)
![Status](https://img.shields.io/badge/Status-Portfolio%20Project-lightgrey)

**Hotel Booking API** is a Django REST Framework backend for browsing hotel rooms and managing room bookings.

The API allows users to view rooms, filter and sort them by price and number of beds, check availability within a selected date range, and create bookings without overlapping reservations.

## Features

- Browse hotel rooms
- View room details: name/number, price per night, and number of beds
- Filter rooms by price and number of beds
- Sort rooms by price and number of beds
- Search for available rooms within a selected date interval
- Create hotel room bookings
- Prevent overlapping bookings
- Allow users to see only their own bookings
- Allow administrators to see all bookings
- Manage data through Django Admin

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
