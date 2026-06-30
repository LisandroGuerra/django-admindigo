# Contribuindo com o django-admindigo

Obrigado por contribuir! 🎉

## Ambiente de desenvolvimento

```sh
git clone https://github.com/LisandroGuerra/django-admindigo.git
cd django-admindigo
python -m venv .venv && . .venv/bin/activate    # opcional
pip install -e ".[test]"
```

## Rodando os testes

```sh
pytest
```

Os testes configuram um projeto Django mínimo em `tests/settings.py` e validam:
o override de template, a descoberta dos estáticos, a template tag do logo e os
títulos do admin.

## Build do pacote

```sh
python -m pip install --upgrade build twine
python -m build          # gera dist/*.whl e dist/*.tar.gz
twine check dist/*
```

## Estilo

- Mensagens de commit no imperativo (ex.: "Adiciona setting ADMINDIGO_LOGO").
- Atualize o [CHANGELOG.md](CHANGELOG.md) na seção **[Não lançado]**.

## Processo de release (mantenedor)

1. Atualize a versão em `pyproject.toml` e `src/admindigo/__init__.py`.
2. Mova as notas de **[Não lançado]** para uma nova seção versionada no
   `CHANGELOG.md`.
3. Commite e crie a tag:
   ```sh
   git commit -am "Release v0.1.0"
   git tag v0.1.0
   git push origin main --tags
   ```
4. Crie um **GitHub Release** a partir da tag. Isso dispara o workflow
   `publish.yml`, que publica no PyPI via *trusted publishing* (OIDC).

### Configurando o trusted publishing (uma vez)

No PyPI, em **Manage → Publishing**, adicione um *pending publisher* com:

- **Owner:** `LisandroGuerra`
- **Repository:** `django-admindigo`
- **Workflow:** `publish.yml`
- **Environment:** `pypi`

E no GitHub crie um *Environment* chamado `pypi`
(Settings → Environments). Não é necessário guardar tokens/segredos.
