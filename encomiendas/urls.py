from django.urls import path
from .views import crear_encomienda

urlpatterns = [
    path('', crear_encomienda),
]