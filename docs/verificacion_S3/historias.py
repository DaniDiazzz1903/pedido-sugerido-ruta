# Historias de usuario con dos escenarios Gherkin (el segundo es de error) y requisitos no funcionales.
HISTORIAS = [
 ('HU-01', 'Como vendedor de ruta, quiero ver el pedido sugerido de cada tienda según sus últimas 3 visitas para no olvidar los productos que siempre lleva.', 'N-01',
  ('Pedido sugerido', 'Dado que la Tienda Doña Rosa pidió 3, 2 y 4 pacas de Arroz Diana 500 g en sus últimas 3 visitas, cuando abro su visita, entonces la app sugiere 3 pacas de Arroz Diana 500 g.'),
  ('Tienda sin historial', 'Dado que la Tienda La 18 es nueva y no tiene visitas, cuando abro su visita, entonces la app muestra «Tienda sin historial: tome el pedido a mano» y no sugiere cantidades.')),
 ('HU-02', 'Como vendedor de ruta, quiero escoger cada producto del catálogo con su marca y presentación para que bodega despache lo que pidió el tendero.', 'N-02',
  ('Varias marcas', 'Dado que escribo «arroz» en el buscador, cuando busco, entonces aparecen Arroz Diana 500 g y Arroz Roa 500 g, y solo se agrega al pedido el que yo elija.'),
  ('Producto que no existe', 'Dado que escribo «arroz chino», cuando busco, entonces aparece «No está en el catálogo» y no se agrega nada al pedido.')),
 ('HU-03', 'Como vendedor de ruta, quiero pegar el mensaje de WhatsApp del tendero y que se convierta en líneas del pedido para no escribirlo a mano.', 'N-03',
  ('Mensaje convertido', 'Dado el mensaje «mándeme 2 pacas de arroz diana y 3 aceites del grande», cuando lo pego en la visita de la Tienda El Paisa, entonces aparecen 2 pacas de Arroz Diana 500 g y 3 Aceite Premier 3000 ml, marcadas «por confirmar».'),
  ('Producto fuera del catálogo', 'Dado el mensaje «y una caja de chocorramo», cuando lo pego, entonces aparece «No encontrado: una caja de chocorramo» y no se agrega ninguna línea con ese producto.')),
 ('HU-04', 'Como vendedor de ruta, quiero tomar y guardar pedidos sin señal para seguir la ruta en las zonas donde no entra internet.', 'N-04',
  ('Pedido sin señal', 'Dado que estoy en la vía a Fortalecillas sin señal, cuando confirmo el pedido de la Tienda La Esperanza, entonces queda guardado como «pendiente de envío» y se envía solo cuando vuelve la señal.'),
  ('El celular se apaga', 'Dado que tengo 3 pedidos «pendiente de envío» y el celular se apaga, cuando lo vuelvo a prender, entonces los 3 pedidos siguen guardados y se envían al haber señal.')),
 ('HU-05', 'Como vendedor de ruta, quiero ver si un producto está agotado en bodega al tomar el pedido para ofrecerle otra presentación al tendero.', 'N-05',
  ('Producto agotado', 'Dado que en bodega hay 0 unidades de Aceite Premier 3000 ml, cuando lo agrego al pedido, entonces aparece «Agotado» y la app muestra el Aceite Premier 1000 ml, que sí hay.'),
  ('Inventario desactualizado', 'Dado que el inventario de bodega no se actualiza desde el 25/11/2026, cuando abro un producto el 27/11/2026, entonces aparece «Inventario sin actualizar desde el 25/11/2026» junto a la cantidad.')),
 ('HU-06', 'Como supervisor, quiero que cada vendedor vea solo la cartera de las tiendas de su ruta para proteger la información de los tenderos.', 'N-06',
  ('Cartera de la ruta propia', 'Dado que soy el vendedor de la ruta 3, cuando abro la Tienda Doña Rosa, que es de mi ruta, entonces veo lo que debe: 180.000 pesos.'),
  ('Tienda de otra ruta', 'Dado que soy el vendedor de la ruta 3, cuando intento abrir la cartera de la Tienda El Prado, que es de la ruta 1, entonces aparece «No tiene permiso para ver esta tienda».')),
 ('HU-07', 'Como vendedor de ruta, quiero revisar y corregir el pedido completo antes de enviarlo para que no llegue a bodega una cantidad equivocada.', 'N-07 y N-11',
  ('Confirmar el pedido', 'Dado un pedido con 5 productos, cuando cambio la cantidad sugerida de leche de 2 a 1 paca y confirmo, entonces a bodega llega el pedido con 1 paca de leche.'),
  ('Cantidad fuera de lo normal', 'Dado que la Tienda Doña Rosa suele pedir 2 pacas de arroz, cuando el pedido trae 20 pacas, entonces aparece «La cantidad es 10 veces la de siempre. ¿Confirma 20 pacas?» y no se envía hasta que yo responda.')),
 ('HU-08', 'Como vendedor de ruta, quiero que los pedidos confirmados lleguen a bodega el mismo día para no pasarlos a Excel en la noche.', 'N-10',
  ('Pedido en bodega', 'Dado que confirmo el pedido de la Tienda El Paisa a las 4:30 p. m., cuando hay señal, entonces aparece en la lista de despacho de bodega de ese día.'),
  ('Bodega no recibe', 'Dado que el sistema de bodega no responde, cuando envío un pedido, entonces aparece «No se pudo enviar a bodega. Se intentará de nuevo» y el pedido queda «pendiente de envío».')),
]

