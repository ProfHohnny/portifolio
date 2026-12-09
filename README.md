# Hohnny Barreto — Portfólio

Portfólio pessoal que reúne trabalhos de **ensino de História** e **desenvolvimento web**. O site organiza materiais de sala de aula, projetos digitais e artigos em páginas próprias.

## Conteúdo

- **Início** (index.html): apresentação, trajetória e formas de contato.
- **Sala de aula** (sala-de-aula.html): sequências didáticas, atividades e materiais de ensino.
- **Tecnologia** (tecnologia.html): projetos e sistemas desenvolvidos.
- **Artigos** (artigos.html): textos e publicações.
- **Painel** (admin.html): área administrativa para criar, editar e excluir postagens.

## Tecnologias

- HTML5, CSS3 e JavaScript.
- Bootstrap 5 para componentes e responsividade.
- Supabase para autenticação, banco de dados e armazenamento de imagens/arquivos.
- Google Fonts e bibliotecas carregadas por CDN.

O projeto é um site estático: não há etapa de compilação.

## Executar localmente

Na raiz do projeto, inicie um servidor HTTP local:

~~~bash
python -m http.server 8080
~~~

Acesse http://localhost:8080. Para testar o painel e as postagens, configure antes o projeto Supabase.

## Configuração do Supabase

Edite js/config.js com a URL do projeto e a chave pública publishable/anon:

~~~js
window.SITE_CONFIG = {
  url: "https://SEU-PROJETO.supabase.co",
  key: "SUA_CHAVE_PUBLICA"
};
~~~

A chave pública pode estar no frontend; **não coloque service-role keys, senhas ou outros segredos nesse arquivo**. Configure no Supabase as tabelas, o bucket de arquivos, autenticação e políticas de segurança (RLS) adequadas antes de publicar. O painel administrativo depende dessas permissões.

## Publicação

O site pode ser hospedado em GitHub Pages ou em outro serviço de hospedagem estática. Para GitHub Pages, selecione a branch main e a pasta /(root) em Settings → Pages.

## Estrutura

~~~text
.
├── index.html
├── sala-de-aula.html
├── tecnologia.html
├── artigos.html
├── admin.html
├── css/
│   └── style.css
├── js/
│   ├── app.js
│   └── config.js
└── img/
~~~

## Segurança e privacidade

- Nunca versione credenciais privadas ou arquivos .env.
- A chave usada no navegador deve ser somente a chave pública do Supabase.
- Restrinja operações administrativas por autenticação e políticas RLS no banco e no Storage.
- Revise os links de contato e os dados publicados antes de disponibilizar o site.

---

<p align="center"><img src="assets/bebop-space-cowboy.svg" width="520" alt="Pixel art: homenagem a Cowboy Bebop — see you, space cowboy"></p>
<p align="center"><sub>Um pequeno aceno a <em>Cowboy Bebop</em> — minha trilha sonora para construir coisas entre uma sessão e outra.</sub></p>

---

<p align="center"><img src="assets/bebop-space-cowboy.svg" width="520" alt="Arte pixel art inspirada em Cowboy Bebop"></p>
<p align="center"><sub>Um pequeno aceno a <em>Cowboy Bebop</em> — see you, space cowboy.</sub></p>
