import os
from pathlib import Path
from datetime import timedelta

# 1. Негизги жолдор
BASE_DIR = Path(__file__).resolve().parent.parent

# 2. Коопсуздук жөндөөлөрү (ТЗ 9-пункт) [cite: 36]
SECRET_KEY = 'django-insecure-+ex))6o$y_8(n-@l)02ywq_()!_mfk*d)4+@ilq0d!!bwjf^tv'
DEBUG = True
ALLOWED_HOSTS = ['*']

# 3. Тиркемелердин тизмеси (ТЗ 5, 8-пункттар) [cite: 17, 31]
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    
    # Сырткы китепканалар [cite: 32]
    'rest_framework',
    'rest_framework_simplejwt',
    'corsheaders',
    
    # Сиздин тиркемелер 
    'users',
    'products',
    'orders',
]

# 4. Middleware (CORS эң башында болушу керек)
MIDDLEWARE = [
    'corsheaders.middleware.CorsMiddleware',  # Жаңы кошулду
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'core.urls'

# 5. Шаблондор (Сиз кошкон 'templates' папкасы менен) [cite: 34]
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
       'DIRS': [BASE_DIR / 'core' / 'templates'], # Сиздин папкаңыздын жайгашуусуна жараша
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
                'django.template.context_processors.media', # Сүрөттөр үчүн
            ],
        },
    },
]

WSGI_APPLICATION = 'core.wsgi.application'

# 6. Маалымат базасы (ТЗ боюнча PostgreSQL сунушталган, бирок азырынча sqlite) [cite: 33]
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

# 7. Django REST Framework жана JWT жөндөөлөрү (ТЗ 9-пункт) 
REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': (
        'rest_framework_simplejwt.authentication.JWTAuthentication',
    ),
    'DEFAULT_PERMISSION_CLASSES': [
        'rest_framework.permissions.AllowAny',
    ],
}

SIMPLE_JWT = {
    'ACCESS_TOKEN_LIFETIME': timedelta(days=1),
    'ROTATE_REFRESH_TOKENS': False,
}

# 8. CORS жөндөөлөрү (Фронтенд менен байланыш үчүн)
CORS_ALLOW_ALL_ORIGINS = True 

# 9. Тил жана убакыт
LANGUAGE_CODE = 'ru-ru' # Же 'ky' эгер котормо файлдарыңыз болсо
TIME_ZONE = 'Asia/Bishkek'
USE_I18N = True
USE_TZ = True

# 10. Статикалык файлдар жана Медиа (Товардын сүрөттөрү үчүн) 
STATIC_URL = 'static/'
STATICFILES_DIRS = [BASE_DIR / 'static']

MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'