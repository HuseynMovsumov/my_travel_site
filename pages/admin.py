# Файл: my_travel_site/main/admin.py
# Административная панель для моделей основного приложения

from django import forms
from django.contrib import admin
from django.utils.html import format_html
from ckeditor.widgets import CKEditorWidget
from embed_video.admin import AdminVideoMixin
from .models import (
    Page, TransferService, SiteSettings, Review, MiceService, 
    ContactRequest, HomePageSettings, HomePageSlide, 
    HomePageBlockImage, HomePageBlock, TravelCategory, TravelPage,
    SiteAppearance
)

# Форма для модели SiteAppearance с нативными цветовыми полями
class SiteAppearanceAdminForm(forms.ModelForm):
    class Meta:
        model = SiteAppearance
        fields = '__all__'
        widgets = {
            'primary_color': forms.TextInput(attrs={
                'type': 'color', 
                'style': 'width: 80px; height: 40px; border: 1px solid #ccc; border-radius: 4px;'
            }),
            'secondary_color': forms.TextInput(attrs={
                'type': 'color', 
                'style': 'width: 80px; height: 40px; border: 1px solid #ccc; border-radius: 4px;'
            }),
            'accent_color': forms.TextInput(attrs={
                'type': 'color', 
                'style': 'width: 80px; height: 40px; border: 1px solid #ccc; border-radius: 4px;'
            }),
            'accept_color': forms.TextInput(attrs={
                'type': 'color', 
                'style': 'width: 80px; height: 40px; border: 1px solid #ccc; border-radius: 4px;'
            }),
            'text_color': forms.TextInput(attrs={
                'type': 'color', 
                'style': 'width: 80px; height: 40px; border: 1px solid #ccc; border-radius: 4px;'
            }),
            'dark_text': forms.TextInput(attrs={
                'type': 'color', 
                'style': 'width: 80px; height: 40px; border: 1px solid #ccc; border-radius: 4px;'
            }),
            'background_color': forms.TextInput(attrs={
                'type': 'color', 
                'style': 'width: 80px; height: 40px; border: 1px solid #ccc; border-radius: 4px;'
            }),
            'card_bg_color': forms.TextInput(attrs={
                'type': 'color', 
                'style': 'width: 80px; height: 40px; border: 1px solid #ccc; border-radius: 4px;'
            }),
            'regions_bg_color': forms.TextInput(attrs={
                'type': 'color', 
                'style': 'width: 80px; height: 40px; border: 1px solid #ccc; border-radius: 4px;'
            }),
            'regions_text_color': forms.TextInput(attrs={
                'type': 'color', 
                'style': 'width: 80px; height: 40px; border: 1px solid #ccc; border-radius: 4px;'
            }),
            'regions_btn_color': forms.TextInput(attrs={
                'type': 'color', 
                'style': 'width: 80px; height: 40px; border: 1px solid #ccc; border-radius: 4px;'
            }),
            'regions_btn_text_color': forms.TextInput(attrs={
                'type': 'color', 
                'style': 'width: 80px; height: 40px; border: 1px solid #ccc; border-radius: 4px;'
            }),
            'tours_bg_color': forms.TextInput(attrs={
                'type': 'color', 
                'style': 'width: 80px; height: 40px; border: 1px solid #ccc; border-radius: 4px;'
            }),
            'tours_text_color': forms.TextInput(attrs={
                'type': 'color', 
                'style': 'width: 80px; height: 40px; border: 1px solid #ccc; border-radius: 4px;'
            }),
            'tours_btn_color': forms.TextInput(attrs={
                'type': 'color', 
                'style': 'width: 80px; height: 40px; border: 1px solid #ccc; border-radius: 4px;'
            }),
            'tours_btn_text_color': forms.TextInput(attrs={
                'type': 'color', 
                'style': 'width: 80px; height: 40px; border: 1px solid #ccc; border-radius: 4px;'
            }),
            'excursions_bg_color': forms.TextInput(attrs={
                'type': 'color', 
                'style': 'width: 80px; height: 40px; border: 1px solid #ccc; border-radius: 4px;'
            }),
            'excursions_text_color': forms.TextInput(attrs={
                'type': 'color', 
                'style': 'width: 80px; height: 40px; border: 1px solid #ccc; border-radius: 4px;'
            }),
            'excursions_btn_color': forms.TextInput(attrs={
                'type': 'color', 
                'style': 'width: 80px; height: 40px; border: 1px solid #ccc; border-radius: 4px;'
            }),
            'excursions_btn_text_color': forms.TextInput(attrs={
                'type': 'color', 
                'style': 'width: 80px; height: 40px; border: 1px solid #ccc; border-radius: 4px;'
            }),
            'transport_bg_color': forms.TextInput(attrs={
                'type': 'color', 
                'style': 'width: 80px; height: 40px; border: 1px solid #ccc; border-radius: 4px;'
            }),
            'transport_text_color': forms.TextInput(attrs={
                'type': 'color', 
                'style': 'width: 80px; height: 40px; border: 1px solid #ccc; border-radius: 4px;'
            }),
            'transport_btn_color': forms.TextInput(attrs={
                'type': 'color', 
                'style': 'width: 80px; height: 40px; border: 1px solid #ccc; border-radius: 4px;'
            }),
            'transport_btn_text_color': forms.TextInput(attrs={
                'type': 'color', 
                'style': 'width: 80px; height: 40px; border: 1px solid #ccc; border-radius: 4px;'
            }),
            'mice_bg_color': forms.TextInput(attrs={
                'type': 'color', 
                'style': 'width: 80px; height: 40px; border: 1px solid #ccc; border-radius: 4px;'
            }),
            'mice_text_color': forms.TextInput(attrs={
                'type': 'color', 
                'style': 'width: 80px; height: 40px; border: 1px solid #ccc; border-radius: 4px;'
            }),
            'mice_btn_color': forms.TextInput(attrs={
                'type': 'color', 
                'style': 'width: 80px; height: 40px; border: 1px solid #ccc; border-radius: 4px;'
            }),
            'mice_btn_text_color': forms.TextInput(attrs={
                'type': 'color', 
                'style': 'width: 80px; height: 40px; border: 1px solid #ccc; border-radius: 4px;'
            }),
            'adventure_bg_color': forms.TextInput(attrs={
                'type': 'color', 
                'style': 'width: 80px; height: 40px; border: 1px solid #ccc; border-radius: 4px;'
            }),
            'adventure_text_color': forms.TextInput(attrs={
                'type': 'color', 
                'style': 'width: 80px; height: 40px; border: 1px solid #ccc; border-radius: 4px;'
            }),
            'adventure_btn_color': forms.TextInput(attrs={
                'type': 'color', 
                'style': 'width: 80px; height: 40px; border: 1px solid #ccc; border-radius: 4px;'
            }),
            'adventure_btn_text_color': forms.TextInput(attrs={
                'type': 'color', 
                'style': 'width: 80px; height: 40px; border: 1px solid #ccc; border-radius: 4px;'
            }),
            'hotels_bg_color': forms.TextInput(attrs={
                'type': 'color', 
                'style': 'width: 80px; height: 40px; border: 1px solid #ccc; border-radius: 4px;'
            }),
            'hotels_text_color': forms.TextInput(attrs={
                'type': 'color', 
                'style': 'width: 80px; height: 40px; border: 1px solid #ccc; border-radius: 4px;'
            }),
            'hotels_btn_color': forms.TextInput(attrs={
                'type': 'color', 
                'style': 'width: 80px; height: 40px; border: 1px solid #ccc; border-radius: 4px;'
            }),
            'hotels_btn_text_color': forms.TextInput(attrs={
                'type': 'color', 
                'style': 'width: 80px; height: 40px; border: 1px solid #ccc; border-radius: 4px;'
            }),
            'special_offers_bg_color': forms.TextInput(attrs={
                'type': 'color', 
                'style': 'width: 80px; height: 40px; border: 1px solid #ccc; border-radius: 4px;'
            }),
            'special_offers_text_color': forms.TextInput(attrs={
                'type': 'color', 
                'style': 'width: 80px; height: 40px; border: 1px solid #ccc; border-radius: 4px;'
            }),
            'special_offers_btn_color': forms.TextInput(attrs={
                'type': 'color', 
                'style': 'width: 80px; height: 40px; border: 1px solid #ccc; border-radius: 4px;'
            }),
            'special_offers_btn_text_color': forms.TextInput(attrs={
                'type': 'color', 
                'style': 'width: 80px; height: 40px; border: 1px solid #ccc; border-radius: 4px;'
            }),
        }

