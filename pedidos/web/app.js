// Página de la demo: pide las tiendas a la API, muestra el pedido sugerido y registra visitas.
// Todo el texto se escribe con textContent y no con innerHTML, para que un código de
// producto escrito con <script> se vea como texto y no se ejecute.
const CATALOGO = {
  A01: 'Arroz Diana 500 g (paca x 25)',
  A02: 'Arroz Roa 500 g (paca x 25)',
  C01: 'Aceite Premier 1000 ml',
  C02: 'Aceite Premier 3000 ml',
  L01: 'Leche entera 1100 ml (paca x 6)',
  G01: 'Galletas Saltín Noel (caja x 12)',
};

let tiendas = [];
let actual = null;
let lineas = [];

const $ = (id) => document.getElementById(id);

function fila(celdas, clase) {
  const tr = document.createElement('tr');
  if (clase) tr.className = clase;
  for (const [texto, claseCelda] of celdas) {
    const td = document.createElement('td');
    td.textContent = texto;
    if (claseCelda) td.className = claseCelda;
    tr.append(td);
  }
  return tr;
}

function nombre(sku) {
  return CATALOGO[sku.trim().toUpperCase()] || 'Producto fuera del catálogo de prueba';
}

function mostrarTienda(tienda) {
  actual = tienda.id;
  for (const boton of $('tiendas').children) {
    boton.classList.toggle('activa', boton.dataset.id === tienda.id);
  }
  $('titulo').textContent = 'Pedido sugerido · ' + tienda.nombre;

  const cuerpo = $('sugerido');
  cuerpo.replaceChildren();
  const hay = tienda.sugerido && Object.keys(tienda.sugerido).length > 0;
  $('tabla-sugerido').hidden = !hay;
  $('sin-sugerencia').hidden = hay;
  $('sin-sugerencia').textContent = tienda.mensaje || '';
  if (hay) {
    for (const [sku, cantidad] of Object.entries(tienda.sugerido)) {
      cuerpo.append(fila([[nombre(sku)], [sku], [String(cantidad), 'num']]));
    }
  }

  const visitas = $('visitas');
  visitas.replaceChildren();
  const total = tienda.visitas.length;
  if (total === 0) {
    visitas.append(fila([['—'], ['Sin visitas: es una tienda nueva']]));
  }
  tienda.visitas.forEach((visita, i) => {
    const texto = Object.entries(visita).map(([sku, c]) => `${sku}: ${c}`).join(' · ') || '(nada)';
    const etiqueta = i === total - 1 ? `${i + 1} (la más reciente)` : String(i + 1);
    visitas.append(fila([[etiqueta], [texto]], i < total - 3 ? 'vieja' : ''));
  });
}

function pintarTiendas() {
  const lista = $('tiendas');
  lista.replaceChildren();
  for (const tienda of tiendas) {
    const boton = document.createElement('button');
    boton.type = 'button';
    boton.dataset.id = tienda.id;
    boton.textContent = tienda.nombre;
    const detalle = document.createElement('small');
    detalle.textContent = `${tienda.visitas.length} visitas`;
    boton.append(detalle);
    boton.addEventListener('click', () => { lineas = []; pintarLineas(); avisar('', ''); mostrarTienda(tienda); });
    lista.append(boton);
  }
}

async function cargar() {
  const respuesta = await fetch('/api/tiendas');
  tiendas = await respuesta.json();
  pintarTiendas();
  mostrarTienda(tiendas.find((t) => t.id === actual) || tiendas[0]);
}

function avisar(texto, clase) {
  $('mensaje').textContent = texto;
  $('mensaje').className = clase;
}

function pintarLineas() {
  const lista = $('lineas');
  lista.replaceChildren();
  for (const [sku, cantidad] of lineas) {
    const li = document.createElement('li');
    li.textContent = `${sku}: ${cantidad} — ${nombre(sku)}`;
    lista.append(li);
  }
}

// La cantidad se envía tal como se escribió: un número va como número (2.5 o -1 incluidos)
// y lo demás como texto. Así la API, y no la página, decide qué es válido.
function valorJson(texto) {
  const limpio = texto.trim();
  if (/^-?\d+(\.\d+)?$/.test(limpio) || limpio === 'true' || limpio === 'false') return limpio;
  return JSON.stringify(limpio);
}

$('formulario').addEventListener('submit', (evento) => {
  evento.preventDefault();
  const sku = $('sku').value;
  const cantidad = $('cantidad').value;
  if (!sku.trim() || !cantidad.trim()) {
    avisar('Escribe el código y la cantidad', 'error');
    return;
  }
  lineas.push([sku, cantidad]);
  pintarLineas();
  avisar('', '');
  $('sku').value = '';
  $('cantidad').value = '';
  $('sku').focus();
});

$('guardar').addEventListener('click', async () => {
  if (lineas.length === 0) {
    avisar('Agrega al menos un producto', 'error');
    return;
  }
  // El cuerpo se arma a mano para que, si el mismo producto se agregó dos veces,
  // la API lo vea y lo rechace (un objeto de JavaScript se quedaría solo con el último).
  const cuerpo = '{' + lineas.map(([s, c]) => `${JSON.stringify(s)}: ${valorJson(c)}`).join(', ') + '}';
  const respuesta = await fetch(`/api/tiendas/${encodeURIComponent(actual)}/visitas`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: cuerpo,
  });
  const datos = await respuesta.json();
  if (respuesta.ok) {
    lineas = [];
    pintarLineas();
    avisar('Visita guardada: el pedido sugerido se recalculó', 'ok');
    await cargar();
  } else {
    avisar(datos.error, 'error');
  }
});

for (const sku of Object.keys(CATALOGO)) {
  const opcion = document.createElement('option');
  opcion.value = sku;
  opcion.textContent = CATALOGO[sku];
  $('catalogo').append(opcion);
}

cargar();
