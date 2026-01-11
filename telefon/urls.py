from django.urls import path
from . import views

urlpatterns = [
    path('samsung/', views.samsung, name='samsung'),
    path('iphone/', views.iphone, name='iphone'),
    path('redmi/', views.redmi, name='redmi'),
]
