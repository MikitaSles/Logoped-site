Запуск локально (macOS / PyCharm)

1) Создай виртуальное окружение: Python Interpreter → Add → Virtualenv (.venv)
2) Установи зависимости: `pip install -r requirements.txt`
3) Миграции: `python manage.py migrate`
4) Админ: `python manage.py createsuperuser`
5) Запуск: `python manage.py runserver` и открой http://127.0.0.1:8000

Функционал
- Главная с формой записи
- Список услуг и карточка услуги
- Карточка специалиста
- Отзывы
- Заявка на запись сохраняется в админке
