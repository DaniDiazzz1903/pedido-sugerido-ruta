# Revisa un diagrama (C4 de Mermaid o flowchart) contra los requisitos de la semana 3 y el ADR.
import re, sys
ORIGEN = {  # elemento permitido -> requisito o historia de la que sale
    'vendedor': 'HU-01 a HU-08', 'supervisor': 'HU-06', 'app': 'propuesta S2', 'bodega': 'HU-05 y HU-08',
    'ia': 'HU-03', 'sis': 'propuesta S2', 'pwa': 'HU-01 y HU-04', 'cola': 'HU-04 y RNF-01', 'api': 'HU-01 a HU-08', 'bd': 'HU-01 y HU-06',
}
texto = open(sys.argv[1]).read()
problemas = []
elementos = re.findall(r'(?:Person|System_Ext|System|ContainerDb|Container|Container_Boundary)\((\w+)', texto)
elementos += re.findall(r'^\s*(\w+)\[\(?"', texto, re.M) + re.findall(r'subgraph (\w+)', texto)
for e in elementos:
    if e not in ORIGEN:
        problemas.append(f'«{e}» no sale de ningún requisito de la semana 3')
relaciones = []
for linea in re.findall(r'Rel\((.*)\)', texto):
    p = [x.strip().strip('"') for x in re.split(r',(?=(?:[^"]*"[^"]*")*[^"]*$)', linea)]
    relaciones.append((p[0], p[1], p[2] if len(p) > 2 else '', p[3] if len(p) > 3 else ''))
for a, desc, b in re.findall(r'(\w+)\s*-->\|"(.*?)"\|\s*(\w+)', texto):
    partes = desc.split('<br/>')
    relaciones.append((a, b, partes[0], partes[1] if len(partes) > 1 else ''))
for a, b, desc, como in relaciones:
    if not como:
        problemas.append(f'Relación {a} -> {b} sin el «cómo» (tecnología o protocolo)')
    if len(desc.split()) < 2:
        problemas.append(f'Relación {a} -> {b} con descripción muy corta: «{desc}»')
    if a in ('pwa', 'app') and b == 'ia' and 'pwa' in texto:
        problemas.append('El celular llama directo a la IA: la clave de la API quedaría en el celular (contradice el ADR-001)')
    if 'bodega' in (a, b) and re.search(r'whatsapp|WhatsApp', a + desc):
        problemas.append('Los mensajes de WhatsApp llegan a bodega sin que el vendedor los revise (contradice HU-07 y P-01)')
if 'pwa' in texto and 'cola' not in texto:
    problemas.append('No hay dónde guardar los pedidos sin señal (contradice HU-04 y RNF-01)')
print(f'{sys.argv[1]}: {len(elementos)} elementos, {len(relaciones)} relaciones, {len(problemas)} problemas')
for p in problemas: print('  -', p)
