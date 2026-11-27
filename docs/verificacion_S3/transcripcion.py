# Transcripción de la entrevista simulada (cliente simulado con IA). Fuente única de las citas.
GUION = [
    'Cuénteme cómo es un día normal tomando pedidos en la ruta, desde que sale hasta que el pedido llega a bodega.',
    'Hábleme del último problema que tuvieron con un pedido. ¿Qué pasó y cómo se dieron cuenta?',
    'Cuando llega a una tienda, ¿cómo sabe qué le hace falta al tendero?',
    '¿Cómo le llegan los pedidos que no se toman en persona?',
    'Si una aplicación lo ayudara en cada visita, ¿qué le gustaría que hiciera primero?',
    'Cuénteme cómo es la señal de internet en las zonas de la ruta.',
    '¿Qué pasa cuando un producto del pedido está agotado en bodega?',
    'Cuénteme sobre los datos de los tenderos. ¿Qué información maneja y quién debería verla?',
    'Si la aplicación le sugiere un pedido o lee un mensaje, ¿qué pasa si se equivoca?',
    '¿Cuánto tiempo le toma hoy cada visita y cuánto le gustaría que tomara?',
    '¿En qué celular trabaja y qué tanto podría gastar la empresa en algo así?',
    'Si pudiera pedirle una sola cosa a esta aplicación, ¿cuál sería?',
]

RESPUESTAS = [
    'Salgo de la bodega a las siete con la ruta del día. Los lunes me toca Las Granjas y Cándido, los martes el centro, y así. Son entre 35 y 40 tiendas al día. En cada una le pregunto al tendero qué necesita, lo anoto en un cuaderno o en las notas del celular, y en la noche paso todo a un Excel y se lo mando al bodeguero. Si me demoro pasándolo, el pedido sale tarde al otro día.',
    'La semana pasada a una tienda le llegó arroz Roa y el señor había pedido Diana. Yo lo anoté como «arroz» nada más y en bodega mandaron el que había. El tendero me lo devolvió y me tocó volver. Eso pasa seguido con las marcas y con las presentaciones: aceite de litro o de tres litros, leche en bolsa o en caja.',
    'Le pregunto y él me va diciendo, pero casi siempre dice «lo de siempre» y yo tengo que acordarme qué es lo de siempre. Con 40 tiendas uno no se acuerda de todo. Hay veces que después el tendero me llama y me dice que se le olvidó pedirme el aceite, y ya el camión salió. Esa venta se pierde.',
    'Por WhatsApp. Me escriben cosas como «mándeme 2 pacas de arroz diana y unos aceites del grande» o «lo mismo de la otra vez pero sin leche». A veces mandan una foto de un papel. Yo tengo que pasar eso a mano al Excel y a veces no entiendo qué quieren, entonces les tengo que escribir otra vez.',
    'Que me diga qué pidió esa tienda las últimas veces, para no tener que acordarme. Si sé que siempre lleva tres pacas de arroz y hoy no me las pidió, le pregunto. Y que lo que me mandan por WhatsApp quede pasado al pedido sin que yo lo tenga que escribir todo.',
    'En el centro bien, pero en la vía a Fortalecillas y en algunos barrios de la parte alta casi no entra señal. Ahí uno anota y después manda. Si la aplicación necesita internet para todo, en esos lados no me sirve.',
    'Bodega me avisa al otro día, cuando ya le dije al tendero que le llegaba. Él se pone bravo, con razón. Me gustaría saber en el momento si hay o no hay, para ofrecerle otra marca. Aunque la verdad el inventario de bodega no siempre está al día.',
    'Tengo el nombre del tendero, el celular, la dirección de la tienda y lo que me debe, la cartera. Eso es mío y del supervisor. No quiero que los otros vendedores vean la cartera de mis clientes, ni que eso ande por ahí. Y los tenderos no saben que uno tiene todo eso anotado.',
    'Si me sugiere algo raro, yo lo veo y lo cambio, eso está bien. Lo que me preocupa es lo del WhatsApp: que lea mal una cantidad y mande 20 pacas en vez de 2. Nada se puede mandar a bodega sin que yo lo revise. Aunque, la verdad, sería muy bueno que los pedidos de WhatsApp se mandaran solos de una vez, para no estar pendiente de eso todo el día.',
    'Unos diez minutos por tienda, a veces más si el tendero está atendiendo. Si fueran cinco minutos alcanzaría a visitar más tiendas o a terminar más temprano.',
    'Un Android de gama baja, el que nos dio la empresa. No tiene mucha memoria. La empresa no va a comprar celulares nuevos, así que tiene que funcionar en ese. De plata no sé cuánto podrían pagar, eso lo decide el gerente.',
    'Que no se me olvide nada. Que cuando llegue a la tienda ya tenga el pedido de siempre listo y solo lo confirme con el tendero.',
]

TRANSCRIPCION = ' '.join(GUION + RESPUESTAS)
PALABRAS = len(TRANSCRIPCION.split())
