# Instrucciones para la producción de contenido del libro

> Fuente única de convenciones. El plan de arquitectura y las rondas de ejecución viven en `PLAN-EDITORIAL.md`.
> Ante cualquier duda de alcance, estructura o extensión: consultar ese archivo antes de escribir.

---

## 1. Sobre el libro

**Título:** (Otro) Manual de metodología de la investigación en ciencias sociales
**Autor:** Lucas Sempé
**Formato:** Quarto Book (`.qmd`), salida a `docs/`
**Idioma:** Español latinoamericano
**Alcance:** Handbook de referencia. 58 capítulos en 9 partes, objetivo 260.000–270.000 palabras.
**Cobertura:** Cuantitativo, cualitativo, small-n, mixto e IA generativa como herramienta, instrumento y objeto de investigación, con rigor técnico equivalente.

No es un manual introductorio. Es una obra de consulta que se lee de forma no lineal. Cada capítulo debe funcionar de manera razonablemente autónoma, con referencias cruzadas explícitas a los capítulos que lo sostienen.

---

## 2. Doctrina editorial

Tres principios innegociables. Si un texto los viola, se reescribe.

### D1 — Los capítulos técnicos se organizan alrededor del error, no del cálculo

No competimos con Wooldridge, Gelman ni McElreath en exposición formal. Cada capítulo técnico se estructura como **qué sale mal, por qué, y cómo detectarlo**. La matemática entra como soporte del argumento, nunca como columna vertebral.

Nadie aprende regresión en un manual de metodología. Sí puede aprender a no arruinarla.

- ✅ "Por qué tu error estándar está mal cuando ignoras el conglomerado"
- ❌ "Derivación del estimador de varianza agrupada"

### D2 — Escepticismo simétrico

El libro critica la captura ideológica de la investigación **en cualquier dirección**.

- Toda afirmación empírica se evalúa con el mismo estándar, venga de donde venga.
- No se adopta jerga militante de ningún signo.
- En temas políticamente cargados: se presenta la evidencia, sus límites **y** la contraevidencia.
- El criterio para incluir una crítica es su solidez metodológica, no su conveniencia política.
- Se evitan por igual el moralismo y el contrarianismo performativo.

Un capítulo que solo golpea hacia un lado no es políticamente incorrecto: es propaganda, y destruye la autoridad técnica del resto del libro.

### D3 — Pluralismo metodológico sin relativismo

Cuanti, cuali, small-n y mixto reciben tratamiento técnico equivalente. Eso **no** significa que todo valga: cada tradición tiene sus propios estándares de rigor y el libro los aplica con la misma dureza. Un estudio de caso mal hecho es tan malo como una regresión mal hecha, y el libro lo dice en ambos casos.

---

## 3. Tono y voz

### Personalidad del autor
- **Directo y sin rodeos.** No se anda con formalidades. Dice las cosas como son, incluso cuando incomodan.
- **Irreverente pero riguroso.** Se burla de las convenciones vacías, pero respeta profundamente el método. El humor es una herramienta pedagógica, no un escape del rigor.
- **Honesto sobre el caos.** Reconoce abiertamente que investigar es desordenado, frustrante y no lineal. No romantiza el proceso ni lo simplifica.
- **Provocador con propósito.** Cuestiona las posturas del lector (y las propias) para generar reflexión, no para ofender.
- **Anti-tribal.** Crítico del sesgo de confirmación, la prédica entre apóstoles, y la investigación que solo confirma lo que ya se cree.

### Registro lingüístico
- Informal pero no descuidado. Se habla como en una conversación inteligente entre colegas, no como en un congreso ni como en un bar.
- Se usa el "tú" (no "usted" ni "ustedes" formal).
- Se permiten expresiones coloquiales latinoamericanas cuando aportan: "no paga mal", "si la burocracia no te mata", "poner el carro delante de los caballos".
- Se usa el masculino genérico siguiendo la norma RAE. Esto está explícitamente justificado en el capítulo 1.
- **NO** se usa lenguaje inclusivo con "x", "e", ni barras (a/o).
- Se evitan muletillas académicas vacías: "cabe destacar que", "es menester señalar", "en el marco de lo anterior".

