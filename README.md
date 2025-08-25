## Logopoint (Django) — документация проекта

Небольшой сайт логопедического центра на Django: главная страница с записью, каталог услуг, карточки специалистов, отзывы, форма обратной связи и простая панель администрирования.

### Архитектура (схема)

```mermaid
flowchart TD
  A[Пользователь] -->|HTTP GET| B[urls.py]
  B -->|/| C[index]
  B -->|/services/| D[services]
  B -->|/services/<id>/| E[service_detail]
  B -->|/specialist/<id>/| F[specialist_detail]
  B -->|/booking/| G[booking]
  B -->|/contacts/| H[contacts]
  B -->|/thanks/| I[thanks]

  C --> J[(Service, Testimonial, Specialist)]
  D --> J
  E --> J
  F --> J
  G --> K[BookingForm → BookingRequest]
  H --> L[ContactForm → ContactMessage]

  C --> M[index.html]
  D --> N[services.html]
  E --> O[service_detail.html]
  F --> P[specialist_detail.html]
  G --> Q[booking.html]
  H --> R[contacts.html]
  I --> S[thanks.html]

  subgraph Media/Static
    T[MEDIA_ROOT: media/] 
    U[STATICFILES_DIRS: static/]
  end

  J --> T
  M --> U
  N --> U
  O --> U
  P --> U
  Q --> U
  R --> U
```

### Технологический стек
- **Backend**: Django 4.x (SQLite локально)
- **Шаблоны**: Django Templates (`templates/`)
- **Статика**: `static/` (иконки, изображения), сборка без пайплайна
- **Медиа**: `media/` (загружаемые изображения услуг и специалистов)


## Установка и запуск (macOS / PyCharm / CLI)

1) Создай виртуальное окружение (в PyCharm: Python Interpreter → Add → Virtualenv `.venv` или в терминале):
```bash
python3 -m venv .venv
source .venv/bin/activate
```
2) Установи зависимости:
```bash
pip install -r requirements.txt
```
3) Миграции:
```bash
python manage.py migrate
```
4) Создай администратора:
```bash
python manage.py createsuperuser
```
5) Запуск дев-сервера и открытие сайта:
```bash
python manage.py runserver
# Открой http://127.0.0.1:8000
```

### Переменные окружения (опционально)
В `logoped/settings.py` предусмотрены переменные окружения (с дефолтами для локалки):
- `DJANGO_SECRET_KEY` — секретный ключ (по умолчанию dev-secret-key)
- `DJANGO_DEBUG` — `1`/`0` (по умолчанию `1`)
- `DJANGO_ALLOWED_HOSTS` — список хостов через запятую (по умолчанию `localhost,127.0.0.1`)

Пример запуска с переменными:
```bash
DJANGO_DEBUG=1 DJANGO_ALLOWED_HOSTS="localhost,127.0.0.1" python manage.py runserver
```


## Основные компоненты

### Модели (`clinic/models.py`)
- **Service**: `title`, `slug`, `description`, `price`, `duration_minutes`, `is_active`, `image`
- **Specialist**: `name`, `role`, `bio`, `photo`, `experience_years`
- **Testimonial**: `author`, `text`, `rating`, `created_at`, `is_public`
- **BookingRequest**: `name`, `phone`, `email`, `service`(FK), `preferred_datetime`, `message`, `created_at`, `processed`
- **ContactMessage**: `name`, `phone`, `message`, `created_at`

Медиафайлы сохраняются в `media/services/` и `media/specialists/` согласно настройкам полей `ImageField`.

### Формы (`clinic/forms.py`)
- **BookingForm (ModelForm)**: сохраняет запись в `BookingRequest` (используется на главной и на `/booking/`).
- **ContactForm (Form)**: принимает имя/телефон/сообщение и сохраняет запись в `ContactMessage` во вьюхе `contacts`.

### Вьюхи (`clinic/views.py`)
- `index(request)`: главная; показывает услуги, отзывы, специалистов, обрабатывает `BookingForm` (POST → redirect на `thanks`).
- `services(request)`: список активных услуг.
- `service_detail(request, pk)`: карточка услуги.
- `specialist_detail(request, pk)`: карточка специалиста.
- `booking(request)`: отдельная страница записи (поддерживает предзаполнение через `?service=<id>`).
- `thanks(request)`: простая страница благодарности.
- `contacts(request)`: обработка формы связи; создание `ContactMessage` и флеш-сообщение об успехе.

### URLы (`logoped/urls.py`)
- `/` → `index`
- `/services/` → `services`
- `/services/<int:pk>/` → `service_detail`
- `/specialist/<int:pk>/` → `specialist_detail`
- `/booking/` → `booking`
- `/thanks/` → `thanks`
- `/contacts/` → `contacts`
- `/admin/` → админка Django

В режиме `DEBUG` медиа отдаются через `django.conf.urls.static.static`.

### Шаблоны (`templates/`)
- `base.html` — базовый шаблон
- `index.html` — главная с карточками услуг/специалистов, формой записи и FAQ
- `services.html` — список услуг
- `service_detail.html` — карточка услуги
- `specialist_detail.html` — карточка специалиста
- `booking.html` — отдельная форма записи
- `contacts.html` — форма обратной связи
- `thanks.html` — страница благодарности

### Статика и медиа
- `STATIC_URL = 'static/'`, каталоги из `STATICFILES_DIRS = [BASE_DIR / 'static']`
- Папка `static/` содержит изображения и иконки (SVG/PNG)
- `MEDIA_URL = '/media/'`, файлы попадают в `media/`

### Админка
После `createsuperuser` доступна на `/admin/`. Записи из `BookingRequest` и сообщения из `ContactMessage` можно просматривать/помечать как обработанные (при необходимости добавьте регистрацию моделей в `clinic/admin.py`).

### Миграции
Создание/применение миграций:
```bash
python manage.py makemigrations
python manage.py migrate
```



## Рабочие сценарии

- **Быстрая запись с главной**: на главной отправляем `BookingForm` → создаётся `BookingRequest` → редирект на `/thanks/`.
- **Запись с выбором услуги**: переходим на `/booking/?service=<id>` → форма предзаполняется выбранной услугой.
- **Обратная связь**: `/contacts/` → сохраняется `ContactMessage`, показывается уведомление об успехе.


## Развёртывание (в общих чертах)

1) Настроить переменные окружения (`SECRET_KEY`, `DEBUG=0`, `ALLOWED_HOSTS`).
2) Настроить постоянное хранилище для `MEDIA_ROOT`, собрать статику при необходимости:
```bash
python manage.py collectstatic --noinput
```
3) Настроить WSGI/ASGI (gunicorn/uvicorn) и обратный прокси (Nginx) для раздачи `static/` и `media/`.


## Траблшутинг / FAQ

- «Картинки не отображаются» — проверь `MEDIA_URL`/`MEDIA_ROOT` и `urlpatterns` в режиме `DEBUG`, убедись, что у объектов есть загруженные изображения.
- «Форма не отправляется» — проверь CSRF-токен в шаблоне и в логах ошибки в консоли сервера; убедись, что валидируются обязательные поля (`name`, `phone`).
- «Страница 404 на деталке услуги/специалиста» — проверь, существует ли объект с указанным `pk` и не отключён ли флаг `is_active` для услуг.
- «Админка недоступна» — убедись, что создан суперпользователь и что сервер запущен без ошибок.


## Планы развития
- Регистрация моделей в админке с фильтрами и поиском
- Пагинация списков услуг и специалистов
- Импорт/экспорт заявок из админки
- Подтверждение записи через email/SMS


© Logopoint — учебный/демо-проект на Django.

