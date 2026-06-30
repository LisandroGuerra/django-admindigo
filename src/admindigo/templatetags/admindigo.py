from django import template
from django.conf import settings
from django.templatetags.static import static

register = template.Library()

DEFAULT_LOGO = "admindigo/img/logo.svg"


@register.simple_tag
def admindigo_logo():
    """URL do logo do tema.

    Override com a setting ``ADMINDIGO_LOGO``, que pode ser:
    - um caminho dentro de ``static/`` (ex.: "minhaapp/img/logo.svg"), ou
    - uma URL absoluta / caminho começando com "/".
    """
    logo = getattr(settings, "ADMINDIGO_LOGO", None)
    if not logo:
        return static(DEFAULT_LOGO)
    if logo.startswith(("http://", "https://", "/")):
        return logo
    return static(logo)
