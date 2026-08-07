"""
Rutas principales del proyecto Mythic Routers.
Este archivo conecta el panel de administracion de Django y las rutas de la app viajes.
"""

from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    # Ruta del panel de administracion de Django.
    path('admin/', admin.site.urls),

    # Todas las paginas publicas se manejan desde viajes/urls.py.
    path('', include('viajes.urls')),
]
