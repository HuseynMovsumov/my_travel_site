# pages/urls.py
from django.urls import path
from . import views

app_name = 'main'  # Важно: определяем пространство имен

urlpatterns = [
    path('', views.home_page_view, name='home'),
    path('about/', views.about_page_view, name='about'),
    path('contacts/', views.contacts_page_view, name='contacts'),
    path('transfers/', views.transfers_page_view, name='transfers'),
    path('mice/', views.mice_page_view, name='mice'),
    path('excursions/', views.excursions_page_view, name='excursions'),
    path('page/<slug:slug>/', views.page_detail_view, name='page_detail'),
    path('travel/<slug:category_slug>/', views.travel_category_view, name='travel_category'),
    path('travel/<slug:category_slug>/<slug:page_slug>/', views.travel_page_view, name='travel_page'),
    path('travel-categories/', views.travel_categories_view, name='travel_categories'),
]