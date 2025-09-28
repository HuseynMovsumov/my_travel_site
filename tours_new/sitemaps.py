from django.contrib.sitemaps import Sitemap
from django.urls import reverse
from .models import Tour, TourCategory, Country, Region, City, Excursion

class TourSitemap(Sitemap):
    changefreq = "weekly"
    priority = 0.8
    
    def items(self):
        return Tour.objects.filter(is_active=True)
    
    def lastmod(self, obj):
        return obj.updated_at

class TourCategorySitemap(Sitemap):
    changefreq = "monthly"
    priority = 0.7
    
    def items(self):
        return TourCategory.objects.filter(is_active=True)

class CountrySitemap(Sitemap):
    changefreq = "monthly"
    priority = 0.8
    
    def items(self):
        return Country.objects.filter(is_active=True)

class RegionSitemap(Sitemap):
    changefreq = "monthly"
    priority = 0.6
    
    def items(self):
        return Region.objects.filter(is_active=True)
    
    def location(self, obj):
        # Генерируем URL для региона
        return reverse('tours_new:region_detail', kwargs={
            'country_slug': obj.country.slug,
            'region_slug': obj.slug
        })

class CitySitemap(Sitemap):
    changefreq = "monthly"
    priority = 0.5
    
    def items(self):
        return City.objects.filter(is_active=True)
    
    def location(self, obj):
        # Генерируем URL для города
        return reverse('tours_new:city_detail', kwargs={
            'country_slug': obj.region.country.slug,
            'region_slug': obj.region.slug,
            'city_slug': obj.slug
        })

class ExcursionSitemap(Sitemap):
    changefreq = "weekly"
    priority = 0.7
    
    def items(self):
        return Excursion.objects.filter(is_active=True)

# Статические страницы
class StaticViewSitemap(Sitemap):
    changefreq = "monthly"
    priority = 0.5
    
    def items(self):
        return [
            'tours_new:tour_list',
            'tours_new:country_list',
            'tours_new:categories',
            'tours_new:excursion_list',
        ]
    
    def location(self, item):
        return reverse(item)