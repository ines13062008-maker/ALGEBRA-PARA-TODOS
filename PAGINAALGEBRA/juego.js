// Motor compartido de los temas 2 y 3.
// Cada página define window.PREGUNTAS: [pregunta, [correcta, otra, otra, otra], explicación]
(function () {
  'use strict';

  // Animación suave al llegar a cada sección
  if ('IntersectionObserver' in window) {
    const observador = new IntersectionObserver(function (entradas) {
      entradas.forEach(function (e) {
        if (e.isIntersecting) {
          e.target.classList.add('aparece');
          observador.unobserve(e.target);
        }
      });
    });
    document.querySelectorAll('.bloque > .contenedor').forEach(function (s) { observador.observe(s); });
  }

  // Muestra la imagen de Wyndor solo si el archivo existe
  const imagen = document.querySelector('.contenedor-grafico img');
  if (imagen) {
    const mostrar = function () {
      imagen.hidden = false;
      const aviso = document.querySelector('.pendiente-imagen');
      if (aviso) aviso.hidden = true;
    };
    if (imagen.complete && imagen.naturalWidth) mostrar();
    else imagen.addEventListener('load', mostrar);
  }

  const juego = document.querySelector('.juego');
  if (!juego || !window.PREGUNTAS) return;

  const el = function (nombre) { return juego.querySelector('[data-j="' + nombre + '"]'); };
  const total = window.PREGUNTAS.length;
  let orden, actual, aciertos;

  function mezclar(lista) {
    const copia = lista.slice();
    for (let i = copia.length - 1; i > 0; i--) {
      const j = Math.floor(Math.random() * (i + 1));
      [copia[i], copia[j]] = [copia[j], copia[i]];
    }
    return copia;
  }

  function iniciar() {
    orden = mezclar(window.PREGUNTAS);
    actual = 0;
    aciertos = 0;
    el('inicio').hidden = true;
    el('final').hidden = true;
    el('partida').hidden = false;
    pintar();
  }

  function pintar() {
    const [pregunta, opciones, explicacion] = orden[actual];
    el('contador').textContent = 'Pregunta ' + (actual + 1) + ' de ' + total + ' · Aciertos: ' + aciertos;
    el('barra').style.width = (actual / total * 100) + '%';
    el('pregunta').textContent = pregunta;
    el('retro').textContent = '';
    el('siguiente').hidden = true;
    el('opciones').textContent = '';

    mezclar(opciones).forEach(function (texto) {
      const boton = document.createElement('button');
      boton.type = 'button';
      boton.textContent = texto;
      boton.addEventListener('click', function () { responder(boton, opciones[0], explicacion); });
      el('opciones').appendChild(boton);
    });
  }

  function responder(elegido, correcta, explicacion) {
    const bien = elegido.textContent === correcta;
    if (bien) aciertos++;
    el('opciones').querySelectorAll('button').forEach(function (b) {
      b.disabled = true;
      if (b.textContent === correcta) b.classList.add('correcta');
    });
    if (!bien) elegido.classList.add('incorrecta');
    el('retro').textContent = (bien ? '✅ ¡Correcto! ' : '❌ Incorrecto. ') + explicacion;
    el('contador').textContent = 'Pregunta ' + (actual + 1) + ' de ' + total + ' · Aciertos: ' + aciertos;
    el('barra').style.width = ((actual + 1) / total * 100) + '%';
    el('siguiente').textContent = actual === total - 1 ? 'Ver resultado' : 'Siguiente';
    el('siguiente').hidden = false;
  }

  function avanzar() {
    actual++;
    if (actual < total) { pintar(); return; }
    const porcentaje = Math.round(aciertos / total * 100);
    el('partida').hidden = true;
    el('final').hidden = false;
    el('puntaje').textContent = aciertos + ' / ' + total;
    el('mensaje').textContent = porcentaje + ' %. ' + (
      porcentaje >= 90 ? '🏆 ¡Excelente! Dominas el tema.' :
      porcentaje >= 70 ? '👏 ¡Muy bien! Repasa los detalles que fallaste.' :
      porcentaje >= 50 ? '📘 Vas por buen camino. Revisa los ejemplos resueltos.' :
                         '💪 Vuelve a leer el tema e inténtalo otra vez.');
  }

  el('iniciar').addEventListener('click', iniciar);
  el('repetir').addEventListener('click', iniciar);
  el('siguiente').addEventListener('click', avanzar);
})();
