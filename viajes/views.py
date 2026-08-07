from django.contrib import messages
from django.conf import settings
from django.core.mail import send_mail
from django.core.exceptions import ValidationError
from django.core.validators import validate_email
from django.shortcuts import get_object_or_404, redirect, render

from .models import ContactoMensaje, Destino, Noticia, SolicitudVisita


def correo_es_valido(correo):
    """Comprueba en el servidor que el correo tenga un formato valido."""
    try:
        validate_email(correo)
    except ValidationError:
        return False
    return True


def home(request):
    """Muestra la pagina principal con carrusel, tarjetas y modal de aviso."""
    return render(request, 'viajes/home.html')


def destinos(request):
    """Muestra destinos disponibles y procesa solicitudes de visita para vendedores."""

    # Consulta los destinos activos para mostrarlos en tarjetas y en el selector del formulario.
    destinos = Destino.objects.filter(disponible=True)

    # Si el cliente envia el formulario, se guarda una SolicitudVisita en la base de datos.
    if request.method == 'POST':
        destino_id = request.POST.get('destino')
        nombre = request.POST.get('nombre')
        correo = request.POST.get('correo')
        telefono = request.POST.get('telefono')
        direccion = request.POST.get('direccion')
        comentarios = request.POST.get('comentarios', '')

        # Impide guardar o enviar solicitudes con un correo de formato incorrecto.
        if not correo_es_valido(correo):
            messages.error(
                request,
                'El correo electronico no es valido. Usa un formato como nombre@correo.com.'
            )
            return redirect('destinos')

        destino = get_object_or_404(Destino, id=destino_id, disponible=True)

        solicitud = SolicitudVisita.objects.create(
            destino=destino,
            nombre=nombre,
            correo=correo,
            telefono=telefono,
            direccion=direccion,
            comentarios=comentarios,
        )

        # Cuerpo del correo de aviso que tambien queda guardado en correos_enviados.
        contenido = (
            f'Nueva solicitud de visita #{solicitud.id}\n\n'
            f'Destino de interes: {destino.nombre}\n'
            f'Nombre: {nombre}\n'
            f'Correo: {correo}\n'
            f'Telefono: {telefono}\n'
            f'Direccion:\n{direccion}\n\n'
            f'Comentarios:\n{comentarios or "Sin comentarios"}'
        )

        send_mail(
            subject=f'Nueva solicitud de visita - {destino.nombre}',
            message=contenido,
            from_email=None,
            recipient_list=[settings.EMAIL_RECIPIENT],
        )

        messages.success(
            request,
            'Solicitud enviada correctamente. Un asesor se pondra en contacto contigo.'
        )
        return redirect('destinos')

    return render(request, 'viajes/destinos.html', {'destinos': destinos})


def noticias(request):
    """Busca las noticias publicadas en la base de datos y las envia al template."""
    noticias = Noticia.objects.filter(publicada=True)
    return render(request, 'viajes/noticias.html', {'noticias': noticias})


def privacidad(request):
    """Muestra la pagina de politica de privacidad."""
    return render(request, 'viajes/privacidad.html')


def contacto(request):
    """Muestra el formulario de contacto, guarda el mensaje y envia el correo de prueba."""

    # Si el usuario envia el formulario, Django recibe los datos por POST.
    if request.method == 'POST':
        nombre = request.POST.get('nombre')
        correo = request.POST.get('correo')
        asunto = request.POST.get('asunto')
        mensaje = request.POST.get('mensaje')

        # Repite la validacion en Django aunque JavaScript este desactivado.
        if not correo_es_valido(correo):
            messages.error(
                request,
                'El correo electronico no es valido. Usa un formato como nombre@correo.com.'
            )
            return redirect('contacto')

        # Guarda el contacto en la base de datos para verlo desde el admin.
        contacto_mensaje = ContactoMensaje.objects.create(
            nombre=nombre,
            correo=correo,
            asunto=asunto,
            mensaje=mensaje,
        )

        # Cuerpo del correo que se guarda en la carpeta correos_enviados.
        contenido = (
            f'Nuevo mensaje de contacto #{contacto_mensaje.id}\n\n'
            f'Nombre: {nombre}\n'
            f'Correo: {correo}\n\n'
            f'Mensaje:\n{mensaje}'
        )

        # En desarrollo el email no sale a internet; se guarda como archivo de texto.
        send_mail(
            subject=asunto,
            message=contenido,
            from_email=None,
            recipient_list=[settings.EMAIL_RECIPIENT],
        )

        # Mensaje que aparece en pantalla despues de enviar el formulario.
        messages.success(
            request,
            'Mensaje enviado correctamente. El equipo puede verlo en el admin y en correos_enviados.'
        )
        return redirect('contacto')

    # Si entra por GET, solo se muestra el formulario vacio.
    return render(request, 'viajes/contacto.html')
