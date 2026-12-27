"""Django settings for the FloodWatch interface."""

import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = os.environ.get(
    "DJANGO_SECRET_KEY",
    "floodwatch-local-development-key",
)

DEBUG = os.environ.get("DJANGO_DEBUG", "1") == "1"

ALLOWED_HOSTS = [
    host.strip()
    for host in os.environ.get("DJANGO_ALLOWED_HOSTS", "127.0.0.1,localhost").split(",")
    if host.strip()
]

INSTALLED_APPS = [
    "django.contrib.staticfiles",
    "watch",
]

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
    "watch.middleware.SameOriginWriteMiddleware",
]

ROOT_URLCONF = "floodsite.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.request",
                "watch.context_processors.site_chrome",
            ],
        },
    },
]

WSGI_APPLICATION = "floodsite.wsgi.application"

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": BASE_DIR / "db.sqlite3",
    }
}

LANGUAGE_CODE = "en-us"
TIME_ZONE = "Asia/Dhaka"
USE_I18N = True
USE_TZ = True

STATIC_URL = "static/"
STATIC_ROOT = BASE_DIR / "staticfiles"

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

# Project data lives beside the Django project.
MODEL_PATH = BASE_DIR / "models" / "best_flood_model.pkl"
EVENTS_PATH = BASE_DIR / "data" / "processed" / "bangladesh_rain_events.csv"
SAMPLE_PATH = BASE_DIR / "data" / "processed" / "floodwatch_analysis_sample.csv"
COMPARISON_PATH = BASE_DIR / "outputs" / "model_comparison.csv"
FIGURES_DIR = BASE_DIR / "outputs" / "figures"
