# Changelog

Todas as mudanças relevantes deste projeto são documentadas aqui.

O formato segue [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/)
e o projeto adota [Versionamento Semântico](https://semver.org/lang/pt-BR/).

## [Não lançado]

## [0.1.4] - 2026-12-01

### Alterado
- Suporte declarado a Django 5.2, 6.0 e 6.1 e a Python 3.14 (classifiers e
  badge). Nenhuma mudança de código: o tema já funcionava nessas versões, agora
  coberto pelo CI.
- Matriz do CI ampliada para Python 3.10–3.14 × Django 4.2–6.1, excluindo as
  combinações que o próprio Django não suporta.

## [0.1.3] - 2026-07-01

### Corrigido
- Ícone do toggle de tema ainda aparecia grande (1.5rem) no Firefox e em
  projetos com versões do Django que trazem `width`/`height` nos `<symbol>` do
  sprite de ícones. A abordagem anterior (redimensionar via `width`/`height`)
  não funcionava porque o Firefox ignora CSS de geometria em `<symbol>`/`<use>`.
  Agora o ícone é reduzido via `transform: scale()`, partindo do tamanho nativo
  de 1.5rem — consistente entre as versões do Django (4.2 a 6.0).

## [0.1.2] - 2026-06-30

### Corrigido
- Ícone do toggle de tema voltava a aparecer grande (1.5rem) em projetos cujas
  versões do Django trazem `width`/`height` como atributos nos `<symbol>` do
  sprite de ícones. Esses atributos têm precedência sobre o tamanho do `<svg>`
  externo, então a redução anterior era ignorada. Agora os símbolos escalam
  conforme o `<svg>` que os referencia.

### Alterado
- Cache-busting na URL do CSS (`?v={versão}`), para que atualizações do pacote
  não sejam mascaradas por uma versão antiga do arquivo em cache no navegador.

## [0.1.1] - 2026-06-30

### Adicionado
- Botão de alternância de tema (claro/escuro/automático) na tela de login, que o
  admin do Django esconde por padrão para usuários anônimos. Reaproveita os
  ícones e o `theme.js` nativos; em páginas autenticadas o toggle nativo segue
  sendo usado (sem duplicação).

### Alterado
- Form de login com cantos arredondados e leve elevação.
- Título do site no login com fonte fluida (`clamp`) e quebra equilibrada, para
  acomodar nomes curtos e longos sem quebra feia.
- Ícone do toggle de tema reduzido para casar melhor com o tamanho das fontes.
- Modo escuro com fontes levemente mais claras.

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

[Não lançado]: https://github.com/LisandroGuerra/django-admindigo/compare/v0.1.4...HEAD
[0.1.4]: https://github.com/LisandroGuerra/django-admindigo/compare/v0.1.3...v0.1.4
[0.1.3]: https://github.com/LisandroGuerra/django-admindigo/compare/v0.1.2...v0.1.3
[0.1.2]: https://github.com/LisandroGuerra/django-admindigo/compare/v0.1.1...v0.1.2
[0.1.1]: https://github.com/LisandroGuerra/django-admindigo/compare/v0.1.0...v0.1.1
[0.1.0]: https://github.com/LisandroGuerra/django-admindigo/releases/tag/v0.1.0
