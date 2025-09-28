from django.shortcuts import render, get_object_or_404, redirect
from django.db.models import Q
from django.contrib import messages
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from django.views.generic import ListView, DetailView
from django.utils import timezone
from django.utils.safestring import mark_safe
from django.http import Http404, JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST
from django.core.mail import send_mail
from django.conf import settings
from django.template.loader import render_to_string
from .models import Tour, TourCategory, Country, Region, City, Excursion, ExcursionImage, Booking, ExcursionBooking
from .forms import TourBookingForm, ExcursionBookingForm

# SEO миксины
class SEOMixin:
    """Базовый миксин для SEO-оптимизации"""
    meta_title = None
    meta_description = None
    meta_keywords = None
    og_image = None
    
    def get_meta_title(self):
        if hasattr(self, 'object'):
            return getattr(self.object, 'meta_title', None) or getattr(self.object, 'title', '') or getattr(self.object, 'name', '')
        return self.meta_title or "Туры и путешествия"
    
    def get_meta_description(self):
        if hasattr(self, 'object'):
            return getattr(self.object, 'meta_description', None) or getattr(self.object, 'short_description', '') or getattr(self.object, 'description', '')
        return self.meta_description or "Лучшие туры и путешествия по всему миру"
    
    def get_meta_keywords(self):
        if hasattr(self, 'object'):
            return getattr(self.object, 'meta_keywords', None) or ''
        return self.meta_keywords or 'туры, путешествия, отдых, экскурсии'
    
    def get_og_image(self):
        if hasattr(self, 'object') and hasattr(self.object, 'image'):
            if self.object.image:
                return self.request.build_absolute_uri(self.object.image.url)
        return self.og_image
    
    def get_canonical_url(self):
        return self.request.build_absolute_uri(self.request.path)
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.update({
            'meta_title': self.get_meta_title(),
            'meta_description': self.get_meta_description(),
            'meta_keywords': self.get_meta_keywords(),
            'og_image': self.get_og_image(),
            'canonical_url': self.get_canonical_url(),
        })
        return context

class SchemaOrgMixin:
    """Миксин для структурированных данных Schema.org"""
    def get_schema_data(self):
        schema = {
            "@context": "https://schema.org",
            "@type": "WebSite",
            "name": "Туры и путешествия",
            "url": self.request.build_absolute_uri('/'),
        }
        
        if hasattr(self, 'object'):
            schema.update({
                "@type": "TouristAttraction",
                "name": getattr(self.object, 'title', getattr(self.object, 'name', '')),
                "description": getattr(self.object, 'short_description', getattr(self.object, 'description', '')),
            })
            
            if hasattr(self.object, 'image') and self.object.image:
                schema["image"] = self.request.build_absolute_uri(self.object.image.url)
        
        return schema
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['schema_data'] = mark_safe(str(self.get_schema_data()).replace("'", '"'))
        return context

# Базовые классы для оптимизации
class ActiveObjectMixin:
    """Миксин для фильтрации активных объектов"""
    def get_queryset(self):
        return super().get_queryset().filter(is_active=True)

class BaseListView(ActiveObjectMixin, ListView):
    """Базовый класс для списковых представлений"""
    paginate_by = 12
    context_object_name = 'objects'

class BaseDetailView(ActiveObjectMixin, DetailView):
    """Базовый класс для детальных представлений"""
    context_object_name = 'object'

# SEO-оптимизированные базовые классы
class SEOListView(SEOMixin, SchemaOrgMixin, BaseListView):
    pass

class SEODetailView(SEOMixin, SchemaOrgMixin, BaseDetailView):
    pass

