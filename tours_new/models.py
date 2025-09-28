# tours_new/models.py

from django.db import models
from django.urls import reverse
from ckeditor.fields import RichTextField
from django.utils.text import slugify
from django.utils import timezone
import uuid

# Абстрактная модель для SEO полей
class SEOFields(models.Model):
    meta_title = models.CharField('Meta Title', max_length=60, blank=True, 
                                 help_text='Заголовок для SEO (до 60 символов)')
    meta_description = models.CharField('Meta Description', max_length=160, blank=True,
                                      help_text='Описание для SEO (до 160 символов)')
    meta_keywords = models.CharField('Meta Keywords', max_length=255, blank=True,
                                   help_text='Ключевые слова для SEO (через запятую)')
    og_image = models.ImageField('OG Image', upload_to='og_images/', blank=True, null=True,
                               help_text='Изображение для соцсетей (1200×630px)')
    
    class Meta:
        abstract = True

class TourCategory(SEOFields):  # Наследуем от SEOFields
    name = models.CharField(max_length=100, verbose_name='Название категории')
    slug = models.SlugField(unique=True, verbose_name='URL-адрес')
    description = models.TextField(verbose_name='Описание', blank=True)
    image = models.ImageField(upload_to='categories/', verbose_name='Изображение', blank=True, null=True)
    is_active = models.BooleanField(default=True, verbose_name='Активна')
    order = models.PositiveIntegerField(default=0, verbose_name='Порядок отображения')
    
    class Meta:
        verbose_name = 'Категория тура'
        verbose_name_plural = 'Категории туров'
        ordering = ['order', 'name']
    
    def __str__(self):
        return self.name
    
    def get_absolute_url(self):
        return reverse('tours_new:category_detail', args=[self.slug])
    
    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.name)
            self.slug = base_slug
            while TourCategory.objects.filter(slug=self.slug).exists():
                self.slug = f"{base_slug}-{uuid.uuid4().hex[:8]}"
        super().save(*args, **kwargs)

class Country(SEOFields):  # Наследуем от SEOFields
    name = models.CharField(max_length=100, verbose_name='Название страны')
    slug = models.SlugField(unique=True, verbose_name='URL-адрес')
    description = RichTextField(verbose_name='Описание', blank=True)
    
    # Новые поля для дополнительной информации о стране
    general_info = RichTextField(verbose_name='Общая информация', blank=True)
    geography = RichTextField(verbose_name='Географическое положение', blank=True)
    climate = RichTextField(verbose_name='Климат и ландшафт', blank=True)
    history = RichTextField(verbose_name='История', blank=True)
    
    image = models.ImageField(upload_to='countries/', verbose_name='Изображение', blank=True, null=True)
    
    # Добавляем поле для видео URL
    video_url = models.URLField(blank=True, verbose_name='Видео URL (YouTube)')
    
    is_active = models.BooleanField(default=True, verbose_name='Активна')
    order = models.PositiveIntegerField(default=0, verbose_name='Порядок отображения')
    
    class Meta:
        verbose_name = 'Страна'
        verbose_name_plural = 'Страны'
        ordering = ['order', 'name']
    
    def __str__(self):
        return self.name
    
    def get_absolute_url(self):
        return reverse('tours_new:country_detail', args=[self.slug])
    
    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.name)
            self.slug = base_slug
            while Country.objects.filter(slug=self.slug).exists():
                self.slug = f"{base_slug}-{uuid.uuid4().hex[:8]}"
        super().save(*args, **kwargs)

