from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('about/', views.about, name='about'),
    path('vehicles/', views.vehicle_list, name='vehicle_list'),
    path('vehicles/add/', views.vehicle_add, name='vehicle_add'),
    path('vehicles/<int:pk>/', views.vehicle_detail, name='vehicle_detail'),
    path('vehicles/<int:pk>/update/', views.vehicle_update, name='vehicle_update'),
    path('vehicles/<int:pk>/delete/', views.vehicle_delete, name='vehicle_delete'),
    path('booking_history/', views.booking_history, name='booking_history'),
    path('booking_add/', views.booking_add, name='booking_add'),
    path('booking_detail/<int:pk>/', views.booking_detail, name='booking_detail'),
    path('booking_update/<int:pk>/update/', views.booking_update, name='booking_update'),
    path('booking_delete/<int:pk>/delete/', views.booking_delete, name='booking_delete'),
    path('search_vehicle/', views.search_vehicle, name='search_vehicle'),
    path('search_booking/', views.search_booking, name='search_booking'),
    path('contact/', views.contact, name='contact'),
]