# Форма для модели TravelCategory с CKEditor
class TravelCategoryAdminForm(forms.ModelForm):
    class Meta:
        model = TravelCategory
        fields = '__all__'
        widgets = {
            'description': CKEditorWidget(),
        }

# Форма для модели Page с CKEditor
class PageAdminForm(forms.ModelForm):
    class Meta:
        model = Page
        fields = '__all__'
        widgets = {
            'content': CKEditorWidget(),
        }

# Админка для модели SiteAppearance
@admin.register(SiteAppearance)
class SiteAppearanceAdmin(admin.ModelAdmin):
    form = SiteAppearanceAdminForm
    list_display = ['primary_color', 'secondary_color', 'updated_at']
    readonly_fields = ['updated_at', 'logo_tag', 'favicon_tag']
    fieldsets = (
        ('Основные настройки', {
            'fields': ('logo', 'logo_tag', 'favicon', 'favicon_tag', 'background_image')
        }),
        ('Основная цветовая схема', {
            'fields': ('primary_color', 'secondary_color', 'accent_color', 'accept_color', 'text_color', 'dark_text', 'background_color', 'card_bg_color'),
        }),
        ('Блок "Регионы Азербайджана"', {
            'fields': ('regions_bg_color', 'regions_text_color', 'regions_btn_color', 'regions_btn_text_color')
        }),
        ('Блок "Туры по Азербайджану"', {
            'fields': ('tours_bg_color', 'tours_text_color', 'tours_btn_color', 'tours_btn_text_color')
        }),
        ('Блок "Экскурсии"', {
            'fields': ('excursions_bg_color', 'excursions_text_color', 'excursions_btn_color', 'excursions_btn_text_color')
        }),
        ('Блок "Транспорт"', {
            'fields': ('transport_bg_color', 'transport_text_color', 'transport_btn_color', 'transport_btn_text_color')
        }),
        ('Блок "MICE"', {
            'fields': ('mice_bg_color', 'mice_text_color', 'mice_btn_color', 'mice_btn_text_color')
        }),
        ('Блок "Приключения"', {
            'fields': ('adventure_bg_color', 'adventure_text_color', 'adventure_btn_color', 'adventure_btn_text_color')
        }),
        ('Блок "Отели"', {
            'fields': ('hotels_bg_color', 'hotels_text_color', 'hotels_btn_color', 'hotels_btn_text_color')
        }),
        ('Блок "Специальные предложения"', {
            'fields': ('special_offers_bg_color', 'special_offers_text_color', 'special_offers_btn_color', 'special_offers_btn_text_color')
        }),
    )
    
    def has_add_permission(self, request):
        # Разрешаем только одну запись
        return not SiteAppearance.objects.exists()
    
    def logo_tag(self, obj):
        if obj.logo:
            return format_html('<img src="{}" width="100" height="auto" />'.format(obj.logo.url))
        return "Логотип не установлен"
    logo_tag.short_description = 'Превью логотипа'
    
    def favicon_tag(self, obj):
        if obj.favicon:
            return format_html('<img src="{}" width="32" height="32" />'.format(obj.favicon.url))
        return "Фавикон не установлен"
    favicon_tag.short_description = 'Превью фавикона'

