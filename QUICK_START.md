# Быстрый старт

## Самый простой способ запуска:

### 1. Установить Django
```bash
pip install django
```

### 2. Если проекта нет - создать его
```bash
django-admin startproject mysite .
```

### 3. Создать приложение
```bash
python manage.py startapp main
```

### 4. Скопировать файлы в приложение
- `views.py` → `main/views.py`
- `urls.py` → `main/urls.py`
- `templates/` → оставить в корне проекта

### 5. Настроить `mysite/settings.py`:
```python
INSTALLED_APPS = [
    ...
    'main',  # добавить
]

TEMPLATES = [
    {
        ...
        'DIRS': [BASE_DIR / 'templates'],  # проверить
        ...
    },
]
```

### 6. Настроить `mysite/urls.py`:
```python
urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('main.urls')),  # добавить
]
```

### 7. Запустить сервер:
```bash
python manage.py runserver
```

### 8. Открыть браузер:
http://127.0.0.1:8000/