# Представления для туров
class TourListView(SEOListView):
    model = Tour
    template_name = 'tours_new/tour_list.html'
    context_object_name = 'tours'
    
    def get_meta_title(self):
        return "Туры и путешествия - лучшие предложения"
    
    def get_meta_description(self):
        return "Подборка лучших туров и путешествий по всему миру. Выгодные цены, качественный сервис."
    
    def get_queryset(self):
        queryset = super().get_queryset()
        
        # Фильтрация по поисковому запросу
        query = self.request.GET.get('q')
        if query:
            queryset = queryset.filter(
                Q(title__icontains=query) |
                Q(short_description__icontains=query) |
                Q(full_description__icontains=query)
            )
        
        # Фильтрация по категории
        category_id = self.request.GET.get('category')
        if category_id:
            queryset = queryset.filter(category_id=category_id)
        
        # Фильтрация по стране
        country_id = self.request.GET.get('country')
        if country_id:
            queryset = queryset.filter(country_id=country_id)
        
        # Фильтрация по цене
        price_min = self.request.GET.get('price_min')
        price_max = self.request.GET.get('price_max')
        if price_min:
            queryset = queryset.filter(price__gte=price_min)
        if price_max:
            queryset = queryset.filter(price__lte=price_max)
        
        # Сортировка
        sort_by = self.request.GET.get('sort_by', 'created_at')
        if sort_by == 'price_asc':
            queryset = queryset.order_by('price')
        elif sort_by == 'price_desc':
            queryset = queryset.order_by('-price')
        elif sort_by == 'title':
            queryset = queryset.order_by('title')
        else:
            queryset = queryset.order_by('-created_at')
        
        return queryset
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categories'] = TourCategory.objects.filter(is_active=True)
        context['countries'] = Country.objects.filter(is_active=True)
        return context

class TourDetailView(SEODetailView):
    model = Tour
    template_name = 'tours_new/tour_detail.html'
    pk_url_kwarg = 'tour_id'
    context_object_name = 'tour'
    
    def get_meta_title(self):
        return f"{self.object.title} - Тур по выгодной цене"
    
    def get_meta_description(self):
        return f"Забронируйте тур {self.object.title} по выгодной цене. {self.object.short_description}"
    
    def get_schema_data(self):
        schema = super().get_schema_data()
        schema.update({
            "@type": "TouristTrip",
            "name": self.object.title,
            "description": self.object.short_description,
            "offers": {
                "@type": "Offer",
                "priceCurrency": self.object.currency if hasattr(self.object, 'currency') else "RUB",
                "price": str(self.object.price) if hasattr(self.object, 'price') else "",
                "availability": "https://schema.org/InStock" if self.object.is_active else "https://schema.org/OutOfStock"
            }
        })
        return schema
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        tour = self.object
        
        # Получаем похожие туры
        context['related_tours'] = Tour.objects.filter(
            is_active=True
        ).exclude(id=tour.id).filter(
            Q(category=tour.category) | Q(country=tour.country)
        )[:4]
        
        # Добавляем форму бронирования
        context['booking_form'] = TourBookingForm(initial={'tour': tour.id})
        
        return context

# Представления для стран
class CountryListView(SEOListView):
    model = Country
    template_name = 'tours_new/country_list.html'  # Изменено на правильный шаблон
    context_object_name = 'countries'  # Добавлено правильное имя контекста
    
    def get_meta_title(self):
        return "Страны для путешествий - лучшие направления"
    
    def get_meta_description(self):
        return "Подборка стран для вашего следующего путешествия. Откройте для себя новые направления."
    
    def get_queryset(self):
        # Возвращаем только активные страны
        return Country.objects.filter(is_active=True)