# Админка для модели Page с поддержкой видео
@admin.register(Page)
class PageAdmin(AdminVideoMixin, admin.ModelAdmin):
    form = PageAdminForm
    list_display = ('title', 'slug', 'order', 'is_active', 'is_home', 'created_at', 'image_tag')
    list_editable = ('order', 'is_active', 'is_home')
    list_filter = ('is_active', 'is_home', 'created_at')
    prepopulated_fields = {'slug': ('title',)}
    search_fields = ('title', 'content')
    readonly_fields = ('created_at', 'updated_at', 'image_tag')
    ordering = ('order', 'title')
    
    fieldsets = (
        (None, {
            'fields': ('title', 'slug', 'content', 'image', 'image_tag', 'video_url', 'order', 'is_active', 'is_home')
        }),
        ('SEO настройки', {
            'fields': ('meta_title', 'meta_description', 'meta_keywords', 'og_image'),
            'classes': ('collapse',)
        }),
        ('Дополнительная информация', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

# Админка для модели TravelPage с поддержкой видео
@admin.register(TravelPage)
class TravelPageAdmin(AdminVideoMixin, admin.ModelAdmin):
    list_display = ('title', 'get_category', 'is_active', 'order', 'image_tag', 'created_at')
    list_editable = ('is_active', 'order')
    list_filter = ('is_active', 'category')
    search_fields = ('title', 'content')
    prepopulated_fields = {'slug': ('title',)}
    readonly_fields = ('image_tag', 'created_at', 'updated_at')
    ordering = ('order', 'title')
    
    def get_category(self, obj):
        return obj.category.name if obj.category else 'Без категории'
    get_category.short_description = 'Категория'
    
    fieldsets = (
        (None, {
            'fields': ('title', 'slug', 'category', 'content', 'image', 'image_tag', 'video_url', 'is_active', 'order')
        }),
        ('SEO настройки', {
            'fields': ('meta_title', 'meta_description', 'meta_keywords', 'og_image'),
            'classes': ('collapse',)
        }),
        ('Дополнительная информация', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

# Админка для модели TransferService с поддержкой видео
@admin.register(TransferService)
class TransferServiceAdmin(AdminVideoMixin, admin.ModelAdmin):
    list_display = ('title', 'price', 'is_active', 'image_tag')
    list_filter = ('is_active',)
    search_fields = ('title', 'description')
    list_editable = ('price', 'is_active')
    readonly_fields = ('image_tag',)
    
    fieldsets = (
        (None, {
            'fields': ('title', 'description', 'price', 'image', 'image_tag', 'video_url', 'is_active')
        }),
        ('SEO настройки', {
            'fields': ('meta_title', 'meta_description', 'meta_keywords', 'og_image'),
            'classes': ('collapse',)
        }),
        ('Дополнительная информация', {
            'fields': ('created_at',),
            'classes': ('collapse',)
        }),
    )

# Админка для модели Review
@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('author_name', 'page', 'rating', 'created_at', 'is_active')
    list_filter = ('is_active', 'rating', 'created_at')
    search_fields = ('author_name', 'comment')
    readonly_fields = ('created_at',)
    list_editable = ('is_active',)

# Админка для модели SiteSettings
@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    def has_add_permission(self, request):
        # Разрешаем создание только одной записи
        return not SiteSettings.objects.exists()
    
    fieldsets = (
        ('Основная информация', {
            'fields': ('company_name', 'about_text')
        }),
        ('Контакты', {
            'fields': ('phone', 'email', 'address', 'working_hours')
        }),
        ('Социальные сети', {
            'fields': ('facebook_url', 'instagram_url', 'twitter_url', 'youtube_url'),
            'classes': ('collapse',)
        }),
        ('Мета-информация', {
            'fields': ('default_meta_description', 'default_meta_keywords'),
            'classes': ('collapse',)
        }),
    )

# Админка для модели MiceService с поддержкой видео
@admin.register(MiceService)
class MiceServiceAdmin(AdminVideoMixin, admin.ModelAdmin):
    list_display = ('title', 'is_active', 'image_tag')
    list_filter = ('is_active',)
    search_fields = ('title', 'description')
    list_editable = ('is_active',)
    readonly_fields = ('image_tag',)
    
    fieldsets = (
        (None, {
            'fields': ('title', 'description', 'image', 'image_tag', 'video_url', 'is_active')
        }),
        ('SEO настройки', {
            'fields': ('meta_title', 'meta_description', 'meta_keywords', 'og_image'),
            'classes': ('collapse',)
        }),
        ('Дополнительная информация', {
            'fields': ('created_at',),
            'classes': ('collapse',)
        }),
    )

# Админка для модели ContactRequest
@admin.register(ContactRequest)
class ContactRequestAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'subject', 'created_at', 'is_processed')
    list_filter = ('is_processed', 'created_at')
    search_fields = ('name', 'email', 'subject', 'message')
    readonly_fields = ('name', 'email', 'phone', 'subject', 'message', 'created_at')
    list_editable = ('is_processed',)
    
    fieldsets = (
        ('Информация о заявке', {
            'fields': ('name', 'email', 'phone', 'subject', 'message', 'created_at')
        }),
        ('Обработка заявки', {
            'fields': ('is_processed',)
        }),
    )
    
    def has_add_permission(self, request):
        # Запрещаем создание записей вручную
        return False

# Inline для модели HomePageSlide
class HomePageSlideInline(admin.TabularInline):
    model = HomePageSlide
    extra = 1
    fields = ('title', 'description', 'image', 'image_tag', 'button_1_text', 'button_1_url', 'button_2_text', 'button_2_url', 'is_active', 'order')
    readonly_fields = ('image_tag',)

# Админка для модели HomePageBlockImage
@admin.register(HomePageBlockImage)
class HomePageBlockImageAdmin(admin.ModelAdmin):
    list_display = ('block_type', 'image_tag', 'is_active')
    list_editable = ('is_active',)
    readonly_fields = ('image_tag',)
    
    def image_tag(self, obj):
        if obj.image:
            return format_html('<img src="{}" width="100" height="100" style="object-fit: cover;" />'.format(obj.image.url))
        return "Нет изображения"
    
    image_tag.short_description = 'Превью'

# Админка для модели HomePageBlock
@admin.register(HomePageBlock)
class HomePageBlockAdmin(admin.ModelAdmin):
    list_display = ('block_type', 'title', 'button_text', 'is_active')
    list_editable = ('is_active',)
    
    def has_add_permission(self, request):
        # Ограничиваем количество записей до одной на каждый тип блока
        return HomePageBlock.objects.count() < len(HomePageBlock.BLOCK_CHOICES)

# Админка для модели HomePageSettings
@admin.register(HomePageSettings)
class HomePageSettingsAdmin(admin.ModelAdmin):
    def has_add_permission(self, request):
        # Разрешаем создание только одной записи
        return not HomePageSettings.objects.exists()

    def has_delete_permission(self, request, obj=None):
        # Запрещаем удаление записи
        return False
    
    inlines = [HomePageSlideInline]
    
    fieldsets = (
        ('Управление блоками главной страницы', {
            'fields': (
                'show_regions_block', 
                'show_tours_block', 
                'show_excursions_block', 
                'show_transport_block', 
                'show_mice_block', 
                'show_special_block',
                'show_hotels_block',
                'show_adventure_block',
                'show_advantages_block',
                'show_events_block',
                'show_gastronomy_block',
                'show_culture_block',
                'show_wellness_block',
            )
        }),
    )

# Админка для модели TravelCategory с поддержкой видео
@admin.register(TravelCategory)
class TravelCategoryAdmin(AdminVideoMixin, admin.ModelAdmin):
    form = TravelCategoryAdminForm
    list_display = ('name', 'slug', 'is_active', 'order', 'image_tag')
    list_editable = ('is_active', 'order')
    list_filter = ('is_active',)
    search_fields = ('name', 'description')
    prepopulated_fields = {'slug': ('name',)}
    readonly_fields = ('image_tag',)
    ordering = ('order', 'name')
    
    fieldsets = (
        (None, {
            'fields': ('name', 'slug', 'description', 'image', 'image_tag', 'video_url', 'is_active', 'order')
        }),
        ('SEO настройки', {
            'fields': ('meta_title', 'meta_description', 'meta_keywords', 'og_image'),
            'classes': ('collapse',)
        }),
    )