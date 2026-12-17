# DESIGN.md — Portfólio Hohnny Barreto (protótipo de rebranding v2, 17/12/2026)

## Direção de arte: "Gabinete de estudo"
A página é a mesa de trabalho de um historiador que programa: pergaminho, tinta
verde-negra, latão de instrumento científico e vermelho de lacre — com uma camada
de medição técnica desenhada por cima do material. Substitui o "Editorial noturno
técnico" da v1, que era bem-feito mas genérico: aqui cada motivo visual existe para
comunicar, nesta ordem de peso, os três pilares que o Hohnny pediu.

## Os três pilares e como cada um aparece

### 1º História (dominante — materialidade)
- Paleta de materiais: tinta verde-negra (`--ink #0d100c`), pergaminho
  (`--paper #efe5cf`), latão (`--brass #c39a3b`), vermelho-lacre (`--seal #b01e28`).
- Serifa display (Fraunces) gigante e itálica de contraponto; capitular no Sobre.
- Papel pautado com linha de margem vermelha nas seções de leitura (Sobre, Método).
- Ficha catalográfica no hero (código CAT. HB—2026.001, verbetes pontilhados),
  projetos como "Pranchas" numeradas, frentes como "Verbetes I/II/III",
  método como "Artigos I/II/III", seções numeradas com §.
- Carimbos de arquivo em vermelho-lacre, inclinados, com moldura dupla
  ("Arquivo pessoal — Jaú/SP · MMXXVI", "Lido e anotado — Marginalia").
- Grão de papel sutil sobre a página inteira; ícones gravados em traço fino
  (livro aberto, engrenagem, chave) desenhados em SVG próprio.

### 2º Tecnologia (segunda — camada de medição)
- Mono técnico (IBM Plex Mono) só em rótulos, códigos e coordenadas — nunca em
  texto corrido. É a voz da máquina anotando o documento.
- Grade de prancheta/blueprint faint nas seções escuras + marcas de registro (+)
  nos cantos, como folha de desenho técnico.
- Coordenadas de Jaú (22°17′S · 48°34′W) nas margens do hero e no fecho do contato;
  códigos de catálogo por projeto (PD—01, HI—02, AC—03, RT—04); stack em mono.
- Grotesca (Archivo) para leitura/UI; botões em pílula são o único gesto "app".

### 3º Ocultismo (terceiro — BEM sutil, escondido na geometria)
Regra: quem não conhece vê instrumento científico antigo e catalogação;
quem conhece, reconhece. Nada de pentagrama, caveira ou roxo místico.
Pontos escondidos, para o Hohnny julgar a sutileza um a um:
1. **Rosa dos ventos/compasso** gigante em latão faint atrás do hero, com
   quadrado e triângulo inscritos (geometria de construção) e rotação
   lentíssima (240s) — lê como astrolábio/instrumento, não como símbolo.
2. **Fases da lua** marcando as seções §01–§05 em progressão (crescente →
   quarto → gibosa → cheia no Método → minguante no Contato): ciclo completo
   ao longo da página, disfarçado de marcador astronômico.
3. **Rosa-cruz** desenhada (cruz + rosa de quatro pétalas) em três escalas:
   glifo pequeno na marca da nav e junto ao lema, e marca d'água enorme a
   ~4,5% de opacidade atrás do Contato.
4. **Proporção áurea** na grade do hero (nome : ficha = 1,618 : 1).
5. **Lema em latim** *Per crucem ad rosam* na ficha e no rodapé (já existia).
6. **Chave** como ícone dos Artigos (Verbete III) — para o leigo, "conhecimento";
   para quem sabe, iniciação. Livro e engrenagem fazem o mesmo papel neutro
   nos outros verbetes.
7. **§ e algarismos romanos** como linguagem de catalogação (também é o
   símbolo do cardgame dele, § Acervo).
8. **MMXXVI** no carimbo e no rodapé em vez de só "2026".

## Tipografia (3 vozes, cada uma com um pilar)
- Fraunces (900/600, itálico) — História: nome, títulos, lema, nota de margem.
- Archivo (400–700) — leitura/UI neutra.
- IBM Plex Mono (400/500, caixa alta, tracking largo) — Tecnologia: rótulos,
  códigos, coordenadas, carimbos. Exceção deliberada à regra das 2 fontes:
  a mono é camada de anotação, nunca texto corrido.
- Corpo ≥16px, linha de leitura 46–58ch, hierarquia por tamanho/peso.

