"""
======================================================================
Guardian AI — Django Settings
AI Smart Emergency Response & Rescue Management System
======================================================================
"""

import os
from pathlib import Path

# ---------------------------------------------------------------
# BASE DIRECTORY
# ---------------------------------------------------------------
BASE_DIR = Path(__file__).resolve().parent.parent

# ---------------------------------------------------------------
# SECURITY
# ---------------------------------------------------------------
SECRET_KEY = 'guardian-ai-dev-secret-key-change-in-production-2026'
DEBUG = True
ALLOWED_HOSTS = ['*']

# ---------------------------------------------------------------
# INSTALLED APPLICATIONS
# ---------------------------------------------------------------
INSTALLED_APPS = [
    'daphne',
    # Django built-in
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',

    # Third-party
    'rest_framework',
    'corsheaders',
    'channels',

    # Project apps
    'core',
]

# ---------------------------------------------------------------
# MIDDLEWARE
# ---------------------------------------------------------------
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'corsheaders.middleware.CorsMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

# ---------------------------------------------------------------
# URL CONFIGURATION
# ---------------------------------------------------------------
ROOT_URLCONF = 'guardian_ai.urls'

# ---------------------------------------------------------------
# TEMPLATES
# ---------------------------------------------------------------
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

# ---------------------------------------------------------------
# WSGI & ASGI
# ---------------------------------------------------------------
WSGI_APPLICATION = 'guardian_ai.wsgi.application'
ASGI_APPLICATION = 'guardian_ai.asgi.application'

# ---------------------------------------------------------------
# DATABASE — SQLite
# ---------------------------------------------------------------
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

# ---------------------------------------------------------------
# PASSWORD VALIDATION
# ---------------------------------------------------------------
AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]

# ---------------------------------------------------------------
# INTERNATIONALIZATION
# ---------------------------------------------------------------
LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'UTC'
USE_I18N = True
USE_TZ = True

# ---------------------------------------------------------------
# STATIC FILES
# ---------------------------------------------------------------
STATIC_URL = '/static/'
STATICFILES_DIRS = [BASE_DIR / 'static']
STATIC_ROOT = BASE_DIR / 'staticfiles'

# ---------------------------------------------------------------
# MEDIA FILES
# ---------------------------------------------------------------
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'

# ---------------------------------------------------------------
# DEFAULT AUTO FIELD
# ---------------------------------------------------------------
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# ---------------------------------------------------------------
# DJANGO REST FRAMEWORK
# ---------------------------------------------------------------
REST_FRAMEWORK = {
    'DEFAULT_RENDERER_CLASSES': [
        'rest_framework.renderers.JSONRenderer',
        'rest_framework.renderers.BrowsableAPIRenderer',
    ],
    'DEFAULT_PAGINATION_CLASS': 'rest_framework.pagination.PageNumberPagination',
    'PAGE_SIZE': 20,
    'DEFAULT_PERMISSION_CLASSES': [
        'rest_framework.permissions.AllowAny',
    ],
}

# ---------------------------------------------------------------
# CORS (Allow all for development)
# ---------------------------------------------------------------
CORS_ALLOW_ALL_ORIGINS = True

# ---------------------------------------------------------------
# AUTH SETTINGS
# ---------------------------------------------------------------
LOGIN_URL = '/login/'
LOGIN_REDIRECT_URL = '/'
LOGOUT_REDIRECT_URL = '/login/'

# ---------------------------------------------------------------
# GUARDIAN AI CUSTOM SETTINGS
# ---------------------------------------------------------------
GUARDIAN_AI_SETTINGS = {
    # Genetic Algorithm defaults
    'GA_POPULATION_SIZE': 100,
    'GA_MAX_GENERATIONS': 500,
    'GA_MUTATION_RATE': 0.05,
    'GA_CROSSOVER_RATE': 0.85,
    'GA_ELITISM_COUNT': 2,

    # Adversarial Search defaults
    'MINIMAX_SEARCH_DEPTH': 4,

    # Simulation defaults
    'SIMULATION_SPEED': 1.0,

    # Fitness weights
    'FITNESS_WEIGHT_DISTANCE': 0.25,
    'FITNESS_WEIGHT_FUEL': 0.20,
    'FITNESS_WEIGHT_TIME': 0.25,
    'FITNESS_WEIGHT_DRIVER_BALANCE': 0.15,
    'FITNESS_WEIGHT_VEHICLE_UTILIZATION': 0.15,
}

# ---------------------------------------------------------------
# CHANNELS (Real-time WebSockets)
# ---------------------------------------------------------------
CHANNEL_LAYERS = {
    'default': {
        'BACKEND': 'channels.layers.InMemoryChannelLayer',
    },
}

# ---------------------------------------------------------------
# CELERY CONFIGURATION
# ---------------------------------------------------------------
import os
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# SQLite Configuration for Celery
CELERY_BROKER_URL = f"sqla+sqlite:///{os.path.join(BASE_DIR, 'celerydb.sqlite')}"
CELERY_RESULT_BACKEND = f"db+sqlite:///{os.path.join(BASE_DIR, 'celeryresults.sqlite')}"
CELERY_ACCEPT_CONTENT = ['json']
CELERY_TASK_SERIALIZER = 'json'
CELERY_RESULT_SERIALIZER = 'json'
CELERY_IMPORTS = ['ai.tasks']

CELERY_TIMEZONE = TIME_ZONE
