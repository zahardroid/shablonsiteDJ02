# Команды для запуска Django проекта

## Если проект еще не создан:

### 1. Создать виртуальное окружение (рекомендуется)
```bash
python -m venv venv
```

### 2. Активировать виртуальное окружение

**Windows (PowerShell):**
```powershell
.\venv\Scripts\Activate.ps1
```

**Windows (CMD):**
```cmd
venv\Scripts\activate.bat
```

**Linux/Mac:**
```bash
source venv/bin/activate
```

### 3. Установить Django
```bash
pip install django
```

### 4. Создать Django проект (если еще не создан)
```bash
django-admin startproject mysite .
```

### 5. Создать приложение (если еще не создано)
```bash
python manage.py startapp main
```

### 6. Скопировать файлы
- Скопируйте `views.py` и `urls.py` в папку `main/`
- Убедитесь, что папка `templates` находится в корне проекта

### 7. Настроить settings.py
В файле `mysite/settings.py` добавьте:

```python
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'main',  # Добавьте ваше приложение
]

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],  # Убедитесь, что это есть
        'APP_DIRS': True,
        ...
    },
]
```

### 8. Настроить urls.py проекта
В файле `mysite/urls.py`:

```python
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('main.urls')),
]
```

## Запуск проекта:

### 1. Применить миграции (если используете базу данных)
```bash
python manage.py migrate
```

### 2. Создать суперпользователя (опционально, для админки)
```bash
python manage.py createsuperuser
```

### 3. Запустить сервер разработки
```bash
python manage.py runserver
```

### 4. Открыть в браузере
После запуска откройте: http://127.0.0.1:8000/

## Остановка сервера:
Нажмите `Ctrl + C` в терминале

## Запуск на другом порту:
```bash
python manage.py runserver 8080
```

## Запуск для всех сетевых интерфейсов:
```bash
python manage.py runserver 0.0.0.0:8000
```

