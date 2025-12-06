# Northbridge Utility Service

Веб-приложение для управления библиотекой книг с REST API и современным веб-интерфейсом.

## 🚀 Основные возможности

- **REST API** с полным CRUD для тегов, категорий и книг
- **Swagger документация** для API (`/docs/`)
- **Веб-интерфейс** с адаптивным дизайном
- **Soft delete** для всех моделей
- **Токен-аутентификация** для операций записи через API
- **Cursor-based pagination** для эффективной загрузки данных
- **Фильтрация** книг по категориям
- **Административная панель** Django

## 📋 Требования

- Python 3.12.10

## 🛠 Установка

1. **Клонируйте репозиторий** (или используйте существующий проект):

   ```bash
   cd northbridge_utility_service
   ```

2. **Создайте виртуальное окружение**:

   ```bash
   python -m venv venv
   source venv/bin/activate  # Linux/Mac
   # или
   venv\Scripts\activate  # Windows
   ```

3. **Установите зависимости**:

   ```bash
   pip install -r requirements.txt
   ```

4. **Примените миграции**:

   ```bash
   python manage.py migrate
   ```

5. **Создайте суперпользователя** (для доступа к админ-панели):

   ```bash
   python manage.py createsuperuser
   ```

6. **Загрузите тестовые данные** (опционально):

   ```bash
   python manage.py seed_data
   ```

   Это создаст:

   - 10 категорий
   - 100 тегов
   - 2000 книг

7. **Запустите сервер разработки**:

   ```bash
   python manage.py runserver
   ```

8. **Откройте в браузере**:
   - Веб-интерфейс: http://localhost:8000/
   - Админ-панель: http://localhost:8000/admin/
   - API документация: http://localhost:8000/docs/

## 🔧 Настройка

### Основной репозиторий

