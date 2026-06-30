from django.apps import AppConfig
from django.conf import settings


class AdmindigoConfig(AppConfig):
    name = "admindigo"
    verbose_name = "Admindigo (Django Admin)"

    def ready(self):
        # Aplica os títulos padrão do tema. Como o admindigo deve ficar ANTES de
        # django.contrib.admin no INSTALLED_APPS, isto roda antes do autodiscover
        # do admin — então um admin.py do projeto que defina site_header tem
        # prioridade. Para customizar sem código, use as settings ADMINDIGO_*.
        from django.contrib import admin

        admin.site.site_header = getattr(
            settings, "ADMINDIGO_SITE_HEADER", "Administração"
        )
        admin.site.site_title = getattr(settings, "ADMINDIGO_SITE_TITLE", "Admin")
        admin.site.index_title = getattr(
            settings, "ADMINDIGO_INDEX_TITLE", "Painel administrativo"
        )
