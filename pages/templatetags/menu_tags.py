# Файл: my_travel_site/main/templatetags/menu_tags.py

from django import template
from django.db import DatabaseError
from ..models import TravelCategory, Page

register = template.Library()

@register.simple_tag
def get_travel_categories():
    try:
        # Пытаемся отсортировать по полю order
        return TravelCategory.objects.filter(is_active=True).order_by('order', 'name')
    except DatabaseError as e:
        # Если поле order не существует, сортируем только по имени
        if 'no such column' in str(e).lower() and 'order' in str(e).lower():
            return TravelCategory.objects.filter(is_active=True).order_by('name')
        # Для других ошибок базы данных
        return TravelCategory.objects.filter(is_active=True)
    except Exception:
        # Для всех других исключений
        return TravelCategory.objects.filter(is_active=True)

@register.simple_tag
def get_menu_pages():
    try:
        # Пытаемся отсортировать по полю order
        return Page.objects.filter(
            is_active=True, 
            slug__in=['about', 'transfers', 'excursions', 'mice', 'contacts']
        ).order_by('order', 'title')
    except DatabaseError as e:
        # Если поле order не существует, сортируем только по заголовку
        if 'no such column' in str(e).lower() and 'order' in str(e).lower():
            return Page.objects.filter(
                is_active=True, 
                slug__in=['about', 'transfers', 'excursions', 'mice', 'contacts']
            ).order_by('title')
        # Для других ошибок базы данных
        return Page.objects.filter(
            is_active=True, 
            slug__in=['about', 'transfers', 'excursions', 'mice', 'contacts']
        )
    except Exception:
        # Для всех других исключений
        return Page.objects.filter(
            is_active=True, 
            slug__in=['about', 'transfers', 'excursions', 'mice', 'contacts']
        )