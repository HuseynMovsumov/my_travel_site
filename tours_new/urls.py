from django.urls import path
from . import views

app_name = 'tours_new'

urlpatterns = [
    path('', views.TourListView.as_view(), name='tour_list'),
    path('tour/<int:tour_id>/', views.TourDetailView.as_view(), name='tour_detail'),
    path('tour/<int:tour_id>/book/', views.book_tour, name='book_tour'),
    path('countries/', views.CountryListView.as_view(), name='country_list'),
    path('country/<slug:slug>/', views.CountryDetailView.as_view(), name='country_detail'),
    path('country/<slug:country_slug>/region/<slug:region_slug>/', views.RegionDetailView.as_view(), name='region_detail'),
    path('country/<slug:country_slug>/region/<slug:region_slug>/city/<slug:city_slug>/', views.CityDetailView.as_view(), name='city_detail'),
    path('categories/', views.CategoryListView.as_view(), name='categories'),
    path('category/<slug:category_slug>/', views.CategoryDetailView.as_view(), name='category_detail'),
    path('search/', views.tour_search, name='tour_search'),
    path('excursions/', views.ExcursionListView.as_view(), name='excursion_list'),
    path('excursion/<slug:slug>/', views.ExcursionDetailView.as_view(), name='excursion_detail'),
    path('excursion/<slug:slug>/book/', views.book_excursion, name='book_excursion'),
]