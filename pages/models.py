import re
from django.db import models
from django.urls import reverse
from ckeditor.fields import RichTextField
from django.utils.text import slugify
from django.utils import timezone
import uuid
from django.utils.html import format_html, strip_tags
from embed_video.fields import EmbedVideoField
from colorfield.fields import ColorField

# Абстрактная модель для SEO полей с автогенерацией
class SEOFields(models.Model):
    meta_title = models.CharField('Meta Title', max_length=60, blank=True, 
                                 help_text='Заголовок для SEO (до 60 символов)')
    meta_description = models.CharField('Meta Description', max_length=160, blank=True,
                                      help_text='Описание для SEO (до 160 символов)')
    meta_keywords = models.CharField('Meta Keywords', max_length=255, blank=True,
                                   help_text='Ключевые слова для SEO (через запятую)')
    og_image = models.ImageField('OG Image', upload_to='og_images/', blank=True, null=True,
                               help_text='Изображение для соцсетей (1200×630px)')
    image_alt = models.CharField('Alt текст', max_length=200, blank=True,
                               help_text='Alt текст для изображений (автогенерация)')
    
    class Meta:
        abstract = True

    def generate_meta_title(self):
        """Генерация meta_title из заголовка"""
        if hasattr(self, 'title') and self.title:
            return self.title[:60]
        elif hasattr(self, 'name') and self.name:
            return self.name[:60]
        return ""

    def generate_meta_description(self):
        """Генерация meta_description из контента"""
        content_fields = ['content', 'description', 'short_description', 'text', 'full_description']
        
        for field_name in content_fields:
            if hasattr(self, field_name):
                content = getattr(self, field_name, "")
                if content:
                    # Удаляем HTML теги
                    clean_content = strip_tags(str(content))
                    # Убираем лишние пробелы и переносы
                    clean_content = re.sub(r'\s+', ' ', clean_content).strip()
                    # Обрезаем до 160 символов
                    if len(clean_content) > 160:
                        return clean_content[:157] + '...'
                    return clean_content
        return ""

    def generate_meta_keywords(self):
        """Генерация meta_keywords из заголовка и тегов"""
        keywords = []
        
        # Основные ключевые слова для туристического сайта
        base_keywords = [
            'туры в Азербайджан',
            'путешествия по Азербайджану', 
            'экскурсии Баку',
            'туризм Азербайджан',
            'отдых в Азербайджане',
            'туры из России в Азербайджан',
            'туры из Москвы в Баку',
            'индивидуальные туры',
            'групповые туры'
        ]
        keywords.extend(base_keywords)
        
        # Добавляем слова из заголовка
        title = ""
        if hasattr(self, 'title') and self.title:
            title = self.title
        elif hasattr(self, 'name') and self.name:
            title = self.name
            
        if title:
            title_words = title.lower().split()
            keywords.extend([word for word in title_words if len(word) > 3])
        
        # Убираем дубли и ограничиваем количество
        unique_keywords = list(dict.fromkeys(keywords))
        return ', '.join(unique_keywords[:15])

    def generate_image_alt(self):
        """Генерация alt текста для изображений"""
        if hasattr(self, 'title') and self.title:
            return f"{self.title} - Travel Studio Azerbaijan"
        elif hasattr(self, 'name') and self.name:
            return f"{self.name} - Travel Studio Azerbaijan"
        return "Travel Studio Azerbaijan"

    def save(self, *args, **kwargs):
        """Автогенерация SEO-полей при сохранении"""
        
        # Генерация meta_title
        if not self.meta_title:
            self.meta_title = self.generate_meta_title()
        
        # Генерация meta_description
        if not self.meta_description:
            self.meta_description = self.generate_meta_description()
        
        # Генерация meta_keywords
        if not self.meta_keywords:
            self.meta_keywords = self.generate_meta_keywords()
        
        # Генерация alt текста
        if not self.image_alt:
            self.image_alt = self.generate_image_alt()
        
        super().save(*args, **kwargs)