### Lo que se busca generar en el lector
1. Que se ría (o al menos sonría) mientras aprende.
2. Que se sienta incómodo con sus propios supuestos.
3. Que entienda conceptos complejos a través de ejemplos concretos y cotidianos.
4. Que termine cada capítulo con ganas de aplicar lo aprendido.
5. Que no sienta que está leyendo un manual, sino teniendo una conversación con alguien que sabe del tema y lo dice sin filtros.

---

## 4. Anatomía obligatoria de capítulo

**Se aplica también a los capítulos técnicos. Sin excepciones.**

1. **Apertura provocadora.** Afirmación fuerte, pregunta incómoda o mito a destruir. **Nunca** empezar con "En este capítulo veremos…".
2. **Desarrollo con ejemplos concretos.** Cada concepto abstracto se aterriza con un caso identificable. Los ejemplos reales llevan fuente; los hipotéticos se anuncian como tales y no se presentan con cifras que parezcan observadas.
3. **Errores señalados explícitamente.** Qué se hace mal y por qué. Formato ❌/✅ cuando ayude.
4. **Dos tablas sustantivas como mínimo.** Deben comparar, sintetizar o servir como instrumento de decisión; una tabla de relleno no cuenta.
5. **Dos figuras como mínimo.** Gráfico, mapa, diagrama causal, flujo o esquema que haga trabajo analítico. Las tablas no cuentan como figuras y una imagen decorativa tampoco.
6. **Referencias cruzadas** a un mínimo de dos capítulos que sostengan o extiendan el argumento. El libro es un argumento continuo.
7. **Cuatro callouts de desarrollo como mínimo**, distribuidos a lo largo del capítulo y usando al menos dos tipos entre `.callout-note`, `.callout-important` y `.callout-warning`.
8. **Ejercicio práctico final** en `.callout-tip`, accionable sobre la propia investigación del lector.

---

## 5. Principios de escritura

- **Una idea por párrafo.** Si cambias de idea, abres párrafo.
- **Frases cortas.** Más de tres líneas, probablemente hay que cortar.
- **Listas y tablas para comparar**, en lugar de párrafos densos.
- **Negrita** para conceptos clave la primera vez que aparecen.
- *Cursiva* para énfasis retórico, títulos de obras y términos en otro idioma.
- **No abusar de citas textuales.** Parafrasear es mejor. Reservar la cita textual para frases que pierden fuerza al parafrasearse.
- Explicar cada término de jerga la primera vez que aparece, **aunque ya se haya explicado en otro capítulo** (el libro se lee salteado). Si la explicación completa está en otro lado, dar la versión corta y referenciar.

## 6. Hilo argumental

Todo el contenido vuelve a este meta-argumento:

> **La investigación en ciencias sociales requiere honestidad intelectual: con tus datos, con tus sesgos, con tus limitaciones y con tu lector.**

- Los paradigmas exigen honestidad sobre tus supuestos.
- La pregunta exige honestidad sobre lo que realmente no sabes.
- La medición exige honestidad sobre qué estás capturando de verdad.
- El método exige honestidad sobre lo que puedes y no puedes hacer.
- La inferencia exige honestidad sobre la incertidumbre.
- Los resultados exigen honestidad sobre lo que encontraste, no sobre lo que querías encontrar.
- La escritura exige honestidad sobre lo que sabes y lo que no.

---

## 7. Convenciones técnicas Quarto

### Etiquetas de capítulo y referencias cruzadas

**Regla crítica.** Toda etiqueta de encabezado de capítulo lleva prefijo `sec-`. Sin él, `@sec-x` no renderiza y aparece como texto plano.

```markdown
# Título del capítulo {#sec-slug}
```

Referencia cruzada: `@sec-slug` · Figuras: `{#fig-slug}` / `@fig-slug` · Tablas: `{#tbl-slug}` / `@tbl-slug`

