from django.core.management.base import BaseCommand
from pages.models import SiteAppearance, SiteSettings, HomePageSettings

class Command(BaseCommand):
    help = 'Инициализация начальных настроек сайта'
    
    def handle(self, *args, **options):
        # Создаем настройки внешнего вида
        appearance, created = SiteAppearance.objects.get_or_create(pk=1)
        if created:
            self.stdout.write(self.style.SUCCESS('Настройки внешнего вида созданы'))
        else:
            self.stdout.write('Настройки внешнего вида уже существуют')
        
        # Создаем основные настройки сайта
        settings, created = SiteSettings.objects.get_or_create(pk=1)
        if created:
            self.stdout.write(self.style.SUCCESS('Основные настройки сайта созданы'))
        else:
            self.stdout.write('Основные настройки сайта уже существуют')
        
        # Создаем настройки главной страницы
        home_settings, created = HomePageSettings.objects.get_or_create(pk=1)
        if created:
            self.stdout.write(self.style.SUCCESS('Настройки главной страницы созданы'))
        else:
            self.stdout.write('Настройки главной страницы уже существуют')
        
        self.stdout.write(self.style.SUCCESS('Все настройки успешно инициализированы'))