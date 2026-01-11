from django.urls import path
from . import views

urlpatterns = [
    path('', views.glavniy, name='glavniy'),
    path('cobalt/', views.cobalt, name='cobalt'),
    path('malibu/', views.malibu, name='malibu'),
    path('neksiya/', views.neksiya, name='neksiya'),
]
