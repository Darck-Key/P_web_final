"""
Configuracion principal del proyecto Django Mythic Routers.
Aqui se conectan la base de datos, las apps instaladas, los templates,
el idioma del admin, los archivos estaticos y el sistema de correos.
"""

import os
from pathlib import Path

# BASE_DIR representa la carpeta raiz del proyecto, donde esta manage.py.
BASE_DIR = Path(__file__).resolve().parent.parent

# Clave secreta usada por Django en modo desarrollo.
SECRET_KEY = os.environ.get('DJANGO_SECRET_KEY', 'django-insecure-change-me-for-local-development')

# DEBUG=True muestra errores detallados durante el desarrollo.
DEBUG = True

# En desarrollo se deja vacio para usar localhost / 127.0.0.1.
ALLOWED_HOSTS = []

# Aplicaciones instaladas: primero las de Django y luego la app creada por el grupo.
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'viajes',
]

# Middlewares que Django usa para seguridad, sesiones, formularios y mensajes.
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

# Archivo de rutas principal del proyecto.
ROOT_URLCONF = 'mythic_routers.urls'

# Configuracion de templates: usa la carpeta global templates y tambien templates dentro de cada app.
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

# Archivo WSGI usado cuando Django se ejecuta como aplicacion web.
WSGI_APPLICATION = 'mythic_routers.wsgi.application'

# Base de datos SQLite del proyecto. Aqui se guardan destinos, noticias y usuarios.
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

# Validadores de contrasena que Django usa al crear usuarios.
AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]

# Idioma y zona horaria. Esto deja el panel de admin en espanol.
LANGUAGE_CODE = 'es-es'
TIME_ZONE = 'America/Santo_Domingo'
USE_I18N = True
USE_TZ = True

# Ruta base para cargar CSS, JavaScript, imagenes, favicon y logo.
STATIC_URL = 'static/'

# Configuracion de correo obtenida exclusivamente desde variables de entorno.
# El backend SMTP solo se activa cuando estan presentes todos los datos necesarios.
EMAIL_HOST = os.environ.get('EMAIL_HOST', '').strip()
_email_port = os.environ.get('EMAIL_PORT', '').strip()
EMAIL_HOST_USER = os.environ.get('EMAIL_HOST_USER', '').strip()
EMAIL_HOST_PASSWORD = os.environ.get('EMAIL_HOST_PASSWORD', '').strip()
_default_from_email = os.environ.get('DEFAULT_FROM_EMAIL', '').strip()
_email_recipient = os.environ.get('EMAIL_RECIPIENT', '').strip()

SMTP_EMAIL_CONFIGURED = all([
    EMAIL_HOST,
    _email_port,
    EMAIL_HOST_USER,
    EMAIL_HOST_PASSWORD,
    _default_from_email,
    _email_recipient,
])

# Estos valores se usan en ambos backends. Los valores locales nunca salen a internet.
DEFAULT_FROM_EMAIL = _default_from_email or 'desarrollo@localhost'
EMAIL_RECIPIENT = _email_recipient or 'desarrollo@localhost'

if SMTP_EMAIL_CONFIGURED:
    EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
    EMAIL_PORT = int(_email_port)
    EMAIL_USE_TLS = os.environ.get('EMAIL_USE_TLS', 'true').lower() in {
        '1', 'true', 'yes', 'si',
    }
else:
    # Alternativa automatica de desarrollo: guarda cada correo como archivo local.
    EMAIL_BACKEND = 'django.core.mail.backends.filebased.EmailBackend'
    EMAIL_FILE_PATH = BASE_DIR / 'correos_enviados'
