from django.db import models


class Destino(models.Model):
    """Modelo usado para guardar los destinos que se muestran en la pagina Destinos."""

    # Campos principales del destino.
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField()
    precio = models.DecimalField(max_digits=10, decimal_places=2)

    # Guarda la ruta de la imagen dentro de la carpeta static.
    imagen = models.CharField(
        max_length=200,
        help_text="Ejemplo: viajes/imagenes/atlantis.png"
    )

    # Campos de control para marcar destinos destacados o disponibles.
    destacado = models.BooleanField(default=False)
    disponible = models.BooleanField(default=True)
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        """Texto que aparece para cada destino en el panel de admin."""
        return self.nombre

    class Meta:
        # Ordena los destinos alfabeticamente en consultas normales.
        ordering = ['nombre']
        verbose_name = 'Destino'
        verbose_name_plural = 'Destinos'


class Noticia(models.Model):
    """Modelo usado para guardar noticias y articulos publicados en el sitio."""

    # Informacion visible de cada noticia.
    titulo = models.CharField(max_length=150)
    autor = models.CharField(max_length=100, default='Mythic Routers')
    resumen = models.TextField()
    contenido = models.TextField()

    # Imagen opcional para acompanar la noticia.
    imagen = models.CharField(
        max_length=200,
        blank=True,
        help_text="Ejemplo: viajes/imagenes/noticia1.png"
    )

    # Campos de publicacion.
    fecha_publicacion = models.DateTimeField(auto_now_add=True)
    publicada = models.BooleanField(default=True)

    def __str__(self):
        """Texto que aparece para cada noticia en el panel de admin."""
        return self.titulo

    class Meta:
        # Muestra primero las noticias mas recientes.
        ordering = ['-fecha_publicacion']
        verbose_name = 'Noticia'
        verbose_name_plural = 'Noticias'


class SolicitudVisita(models.Model):
    """Modelo usado para guardar solicitudes de clientes que quieren recibir una visita."""

    # Destino por el que el cliente esta interesado.
    destino = models.ForeignKey(
        Destino,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='solicitudes_visita'
    )

    # Datos de contacto solicitados al posible cliente.
    nombre = models.CharField(max_length=120)
    correo = models.EmailField()
    telefono = models.CharField(max_length=30)
    direccion = models.TextField()
    comentarios = models.TextField(blank=True)

    # Estado para que el equipo sepa si ya atendio la solicitud.
    atendida = models.BooleanField(default=False)
    fecha_solicitud = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        """Muestra nombre y destino para identificar la solicitud en el admin."""
        destino = self.destino.nombre if self.destino else 'Sin destino'
        return f'{self.nombre} - {destino}'

    class Meta:
        # Muestra primero las solicitudes mas recientes.
        ordering = ['-fecha_solicitud']
        verbose_name = 'Solicitud de visita'
        verbose_name_plural = 'Solicitudes de visita'


class ContactoMensaje(models.Model):
    """Modelo usado para guardar los mensajes enviados desde la pagina Contacto."""

    # Datos que el visitante escribe en el formulario de contacto.
    nombre = models.CharField(max_length=120)
    correo = models.EmailField()
    asunto = models.CharField(max_length=160)
    mensaje = models.TextField()

    # Estado para que el equipo marque el mensaje como revisado desde el admin.
    revisado = models.BooleanField(default=False)
    fecha_envio = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        """Muestra asunto y nombre para identificar el mensaje en el admin."""
        return f'{self.asunto} - {self.nombre}'

    class Meta:
        # Muestra primero los mensajes mas recientes.
        ordering = ['-fecha_envio']
        verbose_name = 'Mensaje de contacto'
        verbose_name_plural = 'Mensajes de contacto'
