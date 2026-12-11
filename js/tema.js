// Modo papel / modo tinta, com a escolha guardada no navegador.
(function () {
  var salvo = null;
  try { salvo = localStorage.getItem('tema'); } catch (e) {}
  if (salvo === 'tinta' || salvo === 'papel') {
    document.documentElement.setAttribute('data-theme', salvo);
  } else if (window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches) {
    document.documentElement.setAttribute('data-theme', 'tinta');
  }
  function rotulo() {
    var escuro = document.documentElement.getAttribute('data-theme') === 'tinta';
    document.querySelectorAll('.btn-tema').forEach(function (b) {
      b.textContent = escuro ? 'Modo papel' : 'Modo tinta';
      b.setAttribute('aria-pressed', escuro ? 'true' : 'false');
    });
  }
  document.addEventListener('DOMContentLoaded', function () {
    rotulo();
    document.querySelectorAll('.btn-tema').forEach(function (b) {
      b.addEventListener('click', function () {
        var escuro = document.documentElement.getAttribute('data-theme') === 'tinta';
        var novo = escuro ? 'papel' : 'tinta';
        document.documentElement.setAttribute('data-theme', novo);
        try { localStorage.setItem('tema', novo); } catch (e) {}
        rotulo();
      });
    });
  });
})();
