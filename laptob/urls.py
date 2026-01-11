from django.urls import path
from . import views

urlpatterns = [
    path('asus/', views.asus, name='asus'),
    path('hp/', views.hp, name='hp'),
    path('apple/', views.apple, name='apple'),
]