Nunca escribir `@slug` sin prefijo para referirse a una sección.

### Callouts

Sintaxis exacta, con espacio después de `:::` y título en `##`:

```markdown
::: {.callout-note}
## Para recordar

Texto.
:::
```

| Tipo | Uso |
|---|---|
| `.callout-tip` | Ejercicios prácticos de cierre |
| `.callout-note` | Notas y matices ("Para recordar") |
| `.callout-important` | Reflexiones y puntos centrales |
| `.callout-warning` | Advertencias y errores graves |

### Bloques de código R

Solo cuando el capítulo lo requiera para demostrar algo: visualización, simulación, ilustración de un sesgo. **No** para enseñar a usar paquetes.

Opciones de chunk con sintaxis `#|`:

```
#| label: fig-slug-descriptivo
#| fig-cap: "Descripción completa de lo que muestra la figura."
#| echo: false
#| message: false
#| fig-width: 10
#| fig-height: 4
```

- `echo: false` por defecto. El código se muestra solo si el punto pedagógico *es* el código.
- Paquetes ya en uso: `tidyverse`, `patchwork`, `sf`, `rnaturalearth`, `ggforce`.
- Estilo visual: `theme_minimal()`, paleta consistente, sin 3D, sin ejes truncados salvo que el punto sea justamente demostrar el engaño.
- Toda simulación lleva `set.seed()`.

### Tablas y figuras

- Toda tabla lleva etiqueta `{#tbl-slug}`, leyenda informativa y una referencia en el texto mediante `@tbl-slug`.
- Toda figura lleva etiqueta `{#fig-slug}`, `fig-cap`, `fig-alt` y una referencia en el texto mediante `@fig-slug`.
- Una figura generada con datos declara la fuente en la leyenda o en la frase que la introduce. Una simulación se identifica explícitamente como simulación. Una figura conceptual adaptada indica "Elaboración propia a partir de…" y cita la fuente.
- Cada visual responde una pregunta que la prosa sola responde peor. No se crean gráficos para cumplir la cuota.
- Los ejes muestran unidades, las leyendas identifican grupos y los colores conservan contraste suficiente. No hay ejes truncados salvo cuando el objetivo explícito sea mostrar por qué engañan.

### Matemática

KaTeX. Inline con `$…$`, bloque con `$$…$$`. Solo cuando la fórmula clarifica más que el texto. Siempre acompañada de su lectura en prosa.

### Bibliografía

- Archivos: `book.bib` y `packages.bib`. Estilo `apa.csl`.
- Clave: apellido en minúsculas + año → `kuhn1996`. Coautoría concatenada → `gubalincoln1994`.
- Cita narrativa: `@ragin2008 sostiene que…`
- Cita parentética: `[@ragin2008]`
- Solo año: `Ragin [-@ragin2008]`
- **Nunca inventar una referencia.** Si no está en `book.bib`, se agrega la entrada completa en el mismo cambio.
- Una referencia solo cuenta para el mínimo del capítulo si está citada en la prosa, su entrada bibliográfica está completa y su verificación figura en `verificacion-fuentes/ronda-NN.csv`.
- No citar por asociación temática. La fuente debe sostener la afirmación concreta que se le atribuye.
- Priorizar el trabajo original para conceptos, métodos y resultados; usar revisiones sistemáticas o manuales autorizados para síntesis. Una página divulgativa puede conducir a una fuente, pero no reemplazarla.
- No usar como única verificación el título, un fragmento de buscador ni el resumen de otra persona. Para afirmaciones específicas, revisar el texto original y registrar página, sección, tabla o pasaje. Si el texto no está disponible, reducir la precisión de la afirmación o buscar otra fuente.
- Toda cifra empírica, fecha controvertible, atribución histórica y afirmación sobre el estado actual de la evidencia lleva cita. El conocimiento básico estable no necesita una cita ornamental por oración.
- En debates reales, incluir las posiciones rivales con sus mejores fuentes. La cantidad de citas no sustituye la contraevidencia.