class Region(SEOFields):  # Наследуем от SEOFields
    country = models.ForeignKey(Country, on_delete=models.CASCADE, related_name='regions', verbose_name='Страна')
    name = models.CharField(max_length=200, verbose_name='Название региона')
    slug = models.SlugField(unique=True, verbose_name='URL-адрес')
    description = RichTextField(verbose_name='Описание региона', blank=True)
    
    # Добавляем поля для вкладок (как в City)
    general_info = RichTextField(verbose_name='Общая информация', blank=True)
    historical_sites = RichTextField(verbose_name='Исторические объекты', blank=True)
    nature = RichTextField(verbose_name='Природа', blank=True)
    museums = RichTextField(verbose_name='Музеи', blank=True)
    excursions_info = RichTextField(verbose_name='Экскурсии', blank=True)
    
    # Добавляем флаги управления отображением (как в City)
    show_historical = models.BooleanField(default=True, verbose_name='Показывать "Исторические объекты"')
    show_nature = models.BooleanField(default=True, verbose_name='Показывать "Природа"')
    show_museums = models.BooleanField(default=True, verbose_name='Показывать "Музеи"')
    show_excursions = models.BooleanField(default=True, verbose_name='Показывать "Экскурсии"')
    show_tours = models.BooleanField(default=True, verbose_name='Показывать "Туры"')
    
    image = models.ImageField(upload_to='regions/', verbose_name='Изображение региона', blank=True, null=True)
    is_active = models.BooleanField(default=True, verbose_name='Активен')
    order = models.PositiveIntegerField(default=0, verbose_name='Порядок отображения')
    
    class Meta:
        verbose_name = 'Регион'
        verbose_name_plural = 'Регионы'
        ordering = ['order', 'name']
    
    def __str__(self):
        return f"{self.name} ({self.country.name})"
    
    def get_absolute_url(self):
        return reverse('tours_new:region_detail', kwargs={'country_slug': self.country.slug, 'region_slug': self.slug})
    
    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.name)
            self.slug = base_slug
            while Region.objects.filter(slug=self.slug).exists():
                self.slug = f"{base_slug}-{uuid.uuid4().hex[:8]}"
        super().save(*args, **kwargs)

class City(SEOFields):  # Наследуем от SEOFields
    region = models.ForeignKey(Region, on_delete=models.CASCADE, related_name='cities', verbose_name='Регион')
    name = models.CharField(max_length=200, verbose_name='Название города')
    slug = models.SlugField(unique=True, verbose_name='URL-адрес')
    
    # Разделы информации о городе
    general_info = RichTextField(verbose_name='Общая информация', blank=True)
    historical_sites = RichTextField(verbose_name='Исторические объекты', blank=True)
    nature = RichTextField(verbose_name='Природа', blank=True)
    museums = RichTextField(verbose_name='Музеи', blank=True)
    excursions_info = RichTextField(verbose_name='Экскурсии', blank=True)
    
    # Флаги для управления отображением меню
    show_historical = models.BooleanField(default=True, verbose_name='Показывать "Исторические объекты"')
    show_nature = models.BooleanField(default=True, verbose_name='Показывать "Природа"')
    show_museums = models.BooleanField(default=True, verbose_name='Показывать "Музеи"')
    show_excursions = models.BooleanField(default=True, verbose_name='Показывать "Экскурсии"')
    show_tours = models.BooleanField(default=True, verbose_name='Показывать "Туры"')
    
    image = models.ImageField(upload_to='cities/', verbose_name='Главное изображение', blank=True, null=True)
    is_active = models.BooleanField(default=True, verbose_name='Активен')
    order = models.PositiveIntegerField(default=0, verbose_name='Порядок отображения')
    
    class Meta:
        verbose_name = 'Город'
        verbose_name_plural = 'Города'
        ordering = ['order', 'name']
    
    def __str__(self):
        return f"{self.name} ({self.region.name}, {self.region.country.name})"
    
    def get_absolute_url(self):
        return reverse('tours_new:city_detail', kwargs={
            'country_slug': self.region.country.slug,
            'region_slug': self.region.slug,
            'city_slug': self.slug
        })
    
    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.name)
            self.slug = base_slug
            while City.objects.filter(slug=self.slug).exists():
                self.slug = f"{base_slug}-{uuid.uuid4().hex[:8]}"
        super().save(*args, **kwargs)

