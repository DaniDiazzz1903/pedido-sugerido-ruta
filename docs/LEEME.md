# Documentos del proyecto, por módulo

| Módulo | Documento | Qué tiene |
|---|---|---|
| 1. Fundamentos | [S1_Laboratorio_comparativo.pdf](modulos/S1_Laboratorio_comparativo.pdf) | Claude y Gemini con el mismo prompt (validar un correo), código ejecutado, 10 casos probados aparte y conclusión |
| 1. Fundamentos | [S1_Mapa_conceptual.pdf](modulos/S1_Mapa_conceptual.pdf) | IA, aprendizaje automático, modelos de lenguaje y las seis fases del ciclo de vida |
| 1. Fundamentos | [verificacion_S1/](verificacion_S1) | El código de los dos asistentes, tal como lo entregaron |
| 1. Fundamentos | [S2_Banco_de_prompts.pdf](modulos/S2_Banco_de_prompts.pdf) | 10 prompts evaluados, con su ajuste y verificación |
| 1. Fundamentos | [S2_Propuesta.pdf](modulos/S2_Propuesta.pdf) | Propuesta del proyecto final |
| 1. Fundamentos | [verificacion_S2/](verificacion_S2) | El código y las pruebas con que verifiqué los prompts 1, 2 y 5 |
| 2. Requisitos | [S3_Requisitos.pdf](modulos/S3_Requisitos.pdf) | Entrevista simulada, necesidades con cita, historias HU-01 a HU-08, requisitos no funcionales y preguntas pendientes |
| 2. Requisitos | [S3_Bitacora_prompts.pdf](modulos/S3_Bitacora_prompts.pdf) | Los 5 prompts de la semana 3, la transcripción (Anexo A) y los programas de verificación |
| 2. Requisitos | [verificacion_S3/](verificacion_S3) | `verificar_citas.py` y `verificar_historias.py`, con el borrador de la IA y la versión corregida |
| 3. Diseño | [S4_Diseno.pdf](modulos/S4_Diseno.pdf) | Alternativas, matriz ponderada, diagramas C4, ADR-001 y ADR-002, modelo de datos y API |
| 3. Diseño | [verificacion_S4/](verificacion_S4) | Borradores de la IA y los programas que los revisan |
| 4. Código | [contrato_hu01.md](contrato_hu01.md), [../revision_seguridad.md](../revision_seguridad.md) y [revision_ia_semana6.md](revision_ia_semana6.md) | Contrato de la HU-01, informe de revisión de seguridad y respuesta de la IA en la revisión |
| 5. Pruebas | [../registro_pruebas.md](../registro_pruebas.md) y [borrador_ia/](borrador_ia) | Tabla de casos, revisión del borrador de pruebas de la IA y errores sembrados |
| Todos | [../bitacora_ia.md](../bitacora_ia.md) | Bitácora de uso de IA de las semanas 5 a 7 y de la entrega final |
| Final | [../informe_final.pdf](../informe_final.pdf) y [sustentacion.pdf](sustentacion.pdf) | Informe final del proyecto integrador y diapositivas de la sustentación |

El módulo 6 (despliegue y operación) no hace parte de esta entrega, por indicación del docente.

Los programas de verificación se corren desde su carpeta:

```bash
cd docs/verificacion_S3
python verificar_citas.py necesidades_borrador   # el borrador de la IA: 2 citas no aparecen
python verificar_citas.py necesidades            # la versión corregida: 0
python verificar_historias.py                    # formato, palabras vagas y Must: 4 de 8

cd ../verificacion_S4
python revisar_diagrama.py contexto_borrador.mmd       # 8 problemas
python revisar_diagrama.py contexto.mmd                # 0 problemas
python revisar_diagrama.py contenedores_borrador.mmd   # 7 problemas
python revisar_diagrama.py contenedores.mmd            # 0 problemas
python revisar_borradores.py                           # alternativas, modelo y API de la IA

cd ../verificacion_S2
python -m pytest test_p1_ia.py test_p1_mios.py         # primera versión: 6 pasan y 4 fallan
python -m pytest test_p1_ia_v2.py test_p1_mios_v2.py   # con Decimal: pasan las 10
```

Los archivos de estas carpetas son evidencia de cada semana y no hacen parte del código de la app, por eso ruff no los revisa y pytest no los corre al ejecutar `pytest` en la raíz.