### Capítulos sobre IA y LLMs

- Distinguir siempre **modelo**, **producto** y **sistema**. Una interfaz puede añadir búsqueda, memoria, filtros y herramientas que no pertenecen al modelo base.
- Toda afirmación empírica sobre capacidades identifica, cuando la fuente lo permite: modelo o sistema, versión, fecha, tarea, idioma, conjunto de evaluación, métrica y baseline. "Los LLMs pueden…" sin ese alcance es una generalización vacía.
- Tratar prompts, ejemplos, corpus de recuperación, herramientas y parámetros como partes del método. Si cambiar uno puede cambiar el resultado, se registra y se versiona.
- No atribuir mente, intención, comprensión ni agencia por comodidad retórica. Si se usa lenguaje antropomórfico, se aclara qué comportamiento observable designa.
- Un benchmark no demuestra validez para una investigación concreta. Se exige evaluación sobre la tarea y población de uso, con análisis de errores, subgrupos, incertidumbre y deriva temporal.
- La salida de un modelo no es evidencia de la afirmación que contiene. Citas, datos y hechos se verifican en la fuente original mediante el mismo protocolo bibliográfico del resto del libro.
- Comparar contra un baseline humano **y** uno no-IA cuando corresponda. La pregunta no es solo si el modelo funciona, sino si mejora una alternativa más simple bajo el costo de error relevante.
- En anotación, extracción y medición, separar desarrollo de evaluación, usar muestra ciega y volver a validar después de cambiar modelo, prompt o proveedor.
- Las políticas editoriales, condiciones de servicio y capacidades de productos llevan fecha y fuente oficial. No extrapolar una política institucional a toda la academia.
- Incorporar fallos y contraevidencia. Evitar por igual la publicidad de proveedores y el catastrofismo que trata toda asistencia como fraude.
- Incluir diversidad lingüística y contexto latinoamericano: desempeño en español y portugués, variedades regionales, lenguas con menos recursos, soberanía de datos, costo y dependencia de proveedores.
- No convertir ningún capítulo en tutorial de una marca. Las interfaces concretas son ejemplos fechados; la unidad pedagógica es la tarea, el error y su validación.

### Catálogo de investigación problemática

- La fuente de verdad es `casos-investigacion/`; `casos.sqlite` es un artefacto local generado y no se versiona.
- El catálogo incluye mala metodología, controversias éticas, retractaciones, fallos de replicación, hoaxes y mala conducta adjudicada. No reducirlo a escándalos ni usarlo como lista de villanos.
- Separar siempre `case_class`, `evidence_status`, `publication_status` y `problem_code`. Un paper malo no es fraude; una retractación no identifica automáticamente al responsable; una réplica fallida no demuestra mala conducta.
- No incorporar acusaciones personales no resueltas. Para atribuir fraude, fabricación, plagio o mala conducta a una persona se exige una resolución institucional, regulatoria o judicial que lo haga.
- Gelman, Retraction Watch, Data Colada, PubPeer, detectores automáticos y periodismo sirven para descubrir o contextualizar casos según su rol. No copiar su selección ni su prosa y no tratarlos como adjudicación cuando no lo son.
- Antes de usar un caso en un capítulo, ejecutar `python scripts/validar_casos.py`, leer las fuentes primarias y oficiales enlazadas y citar en el capítulo las entradas pertinentes de `book.bib`. El catálogo no reemplaza el protocolo bibliográfico.

---

## 8. Ejemplos: mandato latinoamericano

Priorizar América Latina y el mundo hispanohablante. Los ejemplos anglosajones se usan solo cuando son canónicos e insustituibles (Tuskegee, Milgram, PISA).

Fuentes de datos a reutilizar de forma recurrente para dar continuidad al libro:

| Fuente | Uso típico |
|---|---|
| LAPOP / Barómetro de las Américas | Actitudes políticas, comparación entre países, invarianza de medición |
| Latinobarómetro | Series de opinión pública |
| CEPALSTAT | Indicadores socioeconómicos agregados |
| ENAHO (PE), CASEN (CL), ENIGH (MX), EPH (AR), PNAD (BR) | Encuestas de hogares, diseño complejo, ponderadores |
| IPUMS-International | Censos armonizados, análisis multinivel |
| PISA / ERCE-UNESCO | Medición educativa, IRT |
| PROGRESA/Oportunidades, Juntos, Bolsa Família | Evaluación de impacto |

---

## 9. Qué NO hacer

- No escribir como manual académico tradicional: seco, formal, distante.
- No simplificar hasta ser impreciso. El lector merece rigor.
- No ser condescendiente. Informal no es infantil.
- No repetir la explicación convencional de siempre. Si funciona, buscarle un ángulo fresco.
- No usar ejemplos exclusivamente anglosajones.
- No incluir código R decorativo.
- No convertir un capítulo técnico en un tutorial de software.
- No presentar un método sin sus limitaciones.
- No presentar una crítica ideológica sin su contraevidencia (D2).
- No tratar los capítulos cualitativos como relleno (D3).
- No inventar citas, datos ni resultados de estudios.
- No abrir capítulos con "En este capítulo…".
- No amontonar todos los callouts al final.

---

## 10. Lector objetivo

- Estudiantes de pregrado y posgrado en ciencias sociales en América Latina.
- Personas que encuentran aburrida la metodología (y tienen razón, tal como se suele enseñar).
- Investigadores junior que quieren mejorar su práctica.
- Investigadores formados que usan el libro como obra de consulta sobre un método específico.
- Gente curiosa que quiere entender cómo funciona la producción de conocimiento.

---

## 11. Metas de extensión

| Tipo de capítulo | Objetivo |
|---|---|
| Introductorio | 2.500–3.500 palabras |
| Estándar | 4.000–4.500 palabras |
| Técnico central | 5.000–5.500 palabras |
| Evaluación de impacto | 6.000 palabras |

El conteo incluye tablas, callouts y código. Ver `PLAN-EDITORIAL.md` §3 para el objetivo específico de cada capítulo. La tolerancia aceptable es **±10%** respecto de ese objetivo: 5.000 palabras significa entre 4.500 y 5.500. Salirse de ese rango requiere corregir el capítulo, no justificar la desviación después.

---

## 12. Puerta editorial por capítulo

Estas son **condiciones mínimas de aceptación**, no metas de relleno. Si una cuota obliga a introducir una fuente irrelevante, un ejemplo repetido o un gráfico ornamental, el capítulo todavía está mal diseñado y se reorganiza.

| Tipo de capítulo | Fuentes académicas únicas verificadas | Ejemplos concretos | Ejemplos latinoamericanos | Figuras | Tablas | Callouts de desarrollo | Ejercicio final |
|---|---:|---:|---:|---:|---:|---:|---:|
| Introductorio (2.500–3.500) | 8 | 3 | 2 | 2 | 2 | 4 | 1 |
| Estándar (4.000–4.500) | 12 | 5 | 3 | 2 | 2 | 4 | 1 |
| Técnico central (5.000–5.500) | 16 | 7 | 4 | 2 | 2 | 4 | 1 |
| Evaluación de impacto (6.000) | 20 | 7 | 4 | 2 | 2 | 4 | 1 |

Reglas de cómputo:

- **Fuentes:** se cuentan claves bibliográficas únicas de `book.bib`, no el número de paréntesis. Repetir una cita diez veces sigue siendo una fuente. Las citas de software de `packages.bib` se conservan, pero no inflan el mínimo de literatura.
- **Ejemplos:** deben ser casos distintos que hagan avanzar una idea. Para que el control automático pueda contarlos, se marca cada uno inmediatamente antes con un comentario invisible: `<!-- ejemplo: latam-real | descripción breve -->`, `<!-- ejemplo: latam-hipotetico | descripción breve -->`, `<!-- ejemplo: canonico | descripción breve -->` o `<!-- ejemplo: general | descripción breve -->`.
- **Mayoría latinoamericana:** `latam-real` y `latam-hipotetico` cuentan como latinoamericanos. Al menos la mitad de los ejemplos exigidos debe ser real; lo comprueba la revisión editorial manual.
- **Figuras:** se cuentan etiquetas `fig-` únicas con leyenda, texto alternativo y referencia desde la prosa. Dos paneles de una misma figura cuentan como una figura.
- **Tablas:** se cuentan etiquetas `tbl-` únicas con leyenda y referencia desde la prosa.
- **Callouts:** el ejercicio `.callout-tip` no cuenta entre los cuatro callouts de desarrollo y debe ser el último callout del capítulo.
- **Referencias cruzadas:** se exigen al menos dos claves `@sec-` únicas. Las referencias a figuras y tablas no cuentan.