# Модель: Внешний вид сайта (цвета, логотип, фон)
class SiteAppearance(models.Model):
    primary_color = ColorField(default='#073247', verbose_name='Основной цвет')
    secondary_color = ColorField(default='#FF6B6B', verbose_name='Дополнительный цвет')
    accent_color = ColorField(default='#36B37E', verbose_name='Акцентный цвет')
    accept_color = ColorField(default='#16a085', verbose_name='Цвет подтверждения')
    text_color = ColorField(default='#333333', verbose_name='Цвет текста')
    dark_text = ColorField(default='#031d29', verbose_name='Темный текст')
    background_color = ColorField(default='#FFFFFF', verbose_name='Цвет фона')
    card_bg_color = ColorField(default='#073247', verbose_name='Фон карточек')
    
    # Новые поля для настройки цветов блоков главной страницы
    regions_bg_color = ColorField(default='#073247', verbose_name='Фон регионов')
    regions_text_color = ColorField(default='#ffffff', verbose_name='Текст регионов')
    regions_btn_color = ColorField(default='#035170', verbose_name='Кнопка регионов')
    regions_btn_text_color = ColorField(default='#ffffff', verbose_name='Текст кнопки регионов')
    
    tours_bg_color = ColorField(default='#073247', verbose_name='Фон туров')
    tours_text_color = ColorField(default='#ffffff', verbose_name='Текст туров')
    tours_btn_color = ColorField(default='#035170', verbose_name='Кнопка туров')
    tours_btn_text_color = ColorField(default='#ffffff', verbose_name='Текст кнопки туров')
    
    excursions_bg_color = ColorField(default='#073247', verbose_name='Фон экскурсий')
    excursions_text_color = ColorField(default='#ffffff', verbose_name='Текст экскурсий')
    excursions_btn_color = ColorField(default='#035170', verbose_name='Кнопка экскурсий')
    excursions_btn_text_color = ColorField(default='#ffffff', verbose_name='Текст кнопки экскурсий')
    
    # Новые блоки
    transport_bg_color = ColorField(default='#2c3e50', verbose_name='Фон транспорта')
    transport_text_color = ColorField(default='#ffffff', verbose_name='Текст транспорта')
    transport_btn_color = ColorField(default='#e74c3c', verbose_name='Кнопка транспорта')
    transport_btn_text_color = ColorField(default='#ffffff', verbose_name='Текст кнопки транспорта')
    
    mice_bg_color = ColorField(default='#8e44ad', verbose_name='Фон MICE')
    mice_text_color = ColorField(default='#ffffff', verbose_name='Текст MICE')
    mice_btn_color = ColorField(default='#3498db', verbose_name='Кнопка MICE')
    mice_btn_text_color = ColorField(default='#ffffff', verbose_name='Текст кнопки MICE')
    
    adventure_bg_color = ColorField(default='#27ae60', verbose_name='Фон приключений')
    adventure_text_color = ColorField(default='#ffffff', verbose_name='Текст приключений')
    adventure_btn_color = ColorField(default='#f39c12', verbose_name='Кнопка приключений')
    adventure_btn_text_color = ColorField(default='#ffffff', verbose_name='Текст кнопки приключений')
    
    hotels_bg_color = ColorField(default='#d35400', verbose_name='Фон отелей')
    hotels_text_color = ColorField(default='#ffffff', verbose_name='Текст отелей')
    hotels_btn_color = ColorField(default='#16a085', verbose_name='Кнопка отелей')
    hotels_btn_text_color = ColorField(default='#ffffff', verbose_name='Текст кнопки отелей')
    
    special_offers_bg_color = ColorField(default='#c0392b', verbose_name='Фон спецпредложений')
    special_offers_text_color = ColorField(default='#ffffff', verbose_name='Текст спецпредложений')
    special_offers_btn_color = ColorField(default='#f1c40f', verbose_name='Кнопка спецпредложений')
    special_offers_btn_text_color = ColorField(default='#000000', verbose_name='Текст кнопки спецпредложений')
    
    logo = models.ImageField(upload_to='site/logo/', blank=True, null=True, verbose_name='Логотип')
    favicon = models.ImageField(upload_to='site/favicon/', blank=True, null=True, verbose_name='Фавикон')
    background_image = models.ImageField(upload_to='site/background/', blank=True, null=True, verbose_name='Фоновое изображение')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='Последнее обновление')
    
    class Meta:
        verbose_name = 'Внешний вид сайта'
        verbose_name_plural = 'Внешний вид сайта'
    
    def __str__(self):
        return 'Настройки внешнего вида'
    
    def save(self, *args, **kwargs):
        # Гарантируем, что будет только одна запись
        self.pk = 1
        super().save(*args, **kwargs)
    
    def logo_tag(self):
        if self.logo:
            return format_html('<img src="{}" width="100" height="auto" />'.format(self.logo.url))
        return "Логотип не установлен"
    logo_tag.short_description = 'Превью логотипа'
    
    def favicon_tag(self):
        if self.favicon:
            return format_html('<img src="{}" width="32" height="32" />'.format(self.favicon.url))
        return "Фавикон не установлен"
    favicon_tag.short_description = 'Превью фавикона'

