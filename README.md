# Books DRF API

REST API персональной библиотеки: каталог книг, личные полки пользователя (статус чтения, оценка, заметки) и цели по чтению на год.

## Стек

Python, Django 5.2, Django REST Framework, drf-yasg (Swagger/ReDoc), SQLite.

## Модели

- **Book**: название, автор, дата публикации, язык, число страниц.
- **UserBook**: книга на полке пользователя: статус (`read`, `reading`, `want_to_read`), оценка, заметки.
- **ReadingGoals**: год, целевое число книг, выполнена ли цель.

## Эндпоинты

Для каждой сущности есть list / detail / create / update / delete под префиксом `/api/`:

| Сущность | Пример |
|---|---|
| Книги | `/api/books-list/`, `/api/books-create/`, `/api/books-update/<id>/` |
| Полка пользователя | `/api/user_books-list/`, `/api/userbooks-delete/<id>/` |
| Цели чтения | `/api/reading-goals-list/`, `/api/reading-goals-create/` |

Документация: `/swagger/` и `/redoc/`.

## Запуск

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r core/req.txt drf-yasg
cd core
python manage.py migrate
python manage.py runserver
```

## Лицензия

[MIT](LICENSE)