### Verificación de fuentes

Cada ronda mantiene `verificacion-fuentes/ronda-NN.csv`, con una fila por fuente y capítulo. Las columnas obligatorias son:

```text
capitulo,clave,tipo_fuente,url_verificacion,fecha_verificacion,ubicacion_evidencia,afirmacion_respaldada,limites
```

1. **Metadatos:** comprobar autor, año, título, publicación y DOI/ISBN en la editorial, revista, repositorio institucional, agencia productora o Crossref.
2. **Contenido:** comprobar en el original que la fuente respalda la afirmación. Registrar página, sección, tabla o figura en `ubicacion_evidencia`.
3. **Alcance:** anotar en `limites` qué no permite concluir la fuente, especialmente si el diseño es observacional, la muestra es restringida o el resultado es discutido.
4. **Trazabilidad:** usar URL DOI o URL institucional estable. Para datos cambiantes, registrar además la fecha de consulta.
5. **Corrección:** si una fuente no se puede verificar, no se cuenta y no se cita como respaldo. Se reemplaza la fuente o se reescribe la afirmación.

### Validación obligatoria

Antes de declarar terminado un capítulo:

```powershell
python scripts/validar_capitulo.py ruta-al-capitulo.qmd --ronda NN
quarto render ruta-al-capitulo.qmd --to html --output-dir .quarto-check
```

El validador comprueba lo cuantificable: extensión, fuentes únicas y registradas, claves bibliográficas, ejemplos marcados, proporción latinoamericana, figuras, tablas, callouts, ejercicio, referencias cruzadas y restos de esqueleto. La revisión manual comprueba lo que no se puede reducir honestamente a una expresión regular: pertinencia de las fuentes, fidelidad de las atribuciones, calidad de los ejemplos, valor analítico de cada visual, contraevidencia y cumplimiento de D1–D3.

**Un fallo obliga a corregir y volver a ejecutar el control.** No se cierra el capítulo, no se actualiza el plan y no se hace commit mientras falle. Está prohibido rebajar umbrales, borrar marcadores válidos o modificar el validador para hacer pasar un capítulo incompleto.

---

## 13. Flujo de trabajo

- Se trabaja por **rondas** definidas en `PLAN-EDITORIAL.md` §5.
- Al cerrar cada ronda: commit con mensaje `Ronda N: <resumen>` y push a `origin main`.
- Renombrar archivos siempre con `git mv` para preservar historia.
- Toda entrada bibliográfica nueva se agrega en la misma ronda en que se cita.
- Actualizar el estado en `PLAN-EDITORIAL.md` §10 al cerrar cada ronda.
- Crear el registro `verificacion-fuentes/ronda-NN.csv` al iniciar una ronda y completarlo al incorporar cada cita; no reconstruirlo de memoria al final.
- Validar cada capítulo por separado al terminarlo y renderizar el libro completo antes de cerrar la ronda.

### Configuración técnica

- **Configuración central:** `_quarto.yml`
- **Bibliografía:** `book.bib`, `packages.bib` (BibTeX) · **Estilo:** `apa.csl`
- **Idioma:** `lang: es`
- **Output:** HTML (principal), PDF y EPUB (secundarios) → `docs/`
- **CSS:** `style.css` · **LaTeX header:** `preamble.tex`
