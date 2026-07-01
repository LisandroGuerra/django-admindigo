from django import template
from django.conf import settings
from django.templatetags.static import static

from admindigo import __version__

register = template.Library()

DEFAULT_LOGO = "admindigo/img/logo.svg"


@register.simple_tag
def admindigo_version():
    """Versão do pacote, usada como cache-busting na URL do CSS.

    A cada release a query string muda, forçando o navegador a rebaixar o CSS em
    vez de reaproveitar uma versão antiga em cache (o arquivo tem nome fixo)."""
    return __version__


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