class CountryDetailView(SEODetailView):
    model = Country
    template_name = 'tours_new/country_detail.html'
    slug_url_kwarg = 'slug'
    context_object_name = 'country'
    
    def get_queryset(self):
        # Убедимся, что мы фильтруем по is_active
        return Country.objects.filter(is_active=True)
    
    def get_object(self, queryset=None):
        # Получаем slug из URL
        slug = self.kwargs.get(self.slug_url_kwarg)
        if not slug:
            raise Http404("Страна не найдена")
        
        # Ищем страну по slug и is_active=True
        country = get_object_or_404(Country, slug=slug, is_active=True)
        return country
    
    def get_meta_title(self):
        return f"{self.object.name} - Туры и отдых"
    
    def get_meta_description(self):
        return f"Туры и отдых в {self.object.name}. Лучшие предложения и экскурсии."
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        country = self.object
        
        context.update({
            'tours': Tour.objects.filter(country=country, is_active=True),
            'regions': Region.objects.filter(country=country, is_active=True),
            'excursions': Excursion.objects.filter(
                Q(region__country=country) | Q(city__region__country=country),
                is_active=True
            )
        })
        return context

# Представления для регионов
class RegionDetailView(SEODetailView):
    template_name = 'tours_new/region_detail.html'
    context_object_name = 'region'
    
    def get_object(self, queryset=None):
        country = get_object_or_404(Country, slug=self.kwargs['country_slug'], is_active=True)
        return get_object_or_404(Region, slug=self.kwargs['region_slug'], country=country, is_active=True)
    
    def get_meta_title(self):
        return f"{self.object.name} - Туры и отдых в регионе"
    
    def get_meta_description(self):
        return f"Туры и отдых в регионе {self.object.name}. Лучшие предложения и экскурсии."
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        region = self.object
        
        context.update({
            'country': region.country,
            'cities': City.objects.filter(region=region, is_active=True),
            'tours': Tour.objects.filter(region=region, is_active=True),
            'excursions': Excursion.objects.filter(
                Q(region=region) | Q(city__region=region),
                is_active=True
            )
        })
        return context

# Представления для городов
class CityDetailView(SEODetailView):
    template_name = 'tours_new/city_detail.html'
    context_object_name = 'city'
    
    def get_object(self, queryset=None):
        country = get_object_or_404(Country, slug=self.kwargs['country_slug'], is_active=True)
        region = get_object_or_404(Region, slug=self.kwargs['region_slug'], country=country, is_active=True)
        return get_object_or_404(City, slug=self.kwargs['city_slug'], region=region, is_active=True)
    
    def get_meta_title(self):
        return f"{self.object.name} - Туры и отдых в городе"
    
    def get_meta_description(self):
        return f"Туры и отдых в городе {self.object.name}. Лучшие предложения и экскурсии."
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        city = self.object
        
        context.update({
            'country': city.region.country,
            'region': city.region,
            'tours': Tour.objects.filter(city=city, is_active=True),
            'excursions': Excursion.objects.filter(city=city, is_active=True)
        })
        return context

# Представления для категорий
class CategoryListView(SEOListView):
    model = TourCategory
    template_name = 'tours_new/category_list.html'
    context_object_name = 'categories'
    
    def get_meta_title(self):
        return "Категории туров - все направления"
    
    def get_meta_description(self):
        return "Все категории туров и путешествий. Выберите подходящее направление для вашего отдыха."

class CategoryDetailView(SEODetailView):
    model = TourCategory
    template_name = 'tours_new/category_detail.html'
    slug_url_kwarg = 'slug'
    context_object_name = 'category'
    
    def get_meta_title(self):
        return f"{self.object.name} - Туры и путешествия"
    
    def get_meta_description(self):
        return f"Туры и путешествия в категории {self.object.name}. Лучшие предложения и направления."
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['tours'] = Tour.objects.filter(category=self.object, is_active=True)
        return context

