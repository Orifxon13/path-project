from django.urls import path
from . import views

urlpatterns = [
    path('', views.glavniy, name='glavniy'),

]
