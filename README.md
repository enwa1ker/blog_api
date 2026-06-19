# blog_api

REST API для простого блога на Django + DRF.

## Стек

- Python 3.11+
- Django 4.2
- Django REST Framework
- JWT аутентификация (SimpleJWT)
- PostgreSQL
- Swagger (drf-spectacular)

## Как запустить

### 1. Клонировать репо и перейти в папку

```bash
git clone <repo-url>
cd blog_api
```

### 2. Создать и активировать виртуальное окружение

```bash
python -m venv venv
source venv/bin/activate  # на Windows: venv\Scripts\activate
```

### 3. Установить зависимости

```bash
pip install -r requirements.txt
```

### 4. Настроить переменные окружения

```bash
cp .env.example .env
```

Открыть `.env` и заполнить своими данными:

```
SECRET_KEY=какой-нибудь-длинный-секретный-ключ
DEBUG=True
DB_NAME=blog_db
DB_USER=postgres
DB_PASSWORD=ваш_пароль
DB_HOST=localhost
DB_PORT=5432
```

### 5. Создать базу данных в PostgreSQL

```sql
CREATE DATABASE blog_db;
```

### 6. Применить миграции

```bash
python manage.py migrate
```

### 7. Создать суперпользователя (опционально)

```bash
python manage.py createsuperuser
```

### 8. Запустить сервер

```bash
python manage.py runserver
```

---

## API документация

После запуска доступна по адресу:

- Swagger UI: http://localhost:8000/api/docs/
- OpenAPI schema: http://localhost:8000/api/schema/

---

## Эндпоинты

### Аутентификация

| Метод | URL | Описание |
|-------|-----|----------|
| POST | `/api/v1/auth/register/` | Регистрация |
| POST | `/api/v1/auth/token/` | Получить JWT токены |
| POST | `/api/v1/auth/token/refresh/` | Обновить access токен |
| GET | `/api/v1/auth/me/` | Инфо о текущем пользователе |

### Посты

| Метод | URL | Описание |
|-------|-----|----------|
| GET | `/api/v1/posts/` | Список постов (с пагинацией) |
| POST | `/api/v1/posts/` | Создать пост |
| GET | `/api/v1/posts/{id}/` | Детали поста |
| PUT/PATCH | `/api/v1/posts/{id}/` | Обновить пост (только автор) |
| DELETE | `/api/v1/posts/{id}/` | Удалить пост (только автор) |

### Комментарии

| Метод | URL | Описание |
|-------|-----|----------|
| GET | `/api/v1/posts/{id}/comments/` | Список комментариев к посту |
| POST | `/api/v1/posts/{id}/comments/` | Добавить комментарий |
| GET | `/api/v1/posts/{id}/comments/{comment_id}/` | Детали комментария |
| PUT/PATCH | `/api/v1/posts/{id}/comments/{comment_id}/` | Обновить комментарий (только автор) |
| DELETE | `/api/v1/posts/{id}/comments/{comment_id}/` | Удалить комментарий (только автор) |

---

## Права доступа

- Гости могут только читать опубликованные посты и их комментарии
- Авторизованный пользователь автоматически становится автором при создании поста/комментария
- Редактировать и удалять пост или комментарий может только их автор