# Представления для экскурсий
class ExcursionListView(SEOListView):
    model = Excursion
    template_name = 'tours_new/excursion_list.html'
    context_object_name = 'excursions'
    ordering = ['display_order']
    
    def get_meta_title(self):
        return "Экскурсии - интересные маршруты"
    
    def get_meta_description(self):
        return "Подборка интересных экскурсий по всему миру. Откройте для себя новые места и культуры."
    
    def get_queryset(self):
        queryset = super().get_queryset()
        
        # Фильтрация по поисковому запросу
        query = self.request.GET.get('q')
        if query:
            queryset = queryset.filter(
                Q(title__icontains=query) |
                Q(short_description__icontains=query) |
                Q(full_description__icontains=query)
            )
        
        # Фильтрация по стране
        country_id = self.request.GET.get('country')
        if country_id:
            queryset = queryset.filter(country_id=country_id)
        
        # Фильтрация по продолжительности
        duration_filter = self.request.GET.get('duration')
        if duration_filter:
            if duration_filter == '1-3':
                queryset = queryset.filter(duration_hours__range=(1, 3))
            elif duration_filter == '3-6':
                queryset = queryset.filter(duration_hours__range=(3, 6))
            elif duration_filter == '6+':
                queryset = queryset.filter(duration_hours__gte=6)
        
        return queryset
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['countries'] = Country.objects.filter(is_active=True)
        return context

class ExcursionDetailView(SEODetailView):
    model = Excursion
    template_name = 'tours_new/excursion_detail.html'
    slug_url_kwarg = 'slug'
    context_object_name = 'excursion'

    def get_queryset(self):
        return super().get_queryset().prefetch_related('images')
    
    def get_object(self, queryset=None):
        slug = self.kwargs.get(self.slug_url_kwarg)
        if not slug:
            raise Http404("Экскурсия не найдена")
        return get_object_or_404(Excursion, slug=slug, is_active=True)
    
    def get_meta_title(self):
        return f"{self.object.title} - Экскурсия"
    
    def get_meta_description(self):
        return f"Экскурсия {self.object.title}. {self.object.short_description}"
    
    def get_schema_data(self):
        schema = super().get_schema_data()
        schema.update({
            "@type": "TouristAttraction",
            "name": self.object.title,
            "description": self.object.short_description,
        })
        return schema
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        excursion = self.object
        
        # Получаем похожие экскурсии
        context['related_excursions'] = Excursion.objects.filter(
            is_active=True
        ).exclude(id=excursion.id).filter(
            Q(country=excursion.country) | Q(region=excursion.region)
        )[:4]
        
        # Добавляем форму бронирования
        context['booking_form'] = ExcursionBookingForm(initial={'excursion': excursion.id})
        
        return context

# Функциональные представления (для форм)
@csrf_exempt
@require_POST
def book_tour(request, tour_id):
    tour = get_object_or_404(Tour, id=tour_id, is_active=True)
    
    if request.method == 'POST':
        form = TourBookingForm(request.POST)
        
        if form.is_valid():
            booking = form.save(commit=False)
            booking.tour = tour
            booking.status = 'pending'
            booking.save()
            
            # Отправка уведомления администратору
            subject = f'Новая заявка на тур: {tour.title}'
            message = render_to_string('emails/tour_booking_notification.html', {
                'booking': booking,
                'tour': tour,
            })
            
            try:
                send_mail(
                    subject,
                    message,
                    settings.DEFAULT_FROM_EMAIL,
                    [settings.ADMIN_EMAIL],
                    html_message=message,
                    fail_silently=False,
                )
            except Exception as e:
                # Логируем ошибку, но не прерываем выполнение
                print(f"Ошибка отправки email: {e}")
            
            messages.success(request, 'Ваша заявка успешно отправлена! Мы свяжемся с вами в ближайшее время.')
            
            if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
                return JsonResponse({'success': True, 'message': 'Ваша заявка успешно отправлена!'})
            
            return redirect('tours_new:tour_detail', tour_id=tour.id)
        else:
            if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
                return JsonResponse({'success': False, 'errors': form.errors})
            
            messages.error(request, 'Пожалуйста, исправьте ошибки в форме.')
            return redirect('tours_new:tour_detail', tour_id=tour.id)
    
    return redirect('tours_new:tour_detail', tour_id=tour.id)

