(function(){
'use strict';

var LIBRO = window.LIBRO || {capitulos:[]};
var CAPS = LIBRO.capitulos;
var idx = {};
CAPS.forEach(function(c, i){ idx[c.id] = i; });

var PISTAS = [
  {id:'amanecer', nombre:'Camino al amanecer', desc:'Cálida y esperanzadora, para las primeras luces del relato.', src:'assets/audio/camino-al-amanecer.mp3'},
  {id:'lluvia', nombre:'Chejendé, lluvia y memoria', desc:'Íntima y nostálgica, como la lluvia sobre el pueblo natal.', src:'assets/audio/chejende-lluvia-y-memoria.mp3'},
  {id:'vigilia', nombre:'Vigilia y memoria', desc:'Serena y reflexiva, para el prólogo y los versos de la vejez.', src:'assets/audio/vigilia-y-memoria.mp3'}
];

var lienzo = document.getElementById('lienzo');
var actual = -1;

function escapa(s){
  return String(s == null ? '' : s)
    .replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');
}

function hashRotacion(str){
  var h = 0;
  for (var i=0;i<(str||'').length;i++){ h = (h*31 + str.charCodeAt(i)) | 0; }
  return ((h % 5) - 2) * 0.9;
}

/* ===== plantillas por tipo de capitulo ===== */

function tplApertura(c){
  var continuar = '';
  var ultimo = localStorage.getItem('poemario-ultimo');
  if (ultimo && idx[ultimo] != null && ultimo !== c.id){
    var capUlt = CAPS[idx[ultimo]];
    continuar = '<button class="apertura-continuar" data-ir="'+escapa(ultimo)+'">Continuar en «'+escapa(capUlt.titulo)+'»</button>';
  }
  return (
    '<div class="apertura-fondo"><img src="'+c.ilustracion_acuarela+'" alt="" loading="eager"></div>' +
    '<div class="apertura-contenido">' +
      '<img class="apertura-foto" src="'+c.foto_autor+'" alt="Fotografía de '+escapa(c.autor)+'">' +
      '<p class="apertura-eyebrow">Memorias y poemas manuscritos</p>' +
      '<h1>'+escapa(c.titulo)+'</h1>' +
      '<p class="apertura-subtitulo">'+escapa(c.subtitulo)+'</p>' +
      '<div class="apertura-lema">'+ c.lema.map(function(l){return '<span>'+escapa(l)+'</span>';}).join('') +'</div>' +
      '<p class="apertura-autor">'+escapa(c.autor)+'</p>' +
      '<div class="apertura-acciones">' +
        '<button class="boton-primario" id="btn-comenzar">Comenzar lectura</button>' +
        continuar +
      '</div>' +
    '</div>'
  );
}

function tplPreliminar(c){
  var partes = c.partes.map(function(p, i){
    var seg = ' data-seg="parte-'+i+'"';
    if (p.tipo === 'portadilla'){
      return '<div class="preliminar-portadilla"'+seg+'>'+ p.contenido.map(escapa).join('<br>') +'</div>';
    }
    if (p.tipo === 'lista'){
      return '<div class="preliminar-parte"'+seg+'><h2>'+escapa(p.titulo)+'</h2><ol class="preliminar-lista">' +
        p.items.map(function(it){
          var limpio = it.replace(/^[A-ZÑÁÉÍÓÚ]{1,2}\)\s*/,'');
          return '<li>'+escapa(limpio)+'</li>';
        }).join('') + '</ol></div>';
    }
    if (p.tipo === 'citas'){
      return '<div class="preliminar-parte"'+seg+'><h2>'+escapa(p.titulo)+'</h2>' +
        p.contenido.map(function(l){ return '<p class="prosa-parrafo" style="text-indent:0">'+escapa(l)+'</p>'; }).join('') +
      '</div>';
    }
    return '<div class="preliminar-parte"'+seg+'>' +
      (p.titulo ? '<h2>'+escapa(p.titulo)+'</h2>' : '') +
      p.contenido.map(function(l){ return '<p class="prosa-parrafo" style="text-indent:0">'+escapa(l)+'</p>'; }).join('') +
    '</div>';
  }).join('');
  return (
    '<p class="cap-eyebrow">Antes de comenzar</p>' +
    '<h1 class="cap-titulo" data-seg="titulo">'+escapa(c.titulo)+'</h1>' +
    partes
  );
}

function tplPrologo(c){
  var parrafos = c.parrafos.map(function(t, i){ return '<p class="prologo-parrafo" data-seg="parrafo-'+i+'">'+escapa(t)+'</p>'; }).join('');
  return (
    '<p class="cap-eyebrow">Palabras de Ramón</p>' +
    '<h1 class="cap-titulo" data-seg="titulo">'+escapa(c.titulo)+'</h1>' +
    parrafos
  );
}

function tplRecortes(lista){
  if (!lista || !lista.length) return '';
  return lista.map(function(im){
    var rot = hashRotacion(im.src || im.descripcion);
    return (
      '<figure class="recorte">' +
        '<div class="recorte-marco" style="transform:rotate('+rot.toFixed(2)+'deg)">' +
          '<img src="'+im.src+'" alt="'+escapa(im.descripcion)+'" loading="lazy">' +
        '</div>' +
        (im.descripcion ? '<figcaption class="recorte-caption">'+escapa(im.descripcion)+'</figcaption>' : '') +
        (im.texto_acompanante ? '<div class="recorte-texto">"'+escapa(im.texto_acompanante)+'"</div>' : '') +
      '</figure>'
    );
  }).join('');
}

function tplPoema(c){
  var imgs = c.imagenes || {};
  var estrofas = (c.estrofas || []).map(function(e){
    var versos = e.versos.map(function(v){ return '<p class="verso">'+escapa(v)+'</p>'; }).join('');
    var seg = 'estrofa-'+(e.numero || '');
    return '<div class="estrofa" data-seg="'+escapa(seg.replace(/-$/,''))+'">' + (e.numero ? '<span class="estrofa-numero">'+escapa(e.numero)+'</span>' : '') + versos + '</div>';
  }).join('');
  var cierre = '';
  if (c.firma || c.lugar_fecha){
    cierre = '<div class="cap-cierre" data-seg="cierre">' +
      (c.firma ? '<span class="cap-firma">'+escapa(c.firma)+'</span>' : '') +
      (c.lugar_fecha ? '<span class="cap-lugar-fecha">'+escapa(c.lugar_fecha)+'</span>' : '') +
    '</div>';
  }
  return (
    '<p class="cap-eyebrow">'+escapa(c.seccion || 'Poema')+ (c.folio ? ' <span class="folio">· folio '+escapa(c.folio)+'</span>' : '') +'</p>' +
    '<h1 class="cap-titulo" data-seg="titulo">'+escapa(c.titulo)+'</h1>' +
    (c.epigrafe ? '<p class="cap-epigrafe" data-seg="epigrafe">'+escapa(c.epigrafe)+'</p>' : '') +
    tplRecortes(imgs.antes) +
    estrofas +
    tplRecortes(imgs.despues) +
    cierre
  );
}

function tplProsa(c){
  var imgs = c.imagenes || {};
  var parrafos = (c.parrafos || []).map(function(t, i){ return '<p class="prosa-parrafo" data-seg="parrafo-'+i+'">'+escapa(t)+'</p>'; }).join('');
  return (
    '<p class="cap-eyebrow">'+escapa(c.seccion || 'Documento')+(c.folio ? ' <span class="folio">· folio '+escapa(c.folio)+'</span>' : '')+'</p>' +
    '<h1 class="cap-titulo" data-seg="titulo">'+escapa(c.titulo)+'</h1>' +
    tplRecortes(imgs.antes) +
    parrafos +
    tplRecortes(imgs.despues)
  );
}

function tplDocumento(c){
  var imgs = c.imagenes || {};
  var filas = (c.filas || []).map(function(f){
    var m = f.match(/^([A-ZÑÁÉÍÓÚ.\-]{2,}|\d[\d.]*)\s*[:\-]?\s*(.*)$/);
    if (m && m[2]) {
      return '<div class="documento-fila"><span class="documento-marca">'+escapa(m[1])+'</span><span>'+escapa(m[2])+'</span></div>';
    }
    return '<div class="documento-fila"><span>'+escapa(f)+'</span></div>';
  }).join('');
  return (
    '<p class="cap-eyebrow">'+escapa(c.seccion || 'Documento')+(c.folio ? ' <span class="folio">· folio '+escapa(c.folio)+'</span>' : '')+'</p>' +
    '<h1 class="cap-titulo" data-seg="titulo">'+escapa(c.titulo)+'</h1>' +
    tplRecortes(imgs.antes) +
    '<div data-seg="contenido">'+filas+'</div>' +
    tplRecortes(imgs.despues)
  );
}

function tplEstampa(c){
  return '<div class="estampa">' + tplRecortes([c]) + '</div>';
}

function tplCierrePortada(c){
  return (
    '<div class="cierre-fondo"><img src="'+c.ilustracion_acuarela+'" alt="" loading="lazy"></div>' +
    '<div class="cierre-contenido">' +
      '<p class="cierre-eyebrow">'+escapa(c.eyebrow)+'</p>' +
      '<h1 class="cierre-titulo">'+escapa(c.titulo)+'</h1>' +
      '<p class="cierre-lema">'+ c.lema.map(escapa).join('<br>') +'</p>' +
      '<p class="cierre-autor">'+escapa(c.autor)+'</p>' +
    '</div>'
  );
}

function tplCierreContraportada(c){
  return (
    '<p class="cap-eyebrow">'+escapa(c.eyebrow)+'</p>' +
    c.sinopsis.map(function(p){ return '<p class="cierre-sinopsis">'+p+'</p>'; }).join('') +
    '<p class="cap-epigrafe" style="text-align:center">'+escapa(c.lema)+'</p>' +
    '<p class="cierre-bio">'+escapa(c.bio)+'</p>' +
    '<a class="cierre-descarga" href="'+c.descarga_pdf+'" download>' +
      '<svg viewBox="0 0 24 24"><path d="M12 3v13m0 0l-5-5m5 5l5-5M4 21h16"/></svg>' +
      '<span>Descargar el libro completo en PDF</span>' +
    '</a>'
  );
}

function contenidoDe(c){
  switch(c.tipo){
    case 'apertura': return tplApertura(c);
    case 'preliminar': return tplPreliminar(c);
    case 'prologo': return tplPrologo(c);
    case 'poema': return tplPoema(c);
    case 'prosa': return tplProsa(c);
    case 'documento': return tplDocumento(c);
    case 'estampa': return tplEstampa(c);
    case 'cierre-portada': return tplCierrePortada(c);
    case 'cierre-contraportada': return tplCierreContraportada(c);
    default: return '';
  }
}

/* ===== boton "escuchar este capitulo" ===== */

function tplEscuchar(c){
  return (
    '<button class="btn-escuchar" id="btn-escuchar" data-cap="'+escapa(c.id)+'">' +
      '<svg viewBox="0 0 24 24"><path d="M4 9v6h4l5 5V4L8 9H4z"/></svg>' +
      '<span>Escuchar con la voz de Ramón</span>' +
    '</button>'
  );
}

/* ===== navegacion inferior ===== */

function tplNav(i){
  var total = CAPS.length;
  var anterior = i > 0 ? CAPS[i-1] : null;
  var siguiente = i < total-1 ? CAPS[i+1] : null;
  if (!anterior && !siguiente) return '';
  var html = '<nav class="cap-nav">';
  html += anterior ?
    '<button class="cap-nav-btn anterior" data-ir="'+escapa(anterior.id)+'"><span class="rotulo">← Anterior</span><span class="titulo-vecino">'+escapa(anterior.titulo || 'Portada')+'</span></button>' :
    '<span></span>';
  html += siguiente ?
    '<button class="cap-nav-btn siguiente" data-ir="'+escapa(siguiente.id)+'"><span class="rotulo">Siguiente →</span><span class="titulo-vecino">'+escapa(siguiente.titulo || '')+'</span></button>' :
    '<span></span>';
  html += '</nav>';
  html += '<p class="cap-progreso">Capítulo '+i+' de '+(total-1)+'</p>';
  return html;
}

/* ===== render principal ===== */

function render(i, opciones){
  opciones = opciones || {};
  if (i < 0 || i >= CAPS.length) return;
  var c = CAPS[i];
  actual = i;

  var envoltura = document.createElement('div');
  var narrable = c.tipo !== 'apertura' && c.tipo !== 'cierre-portada' && c.tipo !== 'cierre-contraportada';
  if (c.tipo === 'apertura'){
    envoltura.id = 'apertura';
    envoltura.innerHTML = contenidoDe(c);
  } else if (c.tipo === 'cierre-portada'){
    envoltura.id = 'cierre-portada';
    envoltura.innerHTML = contenidoDe(c) + tplNav(i);
  } else {
    envoltura.className = 'capitulo';
    if (c.tipo === 'cierre-contraportada') envoltura.id = 'cierre-contraportada';
    envoltura.innerHTML = (narrable ? tplEscuchar(c) : '') + contenidoDe(c) + tplNav(i);
  }
  envoltura.classList.add('entrando');

  lienzo.innerHTML = '';
  lienzo.appendChild(envoltura);
  window.scrollTo(0,0);

  if (narrable){
    if (capActivoNarrador && capActivoNarrador !== c.id) ocultarNarrador();
    prepararEscucha(c, envoltura);
  } else {
    ocultarNarrador();
  }

  document.getElementById('barra-titulo').textContent = c.tipo === 'apertura' ? '' : (c.titulo || '');
  var pct = CAPS.length > 1 ? i/(CAPS.length-1) : 0;
  document.getElementById('barra-progreso').style.transform = 'scaleX('+pct+')';

  if (c.tipo !== 'apertura'){
    localStorage.setItem('poemario-ultimo', c.id);
  }

  actualizarTocActivo(c.id);

  if (!opciones.sinHash){
    history.pushState({i:i}, '', '#'+c.id);
  }
}

function irA(id, sinHash){
  var i = idx[id];
  if (i == null) return;
  render(i, {sinHash: sinHash});
}

function alCambiarHash(){
  var id = location.hash.replace('#','');
  var i = id && idx[id] != null ? idx[id] : 0;
  if (i === actual) return;
  render(i, {sinHash:true});
}
window.addEventListener('popstate', alCambiarHash);
window.addEventListener('hashchange', alCambiarHash);

lienzo.addEventListener('click', function(e){
  var boton = e.target.closest('[data-ir]');
  if (boton){ irA(boton.getAttribute('data-ir')); }
  if (e.target.id === 'btn-comenzar'){ irA(CAPS[1].id); }
});

/* ===== barra superior: ocultar al bajar, mostrar al subir ===== */

var barra = document.getElementById('barra');
var ultimoScroll = 0;
window.addEventListener('scroll', function(){
  var y = window.scrollY;
  if (actual === 0){ barra.classList.remove('escondida'); ultimoScroll = y; return; }
  if (y > ultimoScroll + 6 && y > 80){ barra.classList.add('escondida'); }
  else if (y < ultimoScroll - 6){ barra.classList.remove('escondida'); }
  ultimoScroll = y;
}, {passive:true});

/* ===== tabla de contenidos ===== */

var tocLista = document.getElementById('toc-lista');
(function construirToc(){
  var grupos = [
    {titulo:'Preliminares', filtro:function(c){ return c.tipo==='preliminar'; }},
    {titulo:'Prólogo', filtro:function(c){ return c.tipo==='prologo'; }},
    {titulo:'Poemas — Primera parte', filtro:function(c){ return c.seccion==='Primera parte'; }},
    {titulo:'Poemas — Segunda parte', filtro:function(c){ return c.seccion==='Segunda parte'; }},
    {titulo:'Cierre', filtro:function(c){ return c.tipo==='cierre-portada' || c.tipo==='cierre-contraportada'; }}
  ];
  var html = '';
  grupos.forEach(function(g){
    var items = CAPS.filter(g.filtro);
    if (!items.length) return;
    html += '<div class="toc-grupo-titulo">'+escapa(g.titulo)+'</div>';
    items.forEach(function(c){
      html += '<button class="toc-item" data-ir="'+escapa(c.id)+'" data-id="'+escapa(c.id)+'">' +
        '<span>'+escapa(c.titulo)+'</span>' +
        (c.folio ? '<span class="folio">f.'+escapa(c.folio)+'</span>' : '') +
      '</button>';
    });
  });
  tocLista.innerHTML = html;
})();

function actualizarTocActivo(id){
  var botones = tocLista.querySelectorAll('.toc-item');
  botones.forEach(function(b){ b.classList.toggle('activo', b.getAttribute('data-id') === id); });
}

var toc = document.getElementById('toc');
var tocFondo = document.getElementById('toc-fondo');
function abrirToc(){ toc.classList.add('visible'); tocFondo.classList.add('visible'); document.getElementById('btn-toc').setAttribute('aria-expanded','true'); }
function cerrarToc(){ toc.classList.remove('visible'); tocFondo.classList.remove('visible'); document.getElementById('btn-toc').setAttribute('aria-expanded','false'); }
document.getElementById('btn-toc').addEventListener('click', abrirToc);
document.getElementById('btn-toc-cerrar').addEventListener('click', cerrarToc);
tocFondo.addEventListener('click', cerrarToc);
tocLista.addEventListener('click', function(e){
  var boton = e.target.closest('[data-ir]');
  if (boton){ irA(boton.getAttribute('data-ir')); cerrarToc(); }
});
document.getElementById('toc-portada').addEventListener('click', function(){
  irA('apertura');
  cerrarToc();
});

/* ===== tema: dia / sepia / noche ===== */

var TEMAS = ['dia','sepia','noche'];
var ICONOS = {
  dia:'<circle cx="12" cy="12" r="4.5"/><path d="M12 2v3M12 19v3M4.2 4.2l2.1 2.1M17.7 17.7l2.1 2.1M2 12h3M19 12h3M4.2 19.8l2.1-2.1M17.7 6.3l2.1-2.1"/>',
  sepia:'<path d="M12 3a9 9 0 100 18c-2.5-2-4-5-4-9s1.5-7 4-9z" fill="currentColor" stroke="none"/><circle cx="12" cy="12" r="9"/>',
  noche:'<path d="M20 14.5A8.5 8.5 0 119.5 4a7 7 0 0010.5 10.5z"/>'
};
function temaActual(){ return document.documentElement.getAttribute('data-theme') || 'dia'; }
function aplicarTema(t){
  document.documentElement.setAttribute('data-theme', t);
  localStorage.setItem('poemario-tema', t);
  document.getElementById('icono-tema').innerHTML = ICONOS[t];
}
aplicarTema(temaActual());
document.getElementById('btn-tema').addEventListener('click', function(){
  var i = TEMAS.indexOf(temaActual());
  aplicarTema(TEMAS[(i+1) % TEMAS.length]);
});

/* ===== tamaño de letra ===== */

var ESCALAS = [0.92, 1, 1.1, 1.22, 1.36];
function escalaActual(){
  var v = parseFloat(getComputedStyle(document.documentElement).getPropertyValue('--escala')) || 1;
  var cercano = ESCALAS.reduce(function(p,c){ return Math.abs(c-v) < Math.abs(p-v) ? c : p; });
  return ESCALAS.indexOf(cercano);
}
function fijarEscala(i){
  i = Math.max(0, Math.min(ESCALAS.length-1, i));
  document.documentElement.style.setProperty('--escala', ESCALAS[i]);
  localStorage.setItem('poemario-escala', ESCALAS[i]);
}
document.getElementById('letra-mas').addEventListener('click', function(){ fijarEscala(escalaActual()+1); });
document.getElementById('letra-menos').addEventListener('click', function(){ fijarEscala(escalaActual()-1); });

/* ===== musica ambiente ===== */

var audio = document.getElementById('audio');
var pistaActiva = null;
var panelMusica = document.getElementById('musica');
var musicaFondo = document.getElementById('musica-fondo');
var pistasEl = document.getElementById('pistas');

pistasEl.innerHTML = PISTAS.map(function(p){
  return '<div class="pista" data-pista="'+p.id+'">' +
    '<button class="pista-play" data-play="'+p.id+'" aria-label="Reproducir '+escapa(p.nombre)+'">' +
      '<svg viewBox="0 0 24 24"><path d="M6 4l14 8-14 8V4z"/></svg>' +
    '</button>' +
    '<div class="pista-info"><div class="pista-nombre">'+escapa(p.nombre)+'</div><div class="pista-desc">'+escapa(p.desc)+'</div></div>' +
  '</div>';
}).join('');

function iconoPlay(){ return '<svg viewBox="0 0 24 24"><path d="M6 4l14 8-14 8V4z"/></svg>'; }
function iconoPausa(){ return '<svg viewBox="0 0 24 24"><path d="M6 4h4v16H6zM14 4h4v16h-4z"/></svg>'; }

function marcarPistaActiva(){
  pistasEl.querySelectorAll('.pista').forEach(function(el){
    var esActiva = el.getAttribute('data-pista') === pistaActiva && !audio.paused;
    el.classList.toggle('activa', el.getAttribute('data-pista') === pistaActiva);
    var btn = el.querySelector('.pista-play');
    btn.innerHTML = esActiva ? iconoPausa() : iconoPlay();
  });
}

pistasEl.addEventListener('click', function(e){
  var btn = e.target.closest('[data-play]');
  if (!btn) return;
  var id = btn.getAttribute('data-play');
  var pista = PISTAS.filter(function(p){ return p.id === id; })[0];
  if (!pista) return;
  if (pistaActiva === id && !audio.paused){
    audio.pause();
  } else {
    if (pistaActiva !== id){
      audio.src = pista.src;
      pistaActiva = id;
      localStorage.setItem('poemario-pista', id);
    }
    audio.play().catch(function(){});
  }
  marcarPistaActiva();
});
audio.addEventListener('play', marcarPistaActiva);
audio.addEventListener('pause', marcarPistaActiva);

var volumenGuardado = parseFloat(localStorage.getItem('poemario-volumen'));
audio.volume = isNaN(volumenGuardado) ? 0.5 : volumenGuardado;
var volumenInput = document.getElementById('volumen');
volumenInput.value = audio.volume;
volumenInput.addEventListener('input', function(){
  audio.volume = parseFloat(volumenInput.value);
  localStorage.setItem('poemario-volumen', audio.volume);
});

function abrirMusica(){ panelMusica.classList.add('visible'); musicaFondo.classList.add('visible'); }
function cerrarMusica(){ panelMusica.classList.remove('visible'); musicaFondo.classList.remove('visible'); }
document.getElementById('btn-musica').addEventListener('click', function(){
  panelMusica.classList.contains('visible') ? cerrarMusica() : abrirMusica();
});
musicaFondo.addEventListener('click', cerrarMusica);

/* ===== narracion: disponibilidad, reproduccion, resaltado ===== */

var audioNar = document.getElementById('audio-narracion');
var narrador = document.getElementById('narrador');
var narradorPlay = document.getElementById('narrador-play');
var narradorRelleno = document.getElementById('narrador-relleno');
var narradorBarra = document.getElementById('narrador-barra');
var narradorT0 = document.getElementById('narrador-t0');
var narradorT1 = document.getElementById('narrador-t1');
var narradorVel = document.getElementById('narrador-vel');
var narradorTitulo = document.getElementById('narrador-titulo');

var cacheDisponibilidad = {};
var timingCap = null;
var capActivoNarrador = null;
var contenedorActivo = null;
var segActivo = null;
var VELOCIDADES = [1, 1.15, 1.3, 0.85];
var velIdx = 0;

function formatoTiempo(s){
  s = Math.max(0, Math.round(s));
  var m = Math.floor(s/60), r = s%60;
  return m+':'+(r<10?'0':'')+r;
}

function prepararEscucha(c, envoltura){
  var boton = envoltura.querySelector('#btn-escuchar');
  if (!boton) return;
  contenedorActivo = envoltura;
  if (cacheDisponibilidad[c.id] === false) return;
  if (cacheDisponibilidad[c.id] === true){ boton.classList.add('disponible'); return; }
  fetch('assets/audiolibro/'+c.id+'/timing.json').then(function(r){
    if (!r.ok) throw 0;
    return r.json();
  }).then(function(data){
    cacheDisponibilidad[c.id] = true;
    if (contenedorActivo === envoltura){ boton.classList.add('disponible'); }
    if (capActivoNarrador === c.id){ timingCap = data; }
  }).catch(function(){ cacheDisponibilidad[c.id] = false; });
}

lienzo.addEventListener('click', function(e){
  var boton = e.target.closest('#btn-escuchar');
  if (boton){ activarNarracion(boton.getAttribute('data-cap')); }
});

function activarNarracion(capId){
  var c = CAPS[idx[capId]];
  if (capActivoNarrador !== capId){
    capActivoNarrador = capId;
    audioNar.src = 'assets/audiolibro/'+capId+'/capitulo.mp3';
    audioNar.playbackRate = VELOCIDADES[velIdx];
    narradorTitulo.textContent = (c.titulo || 'Voz de Ramón López');
    timingCap = null;
    fetch('assets/audiolibro/'+capId+'/timing.json').then(function(r){ return r.json(); }).then(function(d){ timingCap = d; });
  }
  narrador.classList.add('visible');
  document.body.classList.add('narrando');
  audioNar.play().catch(function(){});
}

function ocultarNarrador(){
  audioNar.pause();
  narrador.classList.remove('visible');
  document.body.classList.remove('narrando');
  capActivoNarrador = null;
  timingCap = null;
  limpiarResaltado();
}

document.getElementById('narrador-cerrar').addEventListener('click', ocultarNarrador);

narradorPlay.addEventListener('click', function(){
  if (audioNar.paused) audioNar.play().catch(function(){});
  else audioNar.pause();
});
audioNar.addEventListener('play', function(){ narradorPlay.innerHTML = iconoPausa(); });
audioNar.addEventListener('pause', function(){ narradorPlay.innerHTML = iconoPlay(); });
audioNar.addEventListener('ended', function(){
  limpiarResaltado();
  var i = idx[capActivoNarrador];
  if (i != null && i < CAPS.length-1 && CAPS[i+1].tipo !== 'apertura'){
    var siguienteId = CAPS[i+1].id;
    irA(siguienteId);
    setTimeout(function(){ activarNarracion(siguienteId); }, 250);
  } else {
    ocultarNarrador();
  }
});

audioNar.addEventListener('loadedmetadata', function(){
  narradorT1.textContent = formatoTiempo(audioNar.duration);
});
audioNar.addEventListener('timeupdate', function(){
  narradorT0.textContent = formatoTiempo(audioNar.currentTime);
  if (audioNar.duration){
    narradorRelleno.style.width = (audioNar.currentTime/audioNar.duration*100)+'%';
  }
  actualizarResaltado(audioNar.currentTime);
});
narradorBarra.addEventListener('click', function(e){
  var rect = narradorBarra.getBoundingClientRect();
  var pct = (e.clientX - rect.left) / rect.width;
  if (audioNar.duration) audioNar.currentTime = pct * audioNar.duration;
});
narradorVel.addEventListener('click', function(){
  velIdx = (velIdx+1) % VELOCIDADES.length;
  audioNar.playbackRate = VELOCIDADES[velIdx];
  narradorVel.textContent = VELOCIDADES[velIdx]+'×';
});

function limpiarResaltado(){
  if (segActivo) segActivo.classList.remove('leyendo');
  segActivo = null;
}

function actualizarResaltado(t){
  if (!timingCap || !contenedorActivo) return;
  var marcas = timingCap.segmentos;
  var m = null;
  for (var i=0;i<marcas.length;i++){
    if (t >= marcas[i].inicio && t < marcas[i].fin){ m = marcas[i]; break; }
  }
  if (!m){ limpiarResaltado(); return; }
  if (segActivo && segActivo.getAttribute('data-seg') === m.seg) return;
  limpiarResaltado();
  var el = contenedorActivo.querySelector('[data-seg="'+m.seg+'"]');
  if (el){
    el.classList.add('leyendo');
    segActivo = el;
    var reducido = matchMedia('(prefers-reduced-motion: reduce)').matches;
    var rect = el.getBoundingClientRect();
    if (rect.top < 90 || rect.bottom > innerHeight - 90){
      el.scrollIntoView({behavior: reducido ? 'auto' : 'smooth', block:'center'});
    }
  }
}

lienzo.addEventListener('click', function(e){
  if (!document.body.classList.contains('narrando') || !timingCap || !contenedorActivo) return;
  var el = e.target.closest('[data-seg]');
  if (!el || !contenedorActivo.contains(el)) return;
  var segId = el.getAttribute('data-seg');
  var marca = null;
  for (var i=0;i<timingCap.segmentos.length;i++){
    if (timingCap.segmentos[i].seg === segId){ marca = timingCap.segmentos[i]; break; }
  }
  if (!marca) return;
  audioNar.currentTime = marca.inicio;
  if (audioNar.paused) audioNar.play().catch(function(){});
});

/* ===== gestos y teclado ===== */

document.addEventListener('keydown', function(e){
  if (['INPUT','TEXTAREA'].indexOf(document.activeElement.tagName) !== -1) return;
  if (e.key === 'ArrowRight' && actual < CAPS.length-1) irA(CAPS[actual+1].id);
  if (e.key === 'ArrowLeft' && actual > 0) irA(CAPS[actual-1].id);
  if (e.key === 'Escape'){ cerrarToc(); cerrarMusica(); }
});

var tX = 0, tY = 0;
lienzo.addEventListener('touchstart', function(e){
  tX = e.changedTouches[0].clientX; tY = e.changedTouches[0].clientY;
}, {passive:true});
lienzo.addEventListener('touchend', function(e){
  if (actual === 0) return;
  var dX = e.changedTouches[0].clientX - tX;
  var dY = e.changedTouches[0].clientY - tY;
  if (Math.abs(dX) > 70 && Math.abs(dY) < 60){
    if (dX < 0 && actual < CAPS.length-1) irA(CAPS[actual+1].id);
    if (dX > 0 && actual > 0) irA(CAPS[actual-1].id);
  }
}, {passive:true});

/* ===== arranque ===== */

var idInicial = location.hash.replace('#','');
if (!idInicial){
  var ultimoGuardado = localStorage.getItem('poemario-ultimo');
  if (ultimoGuardado && idx[ultimoGuardado] != null) idInicial = ultimoGuardado;
}
var iInicial = idInicial && idx[idInicial] != null ? idx[idInicial] : 0;
render(iInicial, {sinHash:true});
history.replaceState({i:iInicial}, '', iInicial === 0 ? location.pathname : '#'+CAPS[iInicial].id);

})();
