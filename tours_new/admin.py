# tours_new/admin.py

from django.contrib import admin
from django import forms
from django.db import models
from .models import TourCategory, Country, Region, City, Tour, TourImage, Excursion, ExcursionImage, ExcursionBooking
from ckeditor.widgets import CKEditorWidget  # Заменяем TinyMCE на CKEditor
from embed_video.admin import AdminVideoMixin

# Базовый класс для админок с CKEditor
class CKEditorAdmin(admin.ModelAdmin):
    formfield_overrides = {
        models.TextField: {'widget': CKEditorWidget()},
    }

class TourImageInline(admin.TabularInline):
    model = TourImage
    extra = 1
    fields = ['image', 'caption', 'order', 'image_tag']
    readonly_fields = ['image_tag']
    ordering = ['order']
    
    def image_tag(self, obj):
        if obj.image:
            from django.utils.html import format_html
            return format_html('<img src="{}" width="100" height="100" style="object-fit: cover;" />'.format(obj.image.url))
        return "Нет изображения"
    
    image_tag.short_description = 'Превью'

class ExcursionImageInline(admin.TabularInline):
    model = ExcursionImage
    extra = 1
    fields = ['image', 'caption', 'order', 'image_tag']
    readonly_fields = ['image_tag']
    ordering = ['order']
    
    def image_tag(self, obj):
        if obj.image:
            from django.utils.html import format_html
            return format_html('<img src="{}" width="100" height="100" style="object-fit: cover;" />'.format(obj.image.url))
        return "Нет изображения"
    
    image_tag.short_description = 'Превью'

@admin.register(TourCategory)
class TourCategoryAdmin(CKEditorAdmin):
    list_display = ['name', 'slug', 'order', 'is_active', 'image_tag']
    list_editable = ['order', 'is_active']
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ['name']
    list_filter = ['is_active']
    ordering = ['order', 'name']
    readonly_fields = ['image_tag']
    
    def image_tag(self, obj):
        if obj.image:
            from django.utils.html import format_html
            return format_html('<img src="{}" width="100" height="100" style="object-fit: cover;" />'.format(obj.image.url))
        return "Нет изображения"
    
    image_tag.short_description = 'Превью'
    
    fieldsets = (
        ('Основная информация', {
            'fields': ('name', 'slug', 'description', 'image', 'image_tag')
        }),
        ('Статус', {
            'fields': ('order', 'is_active')
        }),
    )

@admin.register(Country)
class CountryAdmin(AdminVideoMixin, CKEditorAdmin):
    list_display = ['name', 'slug', 'order', 'is_active', 'image_tag']
    list_editable = ['order', 'is_active']
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ['name']
    list_filter = ['is_active']
    ordering = ['order', 'name']
    readonly_fields = ['image_tag']
    
    def image_tag(self, obj):
        if obj.image:
            from django.utils.html import format_html
            return format_html('<img src="{}" width="100" height="100" style="object-fit: cover;" />'.format(obj.image.url))
        return "Нет изображения"
    
    image_tag.short_description = 'Превью'
    
    fieldsets = (
        ('Основная информация', {
            'fields': ('name', 'slug', 'description', 'image', 'image_tag', 'video_url')
        }),
        ('Дополнительная информация', {
            'fields': ('general_info', 'geography', 'climate', 'history'),
            'classes': ('collapse',)
        }),
        ('Статус', {
            'fields': ('order', 'is_active')
        }),
    )

@admin.register(Region)
class RegionAdmin(CKEditorAdmin):
    list_display = ['name', 'country', 'order', 'is_active', 'image_tag']
    list_editable = ['order', 'is_active']
    list_filter = ['country', 'is_active']
    search_fields = ['name', 'country__name']
    prepopulated_fields = {'slug': ('name',)}
    ordering = ['country', 'order', 'name']
    readonly_fields = ['image_tag']
    
    def image_tag(self, obj):
        if obj.image:
            from django.utils.html import format_html
            return format_html('<img src="{}" width="100" height="100" style="object-fit: cover;" />'.format(obj.image.url))
        return "Нет изображения"
    
    image_tag.short_description = 'Превью'
    
    fieldsets = (
        ('Основная информация', {
            'fields': ('country', 'name', 'slug', 'description', 'image', 'image_tag')
        }),
        ('Управление отображением меню', {
            'fields': ('show_historical', 'show_nature', 'show_museums', 'show_excursions', 'show_tours'),
            'classes': ('collapse',)
        }),
        ('Информация о регионе', {
            'fields': ('general_info', 'historical_sites', 'nature', 'museums', 'excursions_info'),
            'classes': ('collapse',)
        }),
        ('Настройки отображения', {
            'fields': ('order', 'is_active')
        }),
    )

@admin.register(City)
class CityAdmin(CKEditorAdmin):
    list_display = ['name', 'region', 'order', 'is_active', 'image_tag']
    list_editable = ['order', 'is_active']
    list_filter = ['region__country', 'region', 'is_active']
    search_fields = ['name', 'region__name']
    prepopulated_fields = {'slug': ('name',)}
    ordering = ['region', 'order', 'name']
    readonly_fields = ['image_tag']
    
    def image_tag(self, obj):
        if obj.image:
            from django.utils.html import format_html
            return format_html('<img src="{}" width="100" height="100" style="object-fit: cover;" />'.format(obj.image.url))
        return "Нет изображения"
    
    image_tag.short_description = 'Превью'
    
    fieldsets = (
        ('Основная информация', {
            'fields': ('region', 'name', 'slug', 'image', 'image_tag')
        }),
        ('Управление отображением меню', {
            'fields': ('show_historical', 'show_nature', 'show_museums', 'show_excursions', 'show_tours'),
            'classes': ('collapse',)
        }),
        ('Информация о городе', {
            'fields': ('general_info', 'historical_sites', 'nature', 'museums', 'excursions_info'),
            'classes': ('collapse',)
        }),
        ('Статус', {
            'fields': ('order', 'is_active')
        }),
    )

