import os
from django.core.management.base import BaseCommand
from pages.models import Page

class Command(BaseCommand):
    help = 'Создает стандартные страницы сайта'
    
    def handle(self, *args, **options):
        pages_data = [
            {
                'page_type': 'about',
                'title': 'О компании',
                'content': 'Информация о нашей компании...'
            },
            {
                'page_type': 'transfers',
                'title': 'Трансферы',
                'content': 'Услуги трансфера...'
            },
            {
                'page_type': 'excursions',
                'title': 'Экскурсии',
                'content': 'Наши экскурсии...'
            },
            {
                'page_type': 'tours',
                'title': 'Туры',
                'content': 'Наши туры...'
            },
            {
                'page_type': 'mice',
                'title': 'MICE',
                'content': 'MICE услуги...'
            },
            {
                'page_type': 'contacts',
                'title': 'Контакты',
                'content': 'Наши контакты...'
            },
        ]
        
        for page_data in pages_data:
            Page.objects.get_or_create(
                page_type=page_data['page_type'],
                defaults=page_data
            )
        
        self.stdout.write(
            self.style.SUCCESS('Стандартные страницы успешно созданы!')
        )