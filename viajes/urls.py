from django.contrib.auth import views as auth_views
from django.urls import path

from . import views

# Rutas de la aplicacion viajes. Cada path conecta una URL con una vista.
urlpatterns = [
    # Pagina principal.
    path('', views.home, name='home'),

    # Pagina que muestra datos del modelo Destino.
    path('destinos/', views.destinos, name='destinos'),

    # Pagina que muestra datos del modelo Noticia.
    path('noticias/', views.noticias, name='noticias'),

    # Paginas informativas y de contacto.
    path('privacidad/', views.privacidad, name='privacidad'),
    path('contacto/', views.contacto, name='contacto'),

    # Login personalizado con template de Django antes de entrar al admin.
    path(
        'login/',
        auth_views.LoginView.as_view(
            template_name='viajes/login.html',
            redirect_authenticated_user=True,
            extra_context={'next': '/admin/'},
        ),
        name='login',
    ),
]
