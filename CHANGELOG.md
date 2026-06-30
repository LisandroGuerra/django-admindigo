# Changelog

Todas as mudanças relevantes deste projeto são documentadas aqui.

O formato segue [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/)
e o projeto adota [Versionamento Semântico](https://semver.org/lang/pt-BR/).

## [Não lançado]

## [0.1.0] - 2026-06-15

### Adicionado
- Tema índigo simples para o Django Admin: paleta navy/azul (`#002133` /
  `#00314D`, acento `#1B5589`) aplicada a cabeçalho, breadcrumbs, botões,
  títulos e links.
- Linha fina vermelha fixa no topo, como alerta de que se está no Admin.
- Override de `admin/base_site.html` com a marca e um logo padrão neutro.
- Template tag `{% admindigo_logo %}` e setting `ADMINDIGO_LOGO` para trocar o
  logo.
- Settings `ADMINDIGO_SITE_HEADER`, `ADMINDIGO_SITE_TITLE` e
  `ADMINDIGO_INDEX_TITLE`.
- Suporte aos temas claro e escuro do admin via CSS custom properties.

[Não lançado]: https://github.com/LisandroGuerra/django-admindigo/compare/v0.1.0...HEAD
[0.1.0]: https://github.com/LisandroGuerra/django-admindigo/releases/tag/v0.1.0
