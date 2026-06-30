import pytest
from django.contrib import admin
from django.contrib.staticfiles import finders
from django.template import engines
from django.template.loader import get_template
from django.test import Client, override_settings


def render_string(src, context=None):
    return engines["django"].from_string(src).render(context or {})


def test_app_config_sets_admin_headers():
    assert admin.site.site_header == "Teste · Administração"
    assert admin.site.site_title == "Teste Admin"
    assert admin.site.index_title == "Painel de testes"


def test_base_site_override_comes_from_package():
    template = get_template("admin/base_site.html")
    assert "admindigo" in template.origin.name


def test_static_assets_are_discoverable():
    assert finders.find("admindigo/css/admindigo-admin.css")
    assert finders.find("admindigo/img/logo.svg")


def test_logo_templatetag_default():
    out = render_string("{% load admindigo %}{% admindigo_logo %}")
    assert out.strip() == "/static/admindigo/img/logo.svg"


@override_settings(ADMINDIGO_LOGO="custom/logo.png")
def test_logo_templatetag_static_path_override():
    out = render_string("{% load admindigo %}{% admindigo_logo %}")
    assert out.strip() == "/static/custom/logo.png"


@override_settings(ADMINDIGO_LOGO="https://cdn.example.com/logo.svg")
def test_logo_templatetag_absolute_url_override():
    out = render_string("{% load admindigo %}{% admindigo_logo %}")
    assert out.strip() == "https://cdn.example.com/logo.svg"


@pytest.mark.django_db
def test_login_page_renders_theme():
    html = Client().get("/admin/login/").content.decode()
    assert "admindigo/css/admindigo-admin.css" in html
    assert "admindigo/img/logo.svg" in html
    assert "Teste · Administração" in html


@pytest.mark.django_db
def test_login_page_has_theme_toggle():
    html = Client().get("/admin/login/").content.decode()
    assert "admindigo-anon-tools" in html
    assert 'class="theme-toggle"' in html


@pytest.mark.django_db
def test_authenticated_pages_do_not_duplicate_toggle():
    from django.contrib.auth import get_user_model

    user = get_user_model().objects.create_superuser(
        username="admin", email="admin@example.com", password="pw"
    )
    client = Client()
    client.force_login(user)
    html = client.get("/admin/").content.decode()
    # O nosso toggle anônimo não deve aparecer; o admin renderiza o seu próprio.
    assert "admindigo-anon-tools" not in html