@admin.register(Tour)
class TourAdmin(CKEditorAdmin):
    list_display = ['title', 'price', 'currency', 'duration_days', 'duration_hours', 'category', 'country', 'order', 'is_active', 'created_at', 'image_tag']
    list_filter = ['category', 'country', 'is_active', 'currency']
    list_editable = ['price', 'currency', 'duration_days', 'duration_hours', 'order', 'is_active']
    search_fields = ['title', 'short_description']
    prepopulated_fields = {'slug': ('title',)}
    readonly_fields = ['created_at', 'updated_at', 'image_tag']
    inlines = [TourImageInline]
    ordering = ['order', '-created_at']
    
    def image_tag(self, obj):
        if obj.main_image:
            from django.utils.html import format_html
            return format_html('<img src="{}" width="100" height="100" style="object-fit: cover;" />'.format(obj.main_image.url))
        return "Нет изображения"
    
    image_tag.short_description = 'Превью'
    
    fieldsets = (
        ('Основная информация', {
            'fields': ('title', 'slug', 'short_description', 'full_description')
        }),
        ('Цена и продолжительность', {
            'fields': ('price', 'currency', 'duration_days', 'duration_hours')
        }),
        ('Локация', {
            'fields': ('category', 'country', 'region', 'city')
        }),
        ('Что включено/не включено', {
            'fields': ('includes', 'excludes'),
            'description': 'Используйте редактор для форматирования списка включенных и исключенных услуг'
        }),
        ('Изображения', {
            'fields': ('main_image', 'image_tag')
        }),
        ('Статус и даты', {
            'fields': ('order', 'is_active', 'created_at', 'updated_at')
        }),
    )

@admin.register(Excursion)
class ExcursionAdmin(CKEditorAdmin):
    list_display = ['title', 'price', 'currency', 'duration_hours', 'country', 'display_order', 'is_active', 'created_at', 'image_tag']
    list_filter = ['country', 'is_active', 'currency']
    list_editable = ['price', 'currency', 'duration_hours', 'display_order', 'is_active']
    search_fields = ['title', 'short_description']
    prepopulated_fields = {'slug': ('title',)}
    readonly_fields = ['created_at', 'updated_at', 'image_tag']
    inlines = [ExcursionImageInline]
    ordering = ['display_order', '-created_at']
    
    def image_tag(self, obj):
        if obj.main_image:
            from django.utils.html import format_html
            return format_html('<img src="{}" width="100" height="100" style="object-fit: cover;" />'.format(obj.main_image.url))
        return "Нет изображения"
    
    image_tag.short_description = 'Превью'
    
    fieldsets = (
        ('Основная информация', {
            'fields': ('title', 'slug', 'short_description', 'full_description')
        }),
        ('Цена и продолжительность', {
            'fields': ('price', 'currency', 'duration_hours')
        }),
        ('Локация', {
            'fields': ('country', 'region', 'city')
        }),
        ('Что включено/не включено', {
            'fields': ('includes', 'excludes'),
            'description': 'Используйте редактор для форматирования списка включенных и исключенных услуг'
        }),
        ('Изображения', {
            'fields': ('main_image', 'image_tag')
        }),
        ('Статус и даты', {
            'fields': ('display_order', 'is_active', 'created_at', 'updated_at')
        }),
    )

@admin.register(TourImage)
class TourImageAdmin(admin.ModelAdmin):
    list_display = ['tour', 'caption', 'order', 'image_tag']
    list_editable = ['order']
    list_filter = ['tour']
    search_fields = ['tour__title', 'caption']
    ordering = ['tour', 'order']
    readonly_fields = ['image_tag']
    
    def image_tag(self, obj):
        if obj.image:
            from django.utils.html import format_html
            return format_html('<img src="{}" width="100" height="100" style="object-fit: cover;" />'.format(obj.image.url))
        return "Нет изображения"
    
    image_tag.short_description = 'Превью'

@admin.register(ExcursionImage)
class ExcursionImageAdmin(admin.ModelAdmin):
    list_display = ['excursion', 'caption', 'order', 'image_tag']
    list_editable = ['order']
    list_filter = ['excursion']
    search_fields = ['excursion__title', 'caption']
    ordering = ['excursion', 'order']
    readonly_fields = ['image_tag']
    
    def image_tag(self, obj):
        if obj.image:
            from django.utils.html import format_html
            return format_html('<img src="{}" width="100" height="100" style="object-fit: cover;" />'.format(obj.image.url))
        return "Нет изображения"
    
    image_tag.short_description = 'Превью'

@admin.register(ExcursionBooking)
class ExcursionBookingAdmin(admin.ModelAdmin):
    list_display = ['excursion', 'date', 'name', 'phone', 'status', 'created_at']
    list_filter = ['status', 'date', 'excursion']
    search_fields = ['name', 'phone', 'email', 'excursion__title']
    readonly_fields = ['created_at', 'updated_at']
    list_editable = ['status']
    date_hierarchy = 'created_at'
    
    fieldsets = (
        ('Основная информация', {
            'fields': ('excursion', 'date', 'participants', 'status')
        }),
        ('Контактная информация', {
            'fields': ('name', 'phone', 'email')
        }),
        ('Дополнительная информация', {
            'fields': ('comments', 'created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )