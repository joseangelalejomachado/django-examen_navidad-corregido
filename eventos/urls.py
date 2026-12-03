from django.urls import path
from . import views

urlpatterns = [
    path('', views.consultas, name='consultas'),
]