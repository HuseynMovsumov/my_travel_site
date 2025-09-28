from django.shortcuts import render, get_object_or_404, redirect
from django.http import JsonResponse
from django.core.mail import send_mail
from django.conf import settings
from django.template.loader import render_to_string
from django.utils import timezone
from django.db.models import Q
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
import json
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST
import os
from django.core.files.storage import default_storage

# Импортируем модели из tours_new
from tours_new.models import Excursion, Country, Region, City

from .models import (
    SiteSettings, HomePageSettings, HomePageSlide, HomePageBlock, 
    HomePageBlockImage, Page, TransferService, Review, MiceService, 
    ContactRequest, TravelCategory, TravelPage, SiteAppearance  # Добавлен SiteAppearance
)

def get_common_context():
    """Функция для получения общих данных для всех страниц"""
    return {
        'site_settings': SiteSettings.objects.first(),
        'site_appearance': SiteAppearance.objects.first()  # Добавлен site_appearance
    }

def home_page_view(request):
    common_context = get_common_context()
    homepage_settings = HomePageSettings.objects.first()
    slides = HomePageSlide.objects.filter(is_active=True).order_by('order')
    blocks = HomePageBlock.objects.filter(is_active=True)
    block_images = HomePageBlockImage.objects.filter(is_active=True)
    
    # Создаем словарь для быстрого доступа к изображениям по типу блока
    block_images_dict = {img.block_type: img for img in block_images}
    
    # Добавляем изображения к каждому блоку
    for block in blocks:
        block.image_obj = block_images_dict.get(block.block_type)
    
    context = {
        **common_context,
        'homepage_settings': homepage_settings,
        'slides': slides,
        'blocks': blocks,
    }
    return render(request, 'pages/home.html', context)

def about_page_view(request):
    common_context = get_common_context()
    page = get_object_or_404(Page, slug='about', is_active=True)
    
    context = {
        **common_context,
        'page': page,
    }
    return render(request, 'pages/page.html', context)

def transfers_page_view(request):
    common_context = get_common_context()
    page = get_object_or_404(Page, slug='transfers', is_active=True)
    services = TransferService.objects.filter(is_active=True)
    
    context = {
        **common_context,
        'page': page,
        'services': services,
    }
    return render(request, 'pages/transfers.html', context)

def excursions_page_view(request):
    common_context = get_common_context()
    page = get_object_or_404(Page, slug='excursions', is_active=True)
    
    # Получаем экскурсии из tours_new
    excursions_list = Excursion.objects.filter(is_active=True).order_by('display_order')
    
    # Если нет экскурсий, показываем информационное сообщение
    if not excursions_list.exists():
        context = {
            **common_context,
            'page': page,
            'excursions': [],
            'countries': Country.objects.filter(is_active=True),
            'is_paginated': False,
            'page_obj': None,
            'no_excursions_message': 'Экскурсии временно отсутствуют. Пожалуйста, проверьте позже или свяжитесь с нами для получения информации о доступных экскурсиях.'
        }
        return render(request, 'tours_new/excursion_list.html', context)
    
    # Фильтрация по поисковому запросу
    query = request.GET.get('q')
    if query:
        excursions_list = excursions_list.filter(
            Q(title__icontains=query) |
            Q(short_description__icontains=query) |
            Q(full_description__icontains=query)
        )
    
    # Фильтрация по стране
    country_id = request.GET.get('country')
    if country_id:
        excursions_list = excursions_list.filter(country_id=country_id)
    
    # Фильтрация по продолжительности
    duration_filter = request.GET.get('duration')
    if duration_filter:
        if duration_filter == '1-3':
            excursions_list = excursions_list.filter(duration_hours__range=(1, 3))
        elif duration_filter == '3-6':
            excursions_list = excursions_list.filter(duration_hours__range=(3, 6))
        elif duration_filter == '6+':
            excursions_list = excursions_list.filter(duration_hours__gte=6)
    
    # Получаем список стран для фильтра
    countries = Country.objects.filter(is_active=True)
    
    # Пагинация
    paginator = Paginator(excursions_list, 9)
    page_number = request.GET.get('page')
    try:
        excursions = paginator.page(page_number)
    except PageNotAnInteger:
        excursions = paginator.page(1)
    except EmptyPage:
        excursions = paginator.page(paginator.num_pages)
    
    context = {
        **common_context,
        'page': page,
        'excursions': excursions,
        'countries': countries,
        'is_paginated': excursions.has_other_pages(),
        'page_obj': excursions,
        'no_excursions_message': None
    }
    
    # Используем шаблон из tours_new
    return render(request, 'tours_new/excursion_list.html', context)

