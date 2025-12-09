from pathlib import Path
from project_settings import app_vars

BASE_DIR = Path(__file__).resolve().parent.parent

DB_HOST = app_vars.DB_HOST
DB_PORT = app_vars.DB_PORT
DB_NAME = app_vars.DB_NAME
DB_USER = app_vars.DB_USER
DB_PASS = app_vars.DB_PASS

if DB_NAME and DB_USER:
    DATABASES = {
        'default': {
            'ENGINE': 'django.db.backends.postgresql',
            'NAME': DB_NAME,
            'USER': DB_USER,
            'PASSWORD': DB_PASS,
            'HOST': DB_HOST,
            'PORT': DB_PORT,
        }
    }
else:
    DATABASES = {
        'default': {
            'ENGINE': 'django.db.backends.sqlite3',
            'NAME': BASE_DIR / 'db.sqlite3',
        }
    }