# Модель: Настройки сайта
class SiteSettings(models.Model):
    company_name = models.CharField(max_length=200, verbose_name='Название компании', default='My Travel Site')
    phone = models.CharField(max_length=20, verbose_name='Телефон', default='+7 (4955 123-45-67')
    email = models.EmailField(verbose_name='Email', default='info@mytravelsite.com')
    address = models.TextField(verbose_name='Адрес', default='Москва, ул. Примерная, д. 123')
    working_hours = models.CharField(max_length=200, verbose_name='Режим работы', blank=True)
    facebook_url = models.URLField(verbose_name='Facebook', blank=True)
    instagram_url = models.URLField(verbose_name='Instagram', blank=True)
    twitter_url = models.URLField(verbose_name='Twitter', blank=True)
    youtube_url = models.URLField(verbose_name='YouTube', blank=True)
    about_text = models.TextField(verbose_name='О компании (футер)', default='Лучшие туры по всему миру по доступным ценам. Мы работаем с 2010 года.')
    
    # Добавленные поля для мета-информации
    default_meta_description = models.TextField(
        'Описание по умолчанию для мета-тега description',
        blank=True,
        help_text='Используется, если для страницы не указано собственное описание'
    )
    default_meta_keywords = models.CharField(
        'Ключевые слова по умолчанию для мета-тега keywords',
        max_length=255,
        blank=True,
        help_text='Используются, если для страницы не указаны собственные ключевые слова'
    )
    
    class Meta:
        verbose_name = 'Настройки сайта'
        verbose_name_plural = 'Настройки сайта'
    
    def __str__(self):
        return self.company_name
    
    def save(self, *args, **kwargs):
        # Гарантируем, что будет только одна запись
        self.pk = 1
        super().save(*args, **kwargs)

# Модель: Настройки главной страницы
class HomePageSettings(models.Model):
    show_regions_block = models.BooleanField(default=True, verbose_name='Показывать блок "Регионы"')
    show_tours_block = models.BooleanField(default=True, verbose_name='Показывать блок "Туры"')
    show_excursions_block = models.BooleanField(default=True, verbose_name='Показывать блок "Экскурсии"')
    show_transport_block = models.BooleanField(default=True, verbose_name='Показывать блок "Транспорт"')
    show_mice_block = models.BooleanField(default=True, verbose_name='Показывать блок "MICE"')
    show_special_block = models.BooleanField(default=True, verbose_name='Показывать специальный блок')
    show_hotels_block = models.BooleanField(default=True, verbose_name='Показывать блок "Отели"')
    show_events_block = models.BooleanField(default=True, verbose_name='Показывать блок "Мероприятия"')
    show_gastronomy_block = models.BooleanField(default=True, verbose_name='Показывать блок "Гастрономия"')
    show_culture_block = models.BooleanField(default=True, verbose_name='Показывать блок "Культура"')
    show_adventure_block = models.BooleanField(default=True, verbose_name='Показывать блок "Приключения"')
    show_advantages_block = models.BooleanField(default=True, verbose_name='Показывать блок "Почему выбирают нас"')
    show_wellness_block = models.BooleanField(default=True, verbose_name='Показывать блок "СПА и wellness"')
    
    class Meta:
        verbose_name = 'Настройки главной страницы'
        verbose_name_plural = 'Настройки главной страницы'
    
    def __str__(self):
        return 'Настройки главной страницы'
    
    def save(self, *args, **kwargs):
        # Гарантируем, что будет только одна запись
        self.pk = 1
        super().save(*args, **kwargs)