@csrf_exempt
@require_POST
def book_excursion(request, slug):
    # Проверяем, что slug не пустой
    if not slug:
        raise Http404("Экскурсия не найдена")
    
    excursion = get_object_or_404(Excursion, slug=slug, is_active=True)
    
    if request.method == 'POST':
        form = ExcursionBookingForm(request.POST)
        
        if form.is_valid():
            booking = form.save(commit=False)
            booking.excursion = excursion
            booking.status = 'pending'
            booking.save()
            
            # Отправка уведомления администратору
            subject = f'Новая заявка на экскурсию: {excursion.title}'
            message = render_to_string('emails/excursion_booking_notification.html', {
                'booking': booking,
                'excursion': excursion,
            })
            
            try:
                send_mail(
                    subject,
                    message,
                    settings.DEFAULT_FROM_EMAIL,
                    [settings.ADMIN_EMAIL],
                    html_message=message,
                    fail_silently=False,
                )
            except Exception as e:
                # Логируем ошибку, но не прерываем выполнение
                print(f"Ошибка отправки email: {e}")
            
            messages.success(request, 'Ваша заявка на экскурсию успешно отправлена! Мы свяжемся с вами в ближайшее время.')
            
            if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
                return JsonResponse({'success': True, 'message': 'Ваша заявка успешно отправлена!'})
            
            return redirect('tours_new:excursion_detail', slug=excursion.slug)
        else:
            if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
                return JsonResponse({'success': False, 'errors': form.errors})
            
            messages.error(request, 'Пожалуйста, исправьте ошибки в форме.')
            return redirect('tours_new:excursion_detail', slug=excursion.slug)
    
    return redirect('tours_new:excursion_detail', slug=excursion.slug)

def tour_search(request):
    query = request.GET.get('q', '')
    category_id = request.GET.get('category', '')
    country_id = request.GET.get('country', '')
    price_min = request.GET.get('price_min', '')
    price_max = request.GET.get('price_max', '')
    sort_by = request.GET.get('sort_by', 'created_at')
    
    tours = Tour.objects.filter(is_active=True)
    
    if query:
        tours = tours.filter(
            Q(title__icontains=query) |
            Q(short_description__icontains=query) |
            Q(full_description__icontains=query)
        )
    
    if category_id:
        tours = tours.filter(category_id=category_id)
    
    if country_id:
        tours = tours.filter(country_id=country_id)
    
    if price_min:
        tours = tours.filter(price__gte=price_min)
    
    if price_max:
        tours = tours.filter(price__lte=price_max)
    
    # Сортировка
    if sort_by == 'price_asc':
        tours = tours.order_by('price')
    elif sort_by == 'price_desc':
        tours = tours.order_by('-price')
    elif sort_by == 'title':
        tours = tours.order_by('title')
    else:
        tours = tours.order_by('-created_at')
    
    # Пагинация
    paginator = Paginator(tours, 12)
    page = request.GET.get('page')
    
    try:
        tours_page = paginator.page(page)
    except PageNotAnInteger:
        tours_page = paginator.page(1)
    except EmptyPage:
        tours_page = paginator.page(paginator.num_pages)
    
    return render(request, 'tours_new/tour_list.html', {
        'tours': tours_page,
        'query': query,
        'categories': TourCategory.objects.filter(is_active=True),
        'countries': Country.objects.filter(is_active=True),
        'selected_category': category_id,
        'selected_country': country_id,
        'price_min': price_min,
        'price_max': price_max,
        'sort_by': sort_by,
    })

# API представления для получения данных в JSON формате
def api_tours(request):
    tours = Tour.objects.filter(is_active=True).values('id', 'title', 'price', 'currency', 'short_description', 'image')
    return JsonResponse(list(tours), safe=False)

def api_excursions(request):
    excursions = Excursion.objects.filter(is_active=True).values('id', 'title', 'price', 'currency', 'short_description', 'image')
    return JsonResponse(list(excursions), safe=False)

def api_countries(request):
    countries = Country.objects.filter(is_active=True).values('id', 'name', 'slug', 'image')
    return JsonResponse(list(countries), safe=False)