## Cor (60/30/10)
- `--ink #0d100c` fundo dominante (60%) · `--paper #efe5cf` leitura (30%)
- `--seal #b01e28` ação e carimbo (10%) · `--brass #c39a3b` instrumento/rótulo
- `--muted #a9a38f` / `--muted-paper #60573f` secundários
- Permitido: paper sobre ink, ink sobre paper, branco sobre seal.
  Nunca seal sobre brass; mono pequeno nunca em muted sobre ink2 sem contraste.

## Forma e espaço
- Cantos retos; pílula só em botões. Cantoneiras de prancha nos cartões de projeto.
- Container 1280px, respiro clamp(20px,5vw,64px), seções 110px.
- Hero assimétrico em proporção áurea; nome vazado em outline; floreio de
  compasso sob o nome; marquee com separador §.

## Motion (animação com motivo, via Anime.js)
- Floreio sob o nome se desenha como traço de compasso (stroke draw, 1,4s).
- Carimbos assentam no papel ao entrar na tela (escala 1,5→1 + giro, 420ms).
- Filete de cada seção é traçado da esquerda (scaleX, 900ms easeInOutSine).
- Rosa dos ventos gira em 240s (quase imperceptível; instrumento vivo).
- Reveal de conteúdo: fade + rise 22px, 640ms easeOutExpo, uma vez.
- Hover 180–200ms; press scale .98. `prefers-reduced-motion` e `?print=1`
  desligam tudo; sem JS, nada some da tela.

## Voz
Textos do próprio Hohnny preservados palavra por palavra; tom direto,
primeira pessoa. E-mail/LinkedIn/Lattes seguem placeholders herdados do site atual.

## Estado
Protótipo local em `~/workspace/portfolio-rebranding/index.html`. Nada publicado,
nada no GitHub. Prints v2 em `~/workspace/your_files/portfolio-rebranding-v2-*.png`.

## Símbolos em render SVG (v3, 17/12/2026)
A pedido do Hohnny, todos os motivos gráficos foram redesenhados como SVG
detalhado (gravura: metade luz/metade sombra, gradiente de latão/lacre via
`currentColor`, hachura, textura de tinta) e aplicados no protótipo sem mudar
layout, textos nem a sutileza aprovada. Assets reutilizáveis em
`~/workspace/portfolio-rebranding/assets/`, gerados parametricamente por
`gerar-simbolos.py` (mesma fonte alimenta os `<symbol>` inline do index.html,
para animação e `currentColor` continuarem funcionando):

- `compasso.svg` — rosa dos ventos de 16 pontas com graduação de instrumento
  (marcas a cada 2°, numerais a cada 30°, N/L/S/O), quadrado e triângulo
  inscritos, hachura radial, rebites e roseta central. No hero segue faint
  (opacity .42 desktop / .26 mobile) girando em 240s.
- `rosacruz.svg` — cruz de pontas alargadas com volume, rosa de 5+5 pétalas
  preenchidas, folhas e espiral central. Nav, lema e marca d'água do Contato
  (opacity .10, mesma sutileza da v2).
- `rosacruz-mini.svg` — versão simplificada (cruz + círculo + ponto) testada
  em 16/24/32/64px: lê bem em tamanho pequeno; já ligada como favicon do
  protótipo e serve como logo/avatar.
- `lua-1.svg` … `lua-5.svg` — fases com terminador, crateras e brilho de
  latão; sobre papel usam latão escuro (#8a6d24) para contraste.
- `ico-livro.svg`, `ico-engrenagem.svg`, `ico-chave.svg` — mesmo grid 96,
  mesmo peso de traço; livro com fita de lacre, engrenagem com 8 dentes de
  verdade e furos de raio, chave com trevo no aro.
- `carimbo-arquivo.svg`, `carimbo-marginalia.svg` — moldura dupla com textura
  de tinta áspera (feTurbulence + displacement); animação de assentar mantida.
- `floreio.svg` — traço de compasso com folhas terminais e losango central;
  o path principal mantém o draw-on do Anime.js.
- `marca-registro.svg` — cruz de mira de prancheta com círculo.

Folha de detalhe ampliado: `simbolos-detalhe.html` no protótipo; prints v3 em
`~/workspace/your_files/portfolio-rebranding-v3-*.png` (inclui
`-simbolos-detalhe.png`). Skills criadas para o trabalho: `logo_design`,
`icon_design_svg`, `svg_illustration_render`.