# Модель: Слайды главной страницы
class HomePageSlide(models.Model):
    homepage_settings = models.ForeignKey(
        HomePageSettings, 
        on_delete=models.CASCADE, 
        related_name='slides',
        verbose_name='Настройки главной страницы',
        default=1  # ID единственной записи HomePageSettings
    )
    title = models.CharField(max_length=200, verbose_name='Заголовок слайда')
    description = models.TextField(verbose_name='Описание слайда', blank=True)
    image = models.ImageField(upload_to='home_slides/', verbose_name='Изображение слайда')
    is_active = models.BooleanField(default=True, verbose_name='Активен')
    order = models.PositiveIntegerField(default=0, verbose_name='Порядок отображения')
    
    # Поля для кнопки слайдера
    button_1_text = models.CharField(max_length=50, verbose_name='Текст первой кнопки', default='Наши туры')
    button_1_url = models.CharField(max_length=200, verbose_name='URL первой кнопки', default='/tours/')
    button_2_text = models.CharField(max_length=50, verbose_name='Текст второй кнопки', default='Регионы')
    button_2_url = models.CharField(max_length=200, verbose_name='URL второй кнопки', default='/regions/')
    
    class Meta:
        verbose_name = 'Слайд главной страницы'
        verbose_name_plural = 'Слайды главной страницы'
        ordering = ['order']
    
    def __str__(self):
        return self.title
    
    def image_tag(self):
      if self.image:
            return format_html('<img src="{}" width="150" height="auto" />'.format(self.image.url))
      return "No Image"
    image_tag.short_description = 'Image Preview'

# Модель: Изображения для блоков главной страницы
class HomePageBlockImage(models.Model):
    BLOCK_CHOICES = [
        ('regions', 'Регионы Азербайджана'),
        ('tours', 'Туры по Азербайджану'),
        ('excursions', 'Экскурсии'),
        ('transport', 'Транспорт'),
        ('mice', 'MICE'),
        ('special', 'Специальные предложения'),
        ('hotels', 'Отели'),
        ('events', 'Мероприятия'),
        ('gastronomy', 'Гастрономия'),
        ('culture', 'Культура'),
        ('adventure', 'Приключения'),
        ('wellness', 'СПА и wellness'),
    ]
    
    block_type = models.CharField(max_length=20, choices=BLOCK_CHOICES, unique=True, verbose_name='Тип блока')
    image = models.ImageField(upload_to='home_blocks/', verbose_name='Изображение блока')
    is_active = models.BooleanField(default=True, verbose_name='Активно')
    
    class Meta:
        verbose_name = 'Изображение блока главной страницы'
        verbose_name_plural = 'Изображения блоков главной страницы'
    
    def __str__(self):
        return self.get_block_type_display()
    
    def image_tag(self):
        if self.image:
            return format_html('<img src="{}" width="150" height="auto" />'.format(self.image.url))
        return "No Image"
    image_tag.short_description = 'Image Preview'

