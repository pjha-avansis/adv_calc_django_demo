from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('calculate/', views.calculate, name='calculate'),
    path('memory/', views.memory_action, name='memory'),
    path('history/clear/', views.clear_history, name='clear_history'),
]
