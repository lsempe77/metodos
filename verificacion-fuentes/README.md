# Registro de verificación de fuentes

Cada ronda tiene un archivo `ronda-NN.csv`. Se agrega una fila por combinación de capítulo y fuente **en el momento de incorporar la cita**.

El registro no demuestra por sí solo que una interpretación sea correcta. Obliga a dejar una pista auditable de qué se consultó, dónde aparece la evidencia y qué límite se preservó al redactar.

## Columnas

| Columna | Contenido |
| --- | --- |
| `capitulo` | Nombre exacto del archivo `.qmd` |
| `clave` | Clave existente en `book.bib` o `packages.bib` |
| `tipo_fuente` | Artículo, libro, capítulo, informe, datos u otra categoría precisa |
| `url_verificacion` | DOI o URL HTTPS de editorial, revista, repositorio o agencia oficial |
| `fecha_verificacion` | Fecha ISO `YYYY-MM-DD` |
| `ubicacion_evidencia` | Página, sección, tabla, figura o pasaje comprobado |
| `afirmacion_respaldada` | Resumen concreto de lo que la cita autoriza a afirmar |
| `limites` | Qué no autoriza a concluir o qué cautela debe conservarse |

## Qué cuenta como verificación

1. Los metadatos coinciden con la fuente oficial.
2. El texto original, no una cita secundaria, respalda la afirmación registrada.
3. La ubicación permite volver al pasaje sin repetir toda la búsqueda.
4. Los límites del diseño o del argumento quedan reflejados en la prosa.

Crossref sirve para verificar metadatos. Un resumen puede bastar únicamente para una afirmación contenida de forma explícita en ese resumen. Las afirmaciones más precisas requieren revisar el texto completo.

El archivo CSV usa UTF-8 y conserva una sola fila de encabezados. Si un campo contiene comas, debe ir entre comillas dobles.
