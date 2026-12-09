from django.urls import path
from rutas import views

urlpatterns = [
    path('', views.listado, name='listado'),
    path('buscar/', views.buscar, name='buscar'),
    path('nueva/', views.nueva, name='nueva'),
    path('<int:pk>/', views.detalle, name='detalle')
]