def excursion_detail_view(request, slug):
    common_context = get_common_context()
    
    # Используем модель Excursion из tours_new
    excursion = get_object_or_404(
        Excursion.objects.prefetch_related('images'),
        slug=slug,
        is_active=True
    )
    
    # Получаем похожие экскурсии
    related_excursions = Excursion.objects.filter(
        is_active=True
    ).exclude(id=excursion.id).filter(
        Q(country=excursion.country) | Q(region=excursion.region)
    )[:4]
    
    context = {
        **common_context,
        'excursion': excursion,
        'related_excursions': related_excursions
    }
    
    # Используем шаблон из tours_new
    return render(request, 'tours_new/excursion_detail.html', context)

def excursion_booking(request, slug):
    if request.method == 'POST':
        # Обработка бронирования экскурсии
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        date = request.POST.get('date')
        participants = request.POST.get('participants')
        message = request.POST.get('message')
        
        # Создание заявки
        ContactRequest.objects.create(
            name=name,
            email=email,
            phone=phone,
            subject=f'Бронирование экскурсии: {slug}',
            message=f'Дата: {date}\nУчастники: {participants}\nСообщение: {message}'
        )
        
        # Отправка email (опционально)
        try:
            send_mail(
                f'Новое бронирование экскурсии: {slug}',
                f'Имя: {name}\nEmail: {email}\nТелефон: {phone}\nДата: {date}\nУчастники: {participants}\nСообщение: {message}',
                settings.DEFAULT_FROM_EMAIL,
                [settings.ADMIN_EMAIL],
                fail_silently=True,
            )
        except:
            pass
        
        return JsonResponse({'success': True, 'message': 'Ваша заявка успешно отправлена!'})
    
    return JsonResponse({'success': False, 'message': 'Неверный метод запроса'})

def mice_page_view(request):
    common_context = get_common_context()
    page = get_object_or_404(Page, slug='mice', is_active=True)
    services = MiceService.objects.filter(is_active=True)
    
    context = {
        **common_context,
        'page': page,
        'services': services,
    }
    return render(request, 'pages/mice.html', context)

def contacts_page_view(request):
    common_context = get_common_context()
    page = get_object_or_404(Page, slug='contacts', is_active=True)
    
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        subject = request.POST.get('subject')
        message = request.POST.get('message')
        
        # Создание заявки
        ContactRequest.objects.create(
            name=name,
            email=email,
            phone=phone,
            subject=subject,
            message=message
        )
        
        # Отправка email (опционально)
        try:
            send_mail(
                f'Новая контактная заявка: {subject}',
                f'Имя: {name}\nEmail: {email}\nТелефон: {phone}\nСообщение: {message}',
                settings.DEFAULT_FROM_EMAIL,
                [settings.ADMIN_EMAIL],
                fail_silently=True,
            )
        except:
            pass
        
        return JsonResponse({'success': True, 'message': 'Ваше сообщение успешно отправлено!'})
    
    context = {
        **common_context,
        'page': page,
    }
    return render(request, 'pages/contacts.html', context)

def page_detail_view(request, slug):
    common_context = get_common_context()
    page = get_object_or_404(Page, slug=slug, is_active=True)
    
    if request.method == 'POST' and 'review' in request.POST:
        # Обработка отзывов
        author_name = request.POST.get('author_name')
        author_email = request.POST.get('author_email')
        rating = request.POST.get('rating')
        comment = request.POST.get('comment')
        
        Review.objects.create(
            page=page,
            author_name=author_name,
            author_email=author_email,
            rating=rating,
            comment=comment
        )
        
        return JsonResponse({'success': True, 'message': 'Ваш отзыв успешно отправлен!'})
    
    reviews = page.reviews.filter(is_active=True).order_by('-created_at')
    
    context = {
        **common_context,
        'page': page,
        'reviews': reviews,
    }
    return render(request, 'pages/page.html', context)

