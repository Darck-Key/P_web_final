from django.contrib import admin

from .models import ContactoMensaje, Destino, Noticia, SolicitudVisita


@admin.register(Destino)
class DestinoAdmin(admin.ModelAdmin):
    """Configuracion del modelo Destino dentro del panel de administracion."""

    # list_display personaliza las columnas que la profe pidio ver en el admin.
    list_display = (
        'nombre',
        'precio',
        'destacado',
        'disponible',
        'fecha_creacion',
    )

    # Filtros y buscador para encontrar destinos mas facil.
    list_filter = ('destacado', 'disponible')
    search_fields = ('nombre', 'descripcion')


@admin.register(Noticia)
class NoticiaAdmin(admin.ModelAdmin):
    """Configuracion del modelo Noticia dentro del panel de administracion."""

    # Columnas visibles en el admin para revisar noticias rapidamente.
    list_display = (
        'titulo',
        'autor',
        'fecha_publicacion',
        'publicada',
    )

    # Filtros y buscador para administrar las noticias creadas.
    list_filter = ('publicada', 'fecha_publicacion')
    search_fields = ('titulo', 'autor', 'resumen', 'contenido')


@admin.register(SolicitudVisita)
class SolicitudVisitaAdmin(admin.ModelAdmin):
    """Configuracion de las solicitudes de visita dentro del panel de administracion."""

    # Columnas para que el equipo vea rapido quien solicito una visita y si fue atendida.
    list_display = (
        'nombre',
        'correo',
        'telefono',
        'destino',
        'atendida',
        'fecha_solicitud',
    )

    # Herramientas del admin para filtrar y buscar solicitudes.
    list_filter = ('atendida', 'destino', 'fecha_solicitud')
    search_fields = ('nombre', 'correo', 'telefono', 'direccion', 'comentarios')
    list_editable = ('atendida',)


@admin.register(ContactoMensaje)
class ContactoMensajeAdmin(admin.ModelAdmin):
    """Configuracion de los mensajes enviados desde Contacto dentro del admin."""

    # Columnas para que el equipo revise los mensajes sin abrir cada registro.
    list_display = (
        'nombre',
        'correo',
        'asunto',
        'revisado',
        'fecha_envio',
    )

    # Filtros y buscador para manejar mensajes de contacto.
    list_filter = ('revisado', 'fecha_envio')
    search_fields = ('nombre', 'correo', 'asunto', 'mensaje')
    list_editable = ('revisado',)