# Модель: Блоки главной страницы
class HomePageBlock(models.Model):
    BLOCK_CHOICES = [
        ('regions', 'Регионы Азербайджана'),
        ('tours', 'Туры по Азербайджану'),
        ('excursions', 'Экскурсии'),
        ('transport', 'Транспорт'),
        ('mice', 'MICE'),
        ('special', 'Специальные предложения'),
        ('hotels', 'Отели'),
        ('events', 'Мероприятия'),
        ('gastronomy', 'Гастрономия'),
        ('culture', 'Культура'),
        ('adventure', 'Приключения'),
        ('wellness', 'СПА и wellness'),
    ]
    
    block_type = models.CharField(max_length=20, choices=BLOCK_CHOICES, unique=True, verbose_name='Тип блока')
    title = models.CharField(max_length=200, verbose_name='Заголовок блока', default='')
    description = models.TextField(verbose_name='Описание блока', default='')
    button_text = models.CharField(max_length=50, verbose_name='Текст кнопки', default='Подробнее')
    link = models.CharField(max_length=200, verbose_name='Ссылка блока', default='')
    is_active = models.BooleanField(default=True, verbose_name='Активно')
    
    class Meta:
        verbose_name = 'Блок главной страницы'
        verbose_name_plural = 'Блоки главной страницы'
    
    def __str__(self):
        return self.get_block_type_display()

# Модель: Страницы сайта
class Page(SEOFields):
    title = models.CharField(max_length=200, verbose_name='Заголовок страницы')
    slug = models.SlugField(unique=True, verbose_name='URL-адрес')
    content = RichTextField(verbose_name='Содержимое страницы')
    image = models.ImageField(upload_to='pages/', verbose_name='Изображение', blank=True, null=True)
    is_active = models.BooleanField(default=True, verbose_name='Активна')
    is_home = models.BooleanField(default=False, verbose_name='Главная страница')
    created_at = models.DateTimeField(default=timezone.now, verbose_name='Дата создания')
    updated_at = models.DateTimeField(default=timezone.now, verbose_name='Дата обновления')
    order = models.IntegerField(default=0, verbose_name="Порядок отображения")
    video_url = EmbedVideoField(verbose_name='Видео URL (YouTube)', blank=True, null=True)
    
    class Meta:
        verbose_name = 'Страница'
        verbose_name_plural = 'Страницы'
        ordering = ['order', 'title']
    
    def __str__(self):
        return self.title
    
    def get_absolute_url(self):
        if self.is_home:
            return '/'
        elif self.slug in ['about', 'transfers', 'excursions', 'mice', 'contacts']:
            return f'/{self.slug}/'
        else:
            return f'/pages/{self.slug}/'
    
    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.title)
            self.slug = base_slug
            counter = 1
            while Page.objects.filter(slug=self.slug).exists():
                self.slug = f"{base_slug}-{counter}"
                counter += 1
        
        if self.is_home:
            Page.objects.filter(is_home=True).exclude(id=self.id).update(is_home=False)
        
        self.updated_at = timezone.now()
        super().save(*args, **kwargs)
    
    def image_tag(self):
        if self.image:
            return format_html('<img src="{}" width="150" height="auto" />'.format(self.image.url))
        return "No Image"
    image_tag.short_description = 'Image Preview'
    
    def get_youtube_id(self):
        if not self.video_url:
            return None
        patterns = [
            r'(?:youtube\.com\/watch\?v=|\/embed\/|youtu\.be\/)([^&?\/]+)',
            r'youtube\.com\/watch\?.*&v=([^&]+)',
        ]
        for pattern in patterns:
            match = re.search(pattern, str(self.video_url))
            if match:
                return match.group(1)
        return None