class Tour(SEOFields):  # Наследуем от SEOFields
    # Валюта
    CURRENCY_CHOICES = [
        ('USD', 'Доллар США'),
        ('EUR', 'Евро'),
        ('AZN', 'Азербайджанский манат'),
        ('RUB', 'Российский рубль'),
    ]
    
    title = models.CharField(max_length=200, verbose_name='Название тура')
    slug = models.SlugField(unique=True, verbose_name='URL-адрес')
    short_description = models.TextField(verbose_name='Краткое описание', blank=True)
    full_description = RichTextField(verbose_name='Полное описание', blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='Цена')
    
    # Валюта
    currency = models.CharField(
        max_length=3, 
        choices=CURRENCY_CHOICES,
        default='RUB',
        verbose_name='Валюта'
    )
    
    # Продолжительность
    duration_days = models.PositiveIntegerField(verbose_name='Продолжительность (дней)', default=0)
    duration_hours = models.PositiveIntegerField(verbose_name='Продолжительность (часов)', default=0)
    
    main_image = models.ImageField(upload_to='tours/', verbose_name='Главное изображение', blank=True, null=True)
    category = models.ForeignKey(TourCategory, on_delete=models.CASCADE, related_name='tours', verbose_name='Категория')
    country = models.ForeignKey(Country, on_delete=models.CASCADE, related_name='tours', verbose_name='Страна')
    
    # Добавим связь с регионом и городом
    region = models.ForeignKey(Region, on_delete=models.SET_NULL, null=True, blank=True, related_name='tours', verbose_name='Регион')
    city = models.ForeignKey(City, on_delete=models.SET_NULL, null=True, blank=True, related_name='tours', verbose_name='Город')
    
    # Что включено/не включено
    includes = RichTextField(verbose_name='Что включено', blank=True)
    excludes = RichTextField(verbose_name='Что не включено', blank=True)
    
    is_active = models.BooleanField(default=True, verbose_name='Активен')
    created_at = models.DateTimeField(default=timezone.now, verbose_name='Дата создания')
    updated_at = models.DateTimeField(default=timezone.now, verbose_name='Дата обновления')
    order = models.PositiveIntegerField(default=0, verbose_name='Порядок отображения')
    
    class Meta:
        verbose_name = 'Тур'
        verbose_name_plural = 'Туры'
        ordering = ['order', '-created_at']
    
    def __str__(self):
        return self.title
    
    def get_absolute_url(self):
        return reverse('tours_new:tour_detail', args=[self.id])
    
    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.title)
            self.slug = base_slug
            while Tour.objects.filter(slug=self.slug).exists():
                self.slug = f"{base_slug}-{uuid.uuid4().hex[:8]}"
        
        self.updated_at = timezone.now()
        super().save(*args, **kwargs)

class TourImage(models.Model):
    tour = models.ForeignKey(Tour, on_delete=models.CASCADE, related_name='images', verbose_name='Тур')
    image = models.ImageField(upload_to='tour_images/', verbose_name='Изображение')
    caption = models.CharField(max_length=200, verbose_name='Подпись', blank=True)
    order = models.PositiveIntegerField(default=0, verbose_name='Порядок')
    
    class Meta:
        verbose_name = 'Изображение тура'
        verbose_name_plural = 'Изображения туров'
        ordering = ['order']
    
    def __str__(self):
        return f"{self.tour.title} - {self.caption or 'Изображение'}"

class Excursion(SEOFields):  # Наследуем от SEOFields
    # Валюта
    CURRENCY_CHOICES = [
        ('USD', 'Доллар США'),
        ('EUR', 'Евро'),
        ('AZN', 'Азербайджанский манат'),
        ('RUB', 'Российский рубль'),
    ]
    
    title = models.CharField(max_length=200, verbose_name='Название экскурсии')
    slug = models.SlugField(unique=True, verbose_name='URL-адрес')
    short_description = models.TextField(verbose_name='Краткое описание', blank=True)
    full_description = RichTextField(verbose_name='Полное описание', blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='Цена')
    
    # Валюта
    currency = models.CharField(
        max_length=3, 
        choices=CURRENCY_CHOICES, 
        default='RUB',
        verbose_name='Валюта'
    )
    
    # Продолжительность
    duration_hours = models.PositiveIntegerField(verbose_name='Продолжительность (часов)', default=0)
    
    main_image = models.ImageField(upload_to='excursions/', verbose_name='Главное изображение', blank=True, null=True)
    country = models.ForeignKey(Country, on_delete=models.CASCADE, related_name='excursions', verbose_name='Страна')
    
    # Добавим связь с регионом и городом (с уникальными related_name)
    region = models.ForeignKey(
        Region, 
        on_delete=models.SET_NULL, 
        null=True, 
        blank=True, 
        related_name='region_excursions',
        verbose_name='Регион'
    )
    city = models.ForeignKey(
        City, 
        on_delete=models.SET_NULL, 
        null=True, 
        blank=True, 
        related_name='city_excursions',
        verbose_name='Город'
    )
    
    # Что включено/не включено
    includes = RichTextField(verbose_name='Что включено', blank=True)
    excludes = RichTextField(verbose_name='Что не включено', blank=True)
    
    is_active = models.BooleanField(default=True, verbose_name='Активна')
    created_at = models.DateTimeField(default=timezone.now, verbose_name='Дата создания')
    updated_at = models.DateTimeField(default=timezone.now, verbose_name='Дата обновления')
    display_order = models.PositiveIntegerField(default=0, verbose_name='Порядок отображения')
    
    class Meta:
        verbose_name = 'Экскурсия'
        verbose_name_plural = 'Экскурсии'
        ordering = ['display_order', 'title']
    
    def __str__(self):
        return self.title
    
    def get_absolute_url(self):
        return reverse('tours_new:excursion_detail', args=[self.id])
    
    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.title)
            self.slug = base_slug
            while Excursion.objects.filter(slug=self.slug).exists():
                self.slug = f"{base_slug}-{uuid.uuid4().hex[:8]}"
        
        self.updated_at = timezone.now()
        super().save(*args, **kwargs)