Основной репозиторий проекта представлен по [данной](https://git.northbridge.local) ссылке. Для внесения изменений необходимо создать отдельный MR/PR с указанием ревьювера в лице руководителя команды.

### Переменные окружения

Создайте файл `.env` или установите переменные окружения:

```bash
export API_TOKEN=your-secret-token-here
```

**Важно:** В production обязательно измените `SECRET_KEY` и `API_TOKEN` на безопасные значения!

## 📁 Структура проекта

```
northbridge_utility_service/
├── books/                    # Приложение для книг
│   ├── management/
│   │   └── commands/
│   │       └── seed_data.py  # Команда для генерации тестовых данных
│   ├── models.py             # Модель Book
│   ├── serializers.py        # DRF сериализаторы
│   ├── views.py              # API ViewSets
│   └── web_views.py          # Views для веб-интерфейса
├── categories/               # Приложение для категорий
│   ├── models.py
│   ├── serializers.py
│   └── views.py
├── tags/                     # Приложение для тегов
│   ├── models.py
│   ├── serializers.py
│   └── views.py
├── northbridge_utility_service/
│   ├── authentication.py     # Кастомная Bearer токен-аутентификация
│   ├── permissions.py        # Кастомные разрешения
│   ├── settings.py           # Настройки Django
│   └── urls.py               # URL конфигурация
├── templates/                # HTML шаблоны
│   ├── base.html
│   └── books/
│       ├── list.html         # Список книг
│       └── detail.html       # Детальная страница книги
├── requirements.txt          # Зависимости Python
└── manage.py
```

## 🔌 API Endpoints

### Базовый URL: `/api/v1/`

#### Теги (Tags)

- `GET /api/v1/tags/` - Список всех тегов (без токена)
- `POST /api/v1/tags/` - Создать тег (требуется токен)
- `GET /api/v1/tags/{id}/` - Детали тега (без токена)
- `PUT /api/v1/tags/{id}/` - Обновить тег (требуется токен)
- `PATCH /api/v1/tags/{id}/` - Частично обновить тег (требуется токен)
- `DELETE /api/v1/tags/{id}/` - Удалить тег (требуется токен, soft delete)

#### Категории (Categories)

- `GET /api/v1/categories/` - Список всех категорий (без токена)
- `POST /api/v1/categories/` - Создать категорию (требуется токен)
- `GET /api/v1/categories/{id}/` - Детали категории (без токена)
- `PUT /api/v1/categories/{id}/` - Обновить категорию (требуется токен)
- `PATCH /api/v1/categories/{id}/` - Частично обновить категорию (требуется токен)
- `DELETE /api/v1/categories/{id}/` - Удалить категорию (требуется токен, soft delete)

#### Книги (Books)

- `GET /api/v1/books/` - Список всех книг (без токена)
- `POST /api/v1/books/` - Создать книгу (требуется токен)
- `GET /api/v1/books/{id}/` - Детали книги (без токена)
- `PUT /api/v1/books/{id}/` - Обновить книгу (требуется токен)
- `PATCH /api/v1/books/{id}/` - Частично обновить книгу (требуется токен)
- `DELETE /api/v1/books/{id}/` - Удалить книгу (требуется токен, soft delete)

### Аутентификация

Для операций создания, обновления и удаления требуется токен в заголовке:

```
Authorization: Bearer <your-token>
```

Токен настраивается через переменную окружения `API_TOKEN`.

## 📝 Примеры использования API

### Получить список книг

```bash
curl http://localhost:8000/api/v1/books/
```

### Создать книгу

```bash
curl -X POST http://localhost:8000/api/v1/books/ \
  -H "Authorization: Bearer your-secret-token-here" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Название книги",
    "description": "Описание книги",
    "category_id": 1,
    "tag_ids": [1, 2, 3]
  }'
```

### Обновить книгу

```bash
curl -X PUT http://localhost:8000/api/v1/books/1/ \
  -H "Authorization: Bearer your-secret-token-here" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Обновленное название",
    "description": "Обновленное описание",
    "category_id": 2,
    "tag_ids": [4, 5]
  }'
```

### Удалить книгу (soft delete)

```bash
curl -X DELETE http://localhost:8000/api/v1/books/1/ \
  -H "Authorization: Bearer your-secret-token-here"
```

## 🌐 Веб-интерфейс

### Главная страница (`/`)

- Отображает список книг, отсортированных по дате создания (свежие в начале)
- 50 книг на странице
- Cursor-based pagination с кнопкой "Показать еще"
- Фильтрация по категориям
- Карточки книг с:
  - Названием
  - Обложкой (серый прямоугольник)
  - Категорией
  - Тегами (первый тег + "+N" для остальных)

### Детальная страница книги (`/books/{id}/`)

- Полная информация о книге:
  - Название и обложка
  - Категория
  - Все теги
  - Описание
  - Дата создания
  - Дата обновления

## 🗄 Модели данных

### Tag (Тег)

- `id` - Идентификатор
- `name` - Название (уникальное)
- `created_at` - Дата создания
- `updated_at` - Дата обновления
- `deleted_at` - Дата удаления (soft delete)

### Category (Категория)

- `id` - Идентификатор
- `name` - Название (уникальное)
- `created_at` - Дата создания
- `updated_at` - Дата обновления
- `deleted_at` - Дата удаления (soft delete)

### Book (Книга)

- `id` - Идентификатор
- `name` - Название
- `description` - Описание
- `category` - Связь с категорией (ForeignKey, одна категория)
- `tags` - Связь с тегами (ManyToMany, много тегов)
- `created_at` - Дата создания
- `updated_at` - Дата обновления
- `deleted_at` - Дата удаления (soft delete)

## 🔐 Безопасность

- **Soft delete**: Все удаления являются "мягкими" - записи помечаются как удаленные, но остаются в базе
- **Токен-аутентификация**: Операции записи требуют Bearer токен
- **GET запросы**: Доступны без аутентификации
- **POST/PUT/DELETE**: Требуют токен в заголовке Authorization

## 🧪 Генерация тестовых данных

Команда для создания тестовых данных:

```bash
python manage.py seed_data
```

Опции:

- `--clear` - Очистить существующие данные перед созданием новых

Пример:

```bash
python manage.py seed_data --clear
```

Это создаст:

- 10 категорий
- 100 тегов
- 2000 книг с случайными данными

## 📚 Документация API

Swagger документация доступна по адресу:

- **Swagger UI**: http://localhost:8000/docs/
- **ReDoc**: http://localhost:8000/docs/redoc/
- **JSON Schema**: http://localhost:8000/api/schema/

В Swagger UI можно:

- Просматривать все доступные endpoints
- Тестировать API прямо из браузера
- Видеть требования к аутентификации (замочки на методах)
- Вводить токен через кнопку "Authorize"

## 🎨 Технологии

- **API**: Django REST Framework 3.14.0
- **Документация**: drf-spectacular 0.27.0
- **Frontend**: Tailwind CSS (CDN)
- **База данных**: SQLite3
- **Стилизация**: shadcn/ui компоненты

## 🚀 Развертывание

Для production развертывания:

1. Установите `SECRET_KEY` и `API_TOKEN` через переменные окружения
2. Установите `DEBUG = False` в `settings.py`
3. Настройте `ALLOWED_HOSTS`
4. Используйте production-ready веб-сервер (например, Gunicorn + Nginx)
5. Настройте статические файлы
6. Используйте production базу данных (PostgreSQL, MySQL)

## 📝 Лицензия

Этот проект создан для внутреннего использования.

## 👥 Автор

Northbridge Utility Service

---

**Примечание**: Этот проект использует SQLite3 для простоты разработки. Для production рекомендуется использовать PostgreSQL или MySQL.