# Модель: Услуги трансфера
class TransferService(SEOFields):
    title = models.CharField(max_length=200, verbose_name='Название услуги')
    description = models.TextField(verbose_name='Описание')
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='Цена')
    image = models.ImageField(upload_to='transfers/', verbose_name='Изображение', blank=True, null=True)
    is_active = models.BooleanField(default=True, verbose_name='Активна')
    created_at = models.DateTimeField(default=timezone.now, verbose_name='Дата создания')
    video_url = EmbedVideoField(verbose_name='Видео URL (YouTube)', blank=True, null=True)
    
    class Meta:
        verbose_name = 'Услуга трансфера'
        verbose_name_plural = 'Услуги трансферов'
        ordering = ['title']
    
    def __str__(self):
        return self.title
    
    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
    
    def image_tag(self):
        if self.image:
            return format_html('<img src="{}" width="150" height="auto" />'.format(self.image.url))
        return "No Image"
    image_tag.short_description = 'Image Preview'
    
    def get_youtube_id(self):
        if not self.video_url:
            return None
        patterns = [
            r'(?:youtube\.com\/watch\?v=|\/embed\/|youtu\.be\/)([^&?\/]+)',
            r'youtube\.com\/watch\?.*&v=([^&]+)',
        ]
        for pattern in patterns:
            match = re.search(pattern, str(self.video_url))
            if match:
                return match.group(1)
        return None

# Модель: Отзывы
class Review(models.Model):
    RATING_CHOICES = [
        (1, '1 звезда'),
        (2, '2 звезды'),
        (3, '3 звезды'),
        (4, '4 звезды'),
        (5, '5 звезд'),
    ]
    
    page = models.ForeignKey(Page, on_delete=models.CASCADE, related_name='rewiews', blank=True, null=True, verbose_name='Страница')
    author_name = models.CharField(max_length=100, verbose_name='Имя автора')
    author_email = models.EmailField(verbose_name='Email автора')
    rating = models.IntegerField(choices=RATING_CHOICES, verbose_name='Оценка')
    comment = models.TextField(verbose_name='Комментарий')
    created_at = models.DateTimeField(default=timezone.now, verbose_name='Дата создания')
    is_active = models.BooleanField(default=False, verbose_name='Активен')
    
    class Meta:
        verbose_name = 'Отзыв'
        verbose_name_plural = 'Отзывы'
        ordering = ['-created_at']
    
    def __str__(self):
        if self.page:
            return f'Отзыв от {self.author_name} для страницы "{self.page.title}"'
        return f'Отзыв от {self.author_name} (общий)'

# Модель: MICE услуги
class MiceService(SEOFields):
    title = models.CharField(max_length=200, verbose_name='Название услуги')
    description = models.TextField(verbose_name='Описание')
    image = models.ImageField(upload_to='mice/', verbose_name='Изображение', blank=True, null=True)
    is_active = models.BooleanField(default=True, verbose_name='Активна')
    created_at = models.DateTimeField(default=timezone.now, verbose_name='Дата создания')
    video_url = EmbedVideoField(verbose_name='Видео URL (YouTube)', blank=True, null=True)
    
    class Meta:
        verbose_name = 'MICE услуга'
        verbose_name_plural = 'MICE услуги'
        ordering = ['title']
    
    def __str__(self):
        return self.title
    
    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
    
    def image_tag(self):
        if self.image:
            return format_html('<img src="{}" width="150" height="auto" />'.format(self.image.url))
        return "No Image"
    image_tag.short_description = 'Image Preview'
    
    def get_youtube_id(self):
        if not self.video_url:
            return None
        patterns = [
            r'(?:youtube\.com\/watch\?v=|\/embed\/|youtu\.be\/)([^&?\/]+)',
            r'youtube\.com\/watch\?.*&v=([^&]+)',
        ]
        for pattern in patterns:
            match = re.search(pattern, str(self.video_url))
            if match:
                return match.group(1)
        return None

# Модель: Контактные заявки
class ContactRequest(models.Model):
    name = models.CharField(max_length=100, verbose_name='Имя')
    email = models.EmailField(verbose_name='Email')
    phone = models.CharField(max_length=20, verbose_name='Телефон', blank=True)
    subject = models.CharField(max_length=200, verbose_name='Тема')
    message = models.TextField(verbose_name='Сообщение')
    created_at = models.DateTimeField(default=timezone.now, verbose_name='Дата создания')
    is_processed = models.BooleanField(default=False, verbose_name='Обработано')
    
    class Meta:
        verbose_name = 'Контактная заявка'
        verbose_name_plural = 'Контактные заявки'
        ordering = ['-created_at']
    
    def __str__(self):
        return f'Заявка от {self.name} - {self.subject}'