class ExcursionImage(models.Model):
    excursion = models.ForeignKey(Excursion, on_delete=models.CASCADE, related_name='images', verbose_name='Экскурсия')
    image = models.ImageField(upload_to='excursion_images/', verbose_name='Изображение')
    caption = models.CharField(max_length=200, verbose_name='Подпись', blank=True)
    order = models.PositiveIntegerField(default=0, verbose_name='Порядок')
    
    class Meta:
        verbose_name = 'Изображение экскурсии'
        verbose_name_plural = 'Изображения экскурсий'
        ordering = ['order']
    
    def __str__(self):
        return f"{self.excursion.title} - {self.caption or 'Изображение'}"

class ExcursionBooking(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Ожидает подтверждения'),
        ('confirmed', 'Подтверждено'),
        ('cancelled', 'Отменено'),
        ('completed', 'Завершено'),
    ]
    
    excursion = models.ForeignKey(Excursion, on_delete=models.CASCADE, verbose_name='Экскурсия')
    date = models.DateField(verbose_name='Дата экскурсии')
    participants = models.PositiveIntegerField(verbose_name='Количество участников', default=1)
    name = models.CharField(max_length=100, verbose_name='Имя')
    phone = models.CharField(max_length=20, verbose_name='Телефон')
    email = models.EmailField(verbose_name='Email')
    comments = models.TextField(verbose_name='Комментарии', blank=True)
    status = models.CharField(
        max_length=10, 
        choices=STATUS_CHOICES, 
        default='pending', 
        verbose_name='Статус'
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата создания')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='Дата обновления')
    
    class Meta:
        verbose_name = 'Бронирование экскурсии'
        verbose_name_plural = 'Бронирования экскурсий'
        ordering = ['-created_at']
    
    def __str__(self):
        return f'{self.name} - {self.excursion.title} - {self.date}'
    
    def get_total_price(self):
        """Рассчитывает общую стоимость бронирования"""
        return self.excursion.price * self.participants

class Booking(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Ожидает подтверждения'),
        ('confirmed', 'Подтверждено'),
        ('cancelled', 'Отменено'),
        ('completed', 'Завершено'),
    ]
    
    tour = models.ForeignKey(Tour, on_delete=models.CASCADE, verbose_name='Тур')
    date = models.DateField(verbose_name='Дата тура')
    participants = models.PositiveIntegerField(verbose_name='Количество участников', default=1)
    name = models.CharField(max_length=100, verbose_name='Имя')
    phone = models.CharField(max_length=20, verbose_name='Телефон')
    email = models.EmailField(verbose_name='Email')
    comments = models.TextField(verbose_name='Комментарии', blank=True)
    status = models.CharField(
        max_length=10, 
        choices=STATUS_CHOICES, 
        default='pending', 
        verbose_name='Статус'
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата создания')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='Дата обновления')
    
    class Meta:
        verbose_name = 'Бронирование тура'
        verbose_name_plural = 'Бронирования туров'
        ordering = ['-created_at']
    
    def __str__(self):
        return f'{self.name} - {self.tour.title} - {self.date}'
    
    def get_total_price(self):
        """Рассчитывает общую стоимость бронирования"""
        return self.tour.price * self.participants