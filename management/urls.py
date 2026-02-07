from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('package/<int:pk>/', views.package_detail, name='packages_details'),
    path('packages/', views.packages_list, name='packages_list'),
    path('package/<int:pk>/booking/', views.booking, name='booking_form'),
    path('contact/', views.contact, name='contact_page'),
]