# Представления для раздела "Путешествия"
def travel_categories_view(request):
    common_context = get_common_context()
    categories = TravelCategory.objects.filter(is_active=True).order_by('order')
    
    context = {
        **common_context,
        'categories': categories,
    }
    return render(request, 'travel/categories.html', context)

def travel_category_view(request, category_slug):
    common_context = get_common_context()
    category = get_object_or_404(TravelCategory, slug=category_slug, is_active=True)
    pages = TravelPage.objects.filter(category=category, is_active=True).order_by('order')  # Добавлена сортировка по полю order
    
    context = {
        **common_context,
        'category': category,
        'pages': pages,
    }
    return render(request, 'travel/category.html', context)

def travel_page_view(request, category_slug, page_slug):
    common_context = get_common_context()
    page = get_object_or_404(
        TravelPage, 
        slug=page_slug, 
        category__slug=category_slug,
        is_active=True
    )
    
    context = {
        **common_context,
        'page': page,
    }
    return render(request, 'travel/page.html', context)

def countries_list_view(request):
    common_context = get_common_context()
    # Получаем список стран из tours_new
    countries = Country.objects.filter(is_active=True)
    
    context = {
        **common_context,
        'countries': countries,
    }
    return render(request, 'countries/list.html', context)

# Новое представление для обработки изменения порядка страниц
@csrf_exempt
@require_POST
def update_travel_page_order(request):
    if not request.user.is_authenticated or not request.user.is_staff:
        return JsonResponse({'success': False, 'message': 'Недостаточно прав'})
    
    try:
        data = json.loads(request.body)
        order_data = data.get('order', [])
        
        for item in order_data:
            page = TravelPage.objects.get(id=item['id'])
            page.order = item['order']
            page.save()
            
        return JsonResponse({'success': True})
    except Exception as e:
        return JsonResponse({'success': False, 'message': str(e)})

# Функции для загрузки изображений и медиафайлов
@csrf_exempt
@require_POST
def upload_image(request):
    if not request.user.is_authenticated or not request.user.is_staff:
        return JsonResponse({'error': 'Permission denied'}, status=403)

    file = request.FILES.get('file')
    if not file:
        return JsonResponse({'error': 'No file provided'}, status=400)

    # Проверяем тип файла
    allowed_image_types = ['image/jpeg', 'image/png', 'image/gif', 'image/svg+xml', 'image/webp']
    if file.content_type not in allowed_image_types:
        return JsonResponse({'error': 'Invalid file type'}, status=400)

    # Генерируем путь для сохранения - упрощенная структура
    directory = os.path.join('uploads', 'images')
    
    # Создаем директорию, если она не существует
    full_directory = os.path.join(settings.MEDIA_ROOT, directory)
    os.makedirs(full_directory, exist_ok=True)
    
    # Получаем безопасное имя файла
    file_name = default_storage.get_valid_name(file.name)
    path = os.path.join(directory, file_name)
    
    # Получаем уникальное имя для пути
    actual_path = default_storage.get_available_name(path)
    saved_path = default_storage.save(actual_path, file)
    
    # Получаем URL
    url = default_storage.url(saved_path)
    
    return JsonResponse({'location': url})

@csrf_exempt
@require_POST
def upload_media(request):
    if not request.user.is_authenticated or not request.user.is_staff:
        return JsonResponse({'error': 'Permission denied'}, status=403)

    file = request.FILES.get('file')
    if not file:
        return JsonResponse({'error': 'No file provided'}, status=400)

    # Проверяем тип файла
    allowed_media_types = ['video/mp4', 'video/webm', 'video/ogg', 'audio/mpeg', 'audio/ogg', 'audio/wav']
    if file.content_type not in allowed_media_types:
        return JsonResponse({'error': 'Invalid file type'}, status=400)

    # Генерируем путь для сохранения - упрощенная структура
    directory = os.path.join('uploads', 'media')
    
    # Создаем директорию, если она не существует
    full_directory = os.path.join(settings.MEDIA_ROOT, directory)
    os.makedirs(full_directory, exist_ok=True)
    
    # Получаем безопасное имя файла
    file_name = default_storage.get_valid_name(file.name)
    path = os.path.join(directory, file_name)
    
    # Получаем уникальное имя для пути
    actual_path = default_storage.get_available_name(path)
    saved_path = default_storage.save(actual_path, file)
    
    # Получаем URL
    url = default_storage.url(saved_path)
    
    return JsonResponse({'location': url})