# Модель: Категории путешествий
class TravelCategory(SEOFields):
    name = models.CharField(max_length=100, verbose_name='Название категории')
    slug = models.SlugField(unique=True, verbose_name='URL-адрес')
    description = RichTextField(verbose_name='Описание', blank=True)
    image = models.ImageField(upload_to='travel_categories/', blank=True, null=True, verbose_name='Изображение')
    is_active = models.BooleanField(default=True, verbose_name='Активна')
    order = models.PositiveIntegerField(default=0, verbose_name='Порядок отображения')
    video_url = EmbedVideoField(verbose_name='Видео URL (YouTube)', blank=True, null=True)
    
    class Meta:
        verbose_name = 'Категория путешествий'
        verbose_name_plural = 'Категории путешествий'
        ordering = ['order', 'name']
    
    def __str__(self):
        return self.name
    
    def get_absolute_url(self):
        return f'/travel/{self.slug}/'
    
    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.name)
            self.slug = base_slug
            counter = 1
            while TravelCategory.objects.filter(slug=self.slug).exists():
                self.slug = f"{base_slug}-{counter}"
                counter += 1
        super().save(*args, **kwargs)
    
    def image_tag(self):
        if self.image:
            return format_html('<img src="{}" width="150" height="auto" />'.format(self.image.url))
        return "No Image"
    image_tag.short_description = 'Image Preview'
    
    def get_youtube_id(self):
        if not self.video_url:
            return None
        patterns = [
            r'(?:youtube\.com\/watch\?v=|\/embed\/|youtu\.be\/)([^&?\/]+)',
            r'youtube\.com\/watch\?.*&v=([^&]+)',
        ]
        for pattern in patterns:
            match = re.search(pattern, str(self.video_url))
            if match:
                return match.group(1)
        return None

# Модель: Страницы путешествий
class TravelPage(SEOFields):
    category = models.ForeignKey(TravelCategory, on_delete=models.CASCADE, related_name='pages', verbose_name='Категория')
    title = models.CharField(max_length=200, verbose_name='Заголовок')
    slug = models.SlugField(unique=True, verbose_name='URL-адрес')
    content = RichTextField(verbose_name='Содержимое')
    image = models.ImageField(upload_to='travel_pages/', verbose_name='Изображение', blank=True, null=True)
    is_active = models.BooleanField(default=True, verbose_name='Активна')
    order = models.PositiveIntegerField(default=0, verbose_name='Порядок отображения')
    created_at = models.DateTimeField(default=timezone.now, verbose_name='Дата создания')
    updated_at = models.DateTimeField(default=timezone.now, verbose_name='Дата обновления')
    video_url = EmbedVideoField(verbose_name='Видео URL (YouTube)', blank=True, null=True)
    
    class Meta:
        verbose_name = 'Страница путешествий'
        verbose_name_plural = 'Страницы путешествий'
        ordering = ['category', 'order']
    
    def __str__(self):
        return self.title
    
    def get_absolute_url(self):
        return f'/travel/{self.category.slug}/{self.slug}/'
    
    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.title)
            self.slug = base_slug
            counter = 1
            while TravelPage.objects.filter(slug=self.slug).exists():
                self.slug = f"{base_slug}-{counter}"
                counter += 1
        
        self.updated_at = timezone.now()
        super().save(*args, **kwargs)
    
    def image_tag(self):
        if self.image:
            return format_html('<img src="{}" width="150" height="auto" />'.format(self.image.url))
        return "No Image"
    image_tag.short_description = 'Image Preview'
    
    def get_youtube_id(self):
        if not self.video_url:
            return None
        patterns = [
            r'(?:youtube\.com\/watch\?v=|\/embed\/|youtu\.be\/)([^&?\/]+)',
            r'youtube\.com\/watch\?.*&v=([^&]+)',
        ]
        for pattern in patterns:
            match = re.search(pattern, str(self.video_url))
            if match:
                return match.group(1)
        return None