RNF = [
 ('RNF-01','N-04','Sin señal, la app guarda al menos 40 pedidos (un día de ruta) y los envía todos cuando vuelve la conexión, sin perder ninguno.','Fiabilidad (tolerancia a fallos)','Poner el celular en modo avión, registrar 40 pedidos de prueba, quitar el modo avión y contar los que llegan a bodega.'),
 ('RNF-02','N-06','Un vendedor solo puede ver los datos y la cartera de las tiendas de su ruta.','Seguridad (confidencialidad)','Con el usuario de la ruta 3, intentar abrir 5 tiendas de la ruta 1 y comprobar que las 5 se rechazan.'),
 ('RNF-03','N-08','Tomar un pedido de 10 productos con el pedido sugerido toma menos de 5 minutos.','Usabilidad (operabilidad)','Cronometrar a un vendedor tomando 10 pedidos de prueba de 10 productos cada uno.'),
 ('RNF-04','N-09','La app funciona en un Android 10 con 2 GB de RAM y ocupa menos de 100 MB.','Compatibilidad (coexistencia) y portabilidad','Instalarla en un celular de prueba con esas características y medir el espacio que ocupa.'),
 ('RNF-05','N-03','Con 30 mensajes de WhatsApp de prueba, la conversión acierta en al menos el 90 % de las líneas y nunca agrega un producto que no esté en el catálogo.','Adecuación funcional (corrección funcional)','Pasar los 30 mensajes inventados y comparar cada línea con el pedido correcto escrito a mano.'),
]

PRIORIDAD = [
 ('HU-01','Must','Es lo primero que pidió el cliente: «Que no se me olvide nada». Sin el pedido sugerido no hay proyecto.'),
 ('HU-02','Must','Los errores de marca y presentación ya le costaron devoluciones y viajes de vuelta.'),
 ('HU-03','Should','Ahorra mucho tiempo, pero la primera versión puede funcionar tomando el pedido en la tienda. Además depende de la IA y de su costo (P-02).'),
 ('HU-04','Must','Sin esto la app no sirve en la vía a Fortalecillas ni en la parte alta, que son parte de la ruta.'),
 ('HU-05','Could','Es útil, pero el mismo cliente dijo que el inventario de bodega no siempre está al día (P-03).'),
 ('HU-06','Should','Protege los datos de los tenderos; en la primera versión cada vendedor puede tener solo sus tiendas en el celular.'),
 ('HU-07','Must','El cliente fue claro: «Nada se puede mandar a bodega sin que yo lo revise».'),
 ('HU-08','Should','Quita el trabajo de la noche, pero mientras tanto el pedido confirmado se puede exportar al Excel de siempre.'),
]

TRAZA = [
 ('N-01','HU-01','HU-01, escenarios 1 y 2','Abrir la visita de la Tienda Doña Rosa con 3 visitas de prueba'),
 ('N-02','HU-02','HU-02, escenarios 1 y 2','Buscar «arroz» y «arroz chino» en el catálogo de prueba'),
 ('N-03','HU-03 y RNF-05','HU-03, escenarios 1 y 2; RNF-05','Pasar los 30 mensajes de WhatsApp inventados'),
 ('N-04','HU-04 y RNF-01','HU-04, escenarios 1 y 2; RNF-01','Registrar 40 pedidos en modo avión'),
 ('N-05','HU-05','HU-05, escenarios 1 y 2','Agregar un producto con 0 unidades en bodega'),
 ('N-06','HU-06 y RNF-02','HU-06, escenarios 1 y 2; RNF-02','Abrir tiendas de otra ruta con el usuario de la ruta 3'),
 ('N-07','HU-07','HU-07, escenarios 1 y 2','Confirmar un pedido con una cantidad 10 veces mayor'),
 ('N-08','RNF-03','RNF-03','Cronometrar 10 pedidos de prueba'),
 ('N-09','RNF-04','RNF-04','Instalar en un Android 10 de 2 GB'),
 ('N-10','HU-08','HU-08, escenarios 1 y 2','Confirmar un pedido y revisar la lista de despacho'),
 ('N-11','HU-07','HU-07, escenario 1','Cambiar una cantidad sugerida antes de confirmar'),
]

PENDIENTES = [
 ('P-01','¿Los pedidos de WhatsApp se pueden enviar solos a bodega o siempre los revisa el vendedor? El cliente dijo las dos cosas: «Nada se puede mandar a bodega sin que yo lo revise» y «sería muy bueno que los pedidos de WhatsApp se mandaran solos».','HU-03, HU-07, N-07'),
 ('P-02','¿Cuánto puede pagar la empresa al mes por la IA que convierte los mensajes? «eso lo decide el gerente».','HU-03, RNF-05'),
 ('P-03','¿Cada cuánto se actualiza el inventario de bodega?','HU-05, N-05'),
 ('P-04','¿Los tenderos saben y autorizan que se guarden su celular, su dirección y su cartera? Lo exige la Ley 1581 de 2012.','HU-06, N-06'),
 ('P-05','¿La app debe entender mensajes como «lo mismo de la otra vez pero sin leche», que se refieren a un pedido anterior?','HU-03'),
 ('P-06','¿Hay que leer las fotos de pedidos escritos en papel, o eso queda por fuera?','HU-03'),
]
