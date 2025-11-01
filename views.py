from django.views.generic import TemplateView
from django.shortcuts import render


class IndexView(TemplateView):
    """Главная страница"""
    template_name = 'index.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['features'] = [
            {
                'icon': 'bi-speedometer2',
                'color': 'primary',
                'title': 'Быстро',
                'text': 'Молниеносная скорость работы и отклика на все ваши запросы.'
            },
            {
                'icon': 'bi-shield-check',
                'color': 'success',
                'title': 'Надежно',
                'text': 'Гарантия качества и безопасности во всех наших решениях.'
            },
            {
                'icon': 'bi-people',
                'color': 'info',
                'title': 'Профессионально',
                'text': 'Команда экспертов с многолетним опытом работы.'
            }
        ]
        return context


class AboutView(TemplateView):
    """Страница о нас"""
    template_name = 'about.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['sections'] = [
            {
                'title': 'Наша история',
                'text': 'Мы начали свою деятельность в 2020 году с целью предоставления качественных услуг и инновационных решений для наших клиентов. За годы работы мы выросли в команду профессионалов, которая гордится своей работой и результатами.',
                'lead': True
            },
            {
                'title': 'Наша миссия',
                'text': 'Мы стремимся предоставлять нашим клиентам лучшие решения, которые помогут им достичь своих целей и развивать свой бизнес. Каждый проект для нас важен, и мы прилагаем все усилия для достижения отличных результатов.'
            },
            {
                'title': 'Наши ценности',
                'items': [
                    'Качество превыше всего',
                    'Честность и прозрачность',
                    'Инновации и творчество',
                    'Ориентация на клиента',
                    'Работа в команде'
                ]
            }
        ]
        return context


class ServicesView(TemplateView):
    """Страница услуг"""
    template_name = 'services.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['services'] = [
            {
                'icon': 'bi-code-slash',
                'color': 'primary',
                'title': 'Веб-разработка',
                'text': 'Создание современных веб-сайтов и веб-приложений с использованием актуальных технологий и лучших практик разработки.',
                'items': ['Frontend разработка', 'Backend разработка', 'Мобильная адаптация']
            },
            {
                'icon': 'bi-palette',
                'color': 'danger',
                'title': 'Дизайн',
                'text': 'Профессиональный дизайн интерфейсов, брендинг и создание визуальной идентичности для вашего бизнеса.',
                'items': ['UI/UX дизайн', 'Графический дизайн', 'Брендинг']
            },
            {
                'icon': 'bi-cloud',
                'color': 'info',
                'title': 'Облачные решения',
                'text': 'Развертывание и настройка облачной инфраструктуры для повышения эффективности и масштабируемости вашего бизнеса.',
                'items': ['Миграция в облако', 'Настройка серверов', 'Мониторинг и поддержка']
            },
            {
                'icon': 'bi-shield-lock',
                'color': 'warning',
                'title': 'Безопасность',
                'text': 'Комплексная защита ваших данных и систем от киберугроз с использованием современных методов безопасности.',
                'items': ['Аудит безопасности', 'Защита данных', 'Мониторинг угроз']
            },
            {
                'icon': 'bi-graph-up',
                'color': 'success',
                'title': 'Консалтинг',
                'text': 'Экспертные консультации по вопросам технологий, стратегии развития и оптимизации бизнес-процессов.',
                'items': ['Технический консалтинг', 'Стратегическое планирование', 'Оптимизация процессов']
            },
            {
                'icon': 'bi-headset',
                'color': 'secondary',
                'title': 'Поддержка',
                'text': 'Круглосуточная техническая поддержка и обслуживание ваших систем и приложений.',
                'items': ['24/7 поддержка', 'Техническое обслуживание', 'Обновления и патчи']
            }
        ]
        return context


class ContactView(TemplateView):
    """Страница контактов"""
    template_name = 'contact.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['contacts'] = [
            {
                'icon': 'bi-geo-alt-fill',
                'color': 'primary',
                'title': 'Адрес',
                'info': 'г. Москва\nул. Примерная, д. 1\nофис 101'
            },
            {
                'icon': 'bi-telephone-fill',
                'color': 'success',
                'title': 'Телефон',
                'info': '+7 (999) 123-45-67\nПн-Пт: 9:00 - 18:00'
            },
            {
                'icon': 'bi-envelope-fill',
                'color': 'info',
                'title': 'Email',
                'info': 'info@example.com\nsupport@example.com'
            }
        ]
        return context
