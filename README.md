# Django Сайт с Bootstrap

Проект Django с отдельными файлами для меню и подвала, подключенными через include. Код оптимизирован по принципам DRY и best practices.

## Структура проекта

```
templates/
├── base.html              # Базовый шаблон
├── includes/
│   ├── header.html       # Меню навигации
│   ├── footer.html       # Подвал сайта
│   └── card.html         # Переиспользуемый компонент карточки
├── index.html            # Главная страница
├── about.html            # Страница "О нас"
├── services.html         # Страница "Услуги"
└── contact.html          # Страница "Контакты"
```

## Особенности архитектуры

### ✅ Принципы DRY (Don't Repeat Yourself)
- Повторяющиеся компоненты вынесены в отдельные includes
- Использование циклов в шаблонах вместо дублирования кода
- Единый компонент `card.html` для всех карточек

### ✅ Class-Based Views (CBV)
- Все представления используют CBV для лучшей структуры
- Контекстные данные передаются через `get_context_data()`
- Легко расширять и поддерживать

### ✅ Оптимизированные шаблоны
- Минимум повторяющегося кода
- Переиспользуемые компоненты
- Чистая структура HTML

## Как использовать

### 1. Подключение в основном urls.py проекта

В файле `your_project/urls.py` добавьте:

```python
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('your_app.urls')),
]
```

### 2. Настройка settings.py

Убедитесь, что в `settings.py` указан путь к шаблонам:

```python
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],
        'APP_DIRS': True,
        ...
    },
]
```

### 3. Установка файлов

- Скопируйте файлы `views.py` и `urls.py` в ваше Django приложение
- Поместите папку `templates` в корень проекта или в папку приложения

## Оптимизации

### Компонент карточки (`includes/card.html`)
Переиспользуемый компонент для создания карточек с единообразным дизайном:
```django
{% include 'includes/card.html' with icon='bi-code-slash' icon_color='primary' title='Заголовок' text='Текст' items=items_list %}
```

### Структура данных в views
Все данные структурированы в виде словарей/списков, что упрощает:
- Добавление новых элементов
- Изменение контента
- Поддержку кода

### Улучшенная навигация
Активная страница определяется через сравнение `request.path`, что более надежно чем через `resolver_match`.

## Страницы сайта

1. **Главная** (`/`) - приветственная страница с основными преимуществами
2. **О нас** (`/about/`) - информация о компании
3. **Услуги** (`/services/`) - список предоставляемых услуг
4. **Контакты** (`/contact/`) - контактная информация и форма обратной связи

## Расширение функциональности

### Добавление новой страницы

1. Создайте класс View в `views.py`:
```python
class NewPageView(TemplateView):
    template_name = 'new_page.html'
```

2. Добавьте маршрут в `urls.py`:
```python
path('new-page/', NewPageView.as_view(), name='new_page'),
```

3. Создайте шаблон `templates/new_page.html`:
```django
{% extends 'base.html' %}
{% block title %}Новая страница{% endblock %}
{% block content %}
<!-- Ваш контент -->
{% endblock %}
```

### Добавление нового пункта меню

Добавьте ссылку в `templates/includes/header.html`:
```django
<li class="nav-item">
    <a class="nav-link {% if request.path == new_page_url %}active{% endif %}" href="{% url 'main:new_page' %}">Новая страница</a>
</li>
```

## Технологии

- Django 3.2+
- Bootstrap 5.3
- Bootstrap Icons 1.10
