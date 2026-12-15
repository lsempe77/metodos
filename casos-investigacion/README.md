# Catálogo de casos de investigación problemática

Este catálogo no es una lista de villanos. Es una base pedagógica para mostrar **qué puede salir mal en una investigación**, incluso cuando no hay fraude, retractación ni mala fe.

La unidad de análisis es el **caso documentado**, no la persona. Un caso puede enseñar sobre confusión causal, medición, estadística, ética, replicación, fabricación, revisión por pares o incentivos editoriales. Las personas se nombran únicamente como dato bibliográfico o cuando existe una resolución oficial que atribuye responsabilidad.

## Alcance

El catálogo incluye:

- mala metodología en publicaciones que siguen activas;
- errores corregidos y retractaciones;
- mala conducta establecida por una resolución institucional, regulatoria o judicial;
- controversias éticas documentadas con el estudio original, la crítica y la respuesta;
- fallos de replicación sin insinuar fraude;
- artículos falsos, *paper mills*, *stings* y hoaxes declarados;
- fallos de revisión, edición o gobernanza científica.

No incluye acusaciones personales no adjudicadas. Por esa razón, Jason Arday no forma parte de esta versión. Dan Ariely aparece solo en relación con un artículo formalmente retractado; la ficha no atribuye quién fabricó los datos porque las fuentes disponibles no lo establecen.

## Archivos

| Archivo | Función |
| --- | --- |
| `casos.csv` | Estado, alcance y lección central de cada caso |
| `problemas.csv` | Errores o dilemas enseñables; relación muchos-a-uno con casos |
| `fuentes.csv` | Evidencia y procedencia de cada afirmación |
| `fuentes-descubrimiento.csv` | Lugares donde buscar candidatos; no prueban por sí solos un caso |
| `taxonomia.json` | Vocabularios controlados y sus definiciones |
| `casos.sqlite` | Base generada localmente; no se versiona |

`primary_doi` identifica la versión canónica que debe citarse al presentar el caso. Puede coexistir con DOI de preprints o versiones anteriores, pero el validador exige que corresponda a una fuente marcada como `primary_research`.

## Regla de procedencia

Cada ficha se redacta de nuevo a partir de fuentes. No se copian párrafos, títulos editoriales ni selecciones narrativas de Andrew Gelman, Retraction Watch, Data Colada, PubPeer u otros sitios.

Las fuentes cumplen papeles distintos:

1. **Fuente primaria:** paper, datos, protocolo o material original. Dice qué hicieron y afirmaron los autores.
2. **Resultado oficial:** retractación, corrección, expresión de preocupación, informe institucional, sanción o sentencia. Establece el estado formal.
3. **Prueba independiente:** réplica, reanálisis o crítica técnica con métodos revisables.
4. **Respuesta:** explicación de autores, revista, comité ético o institución.
5. **Descubrimiento y contexto:** periodismo especializado, blog experto, PubPeer o detector automático. Conduce a documentos; no sustituye la adjudicación.

Un detector, un comentario de PubPeer o una entrada en `Zombies` es una **pista**, no un veredicto.

## Estados de evidencia

- `official_finding`: una autoridad estableció mala conducta o una violación.
- `editorial_action`: existe retractación, corrección o aviso editorial.
- `documented_controversy`: hechos e interpretaciones contrapuestas están documentados; no existe fallo de mala conducta.
- `published_critique`: una crítica técnica identifica problemas; el paper sigue activo.
- `declared_hoax`: los propios responsables documentan que el material fue fabricado para probar controles editoriales.
- `replication_evidence`: una réplica o reanálisis contradice o debilita el hallazgo sin implicar fraude.

`evidence_status` nunca responde por sí solo si una persona actuó de mala fe.

## Flujo de inclusión

1. Registrar un candidato desde una fuente de descubrimiento.
2. Localizar el paper o material original.
3. Buscar correcciones, retractaciones, respuestas e informes oficiales.
4. Identificar el error enseñable con lenguaje descriptivo.
5. Registrar qué sostiene y qué **no** sostiene cada fuente.
6. Ejecutar el validador.
7. Solo entonces usar el caso en la prosa del libro.

```powershell
python scripts/validar_casos.py
python scripts/construir_base_casos.py
```

La base SQLite sirve para consultas locales. Los CSV son la fuente de verdad porque permiten revisar cada cambio en Git.

## Uso de fuentes externas

Retraction Watch/Crossref ofrece un CSV actualizado de retractaciones y algunos otros avisos. Lo usamos para comprobar estados y descubrir casos, no para copiar su corpus ni su redacción al repositorio. `fuentes-descubrimiento.csv` registra alternativas y sus límites.

## Salvaguardas editoriales

- No usar “fraude”, “fabricación”, “plagio” o “mala conducta” sin resolución o aviso que lo sostenga.
- Una retractación no demuestra por sí sola mala conducta; puede deberse a error honesto.
- Un paper malo no convierte a sus autores en malos investigadores.
- Un fallo de replicación no prueba que el estudio original fuera fraudulento.
- Toda crítica lleva la respuesta disponible y el estado actual de la publicación.
- Los casos con personas vivas requieren revisión manual de lenguaje antes de publicarse.
- La fecha de verificación es obligatoria porque los estados editoriales cambian.
