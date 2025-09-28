from pages.models import Page, SiteSettings, SiteAppearance, HomePageSettings, TravelCategory, HomePageSlide, HomePageBlock, HomePageBlockImage
from tours_new.models import Country, Excursion

def site_context(request):
    """
    Объединенный контекстный процессор для всех настроек сайта
    """
    context = {}
    
    # Настройки сайта
    try:
        context['site_settings'] = SiteSettings.objects.get(pk=1)
    except SiteSettings.DoesNotExist:
        context['site_settings'] = SiteSettings.objects.create(pk=1)
    
    # Внешний вид сайта
    try:
        context['site_appearance'] = SiteAppearance.objects.get(pk=1)
    except SiteAppearance.DoesNotExist:
        # Создаем настройки по умолчанию
        context['site_appearance'] = SiteAppearance.objects.create(
            pk=1,
            primary_color='#073247',
            secondary_color='#035170',
            accent_color='#4da8da',
            accept_color='#16a085',
            text_color='#ffffff',
            dark_text='#031d29',
            background_color='#031d29',
            card_bg_color='#073247',
            regions_bg_color='#073247',
            regions_text_color='#ffffff',
            regions_btn_color='#035170',
            regions_btn_text_color='#ffffff',
            tours_bg_color='#073247',
            tours_text_color='#ffffff',
            tours_btn_color='#035170',
            tours_btn_text_color='#ffffff',
            excursions_bg_color='#073247',
            excursions_text_color='#ffffff',
            excursions_btn_color='#035170',
            excursions_btn_text_color='#ffffff',
            transport_bg_color='#2c3e50',
            transport_text_color='#ffffff',
            transport_btn_color='#e74c3c',
            transport_btn_text_color='#ffffff',
            mice_bg_color='#8e44ad',
            mice_text_color='#ffffff',
            mice_btn_color='#3498db',
            mice_btn_text_color='#ffffff',
            adventure_bg_color='#27ae60',
            adventure_text_color='#ffffff',
            adventure_btn_color='#f39c12',
            adventure_btn_text_color='#ffffff',
            hotels_bg_color='#d35400',
            hotels_text_color='#ffffff',
            hotels_btn_color='#16a085',
            hotels_btn_text_color='#ffffff',
            special_offers_bg_color='#c0392b',
            special_offers_text_color='#ffffff',
            special_offers_btn_color='#f1c40f',
            special_offers_btn_text_color='#000000'
        )
    
    # Страны для меню
    try:
        context['countries_menu'] = Country.objects.filter(is_active=True).order_by('name')
    except:
        context['countries_menu'] = []
    
    # Экскурсии для меню
    try:
        if hasattr(Excursion, 'display_order'):
            context['excursions_menu'] = Excursion.objects.filter(is_active=True).order_by('display_order')[:5]
        else:
            context['excursions_menu'] = Excursion.objects.filter(is_active=True).order_by('title')[:5]
    except:
        context['excursions_menu'] = []
    
    # Категории путешествий для меню
    try:
        context['travel_categories_menu'] = TravelCategory.objects.filter(is_active=True).order_by('order')
    except:
        context['travel_categories_menu'] = []
    
    # Настройки главной страницы
    try:
        context['home_page_settings'] = HomePageSettings.objects.get(pk=1)
    except HomePageSettings.DoesNotExist:
        context['home_page_settings'] = HomePageSettings.objects.create(pk=1)
    
    # Страницы для меню
    try:
        pages = Page.objects.filter(
            is_active=True, 
            slug__in=['about', 'transfers', 'excursions', 'mice', 'contacts']
        ).order_by('title')
        context['menu_pages'] = pages
    except:
        context['menu_pages'] = []
    
    # Контекст для главной страницы (только если это главная страница)
    if request.path == '/':
        try:
            # Главная страница
            home_page = Page.objects.filter(is_home=True, is_active=True).first()
            if home_page:
                context['home_page'] = home_page
            
            # Слайды
            slides = HomePageSlide.objects.filter(is_active=True).order_by('order')
            context['slides'] = slides
            
            # Блоки
            blocks = HomePageBlock.objects.filter(is_active=True)
            context['blocks'] = blocks
            
            # Изображения блоков
            block_images = HomePageBlockImage.objects.filter(is_active=True)
            context['block_images'] = block_images
        except Exception as e:
            print(f"Error in home page context: {e}")
    
    return context