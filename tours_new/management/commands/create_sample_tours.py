from django.core.management.base import BaseCommand
from tours_new.models import Tour, TourCategory, Country

class Command(BaseCommand):
    help = 'Создает тестовые туры для проверки работы сайта'
    
    def handle(self, *args, **options):
        # Создаем тестовую страну
        country, created = Country.objects.get_or_create(
            name="Азербайджан",
            defaults={
                'description': "Красивая страна с богатой культурой и историей",
            }
        )
        
        # Создаем тестовую категорию
        category, created = TourCategory.objects.get_or_create(
            name="Экскурсии",
            defaults={
                'description': "Увлекательные экскурсии по достопримечательностям",
            }
        )
        
        # Создаем тестовые туры
        tours_data = [
            {
                'title': 'Экскурсия по Баку',
                'country': country,
                'category': category,
                'short_description': 'Знакомство со столицей Азербайджана',
                'full_description': '<p>Подробная экскурсия по историческим местам Баку</p>',
                'price': 50,
                'duration_days': 1,
                'is_active': True
            },
            {
                'title': 'Тур по Гобустанскому заповеднику',
                'country': country,
                'category': category,
                'short_description': 'Посещение древних наскальных рисунков',
                'full_description': '<p>Увлекательное путешествие в прошлое</p>',
                'price': 70,
                'duration_days': 1,
                'is_active': True
            }
        ]
        
        for tour_data in tours_data:
            tour, created = Tour.objects.get_or_create(
                title=tour_data['title'],
                defaults=tour_data
            )
            
            if created:
                self.stdout.write(
                    self.style.SUCCESS(f'Создан тур: {tour.title}')
                )
            else:
                self.stdout.write(
                    self.style.WARNING(f'Тур уже существует: {tour.title}')
                )