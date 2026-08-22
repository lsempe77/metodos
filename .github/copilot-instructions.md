# Instrucciones para la producción de contenido del libro

> Fuente única de convenciones. El plan de arquitectura y las rondas de ejecución viven en `PLAN-EDITORIAL.md`.
> Ante cualquier duda de alcance, estructura o extensión: consultar ese archivo antes de escribir.

---

## 1. Sobre el libro

**Título:** (Otro) Manual de metodología de la investigación en ciencias sociales
**Autor:** Lucas Sempé
**Formato:** Quarto Book (`.qmd`), salida a `docs/`
**Idioma:** Español latinoamericano
**Alcance:** Handbook de referencia. 49 capítulos en 8 partes, objetivo 200.000–220.000 palabras.
**Cobertura:** Cuantitativo, cualitativo, small-n y mixto, con rigor técnico equivalente.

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
2. **Desarrollo con ejemplos reales.** Cada concepto abstracto se aterriza con un ejemplo concreto, preferiblemente latinoamericano y reconocible.
3. **Errores señalados explícitamente.** Qué se hace mal y por qué. Formato ❌/✅ cuando ayude.
4. **Al menos una tabla comparativa** cuando hay opciones, tipos o categorías.
5. **Referencias cruzadas** a los capítulos que sostienen o extienden el argumento. El libro es un argumento continuo.
6. **Callouts** distribuidos a lo largo del capítulo, no amontonados al final.
7. **Ejercicio práctico final** en `.callout-tip`, accionable sobre la propia investigación del lector.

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

### Matemática

KaTeX. Inline con `$…$`, bloque con `$$…$$`. Solo cuando la fórmula clarifica más que el texto. Siempre acompañada de su lectura en prosa.

### Bibliografía

- Archivos: `book.bib` y `packages.bib`. Estilo `apa.csl`.
- Clave: apellido en minúsculas + año → `kuhn1996`. Coautoría concatenada → `gubalincoln1994`.
- Cita narrativa: `@ragin2008 sostiene que…`
- Cita parentética: `[@ragin2008]`
- Solo año: `Ragin [-@ragin2008]`
- **Nunca inventar una referencia.** Si no está en `book.bib`, se agrega la entrada completa en el mismo cambio.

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

El conteo incluye tablas, callouts y código. Ver `PLAN-EDITORIAL.md` §3 para el objetivo específico de cada capítulo.

---

## 12. Flujo de trabajo

- Se trabaja por **rondas** definidas en `PLAN-EDITORIAL.md` §5.
- Al cerrar cada ronda: commit con mensaje `Ronda N: <resumen>` y push a `origin main`.
- Renombrar archivos siempre con `git mv` para preservar historia.
- Toda entrada bibliográfica nueva se agrega en la misma ronda en que se cita.
- Actualizar el estado en `PLAN-EDITORIAL.md` §10 al cerrar cada ronda.

### Configuración técnica

- **Configuración central:** `_quarto.yml`
- **Bibliografía:** `book.bib`, `packages.bib` (BibTeX) · **Estilo:** `apa.csl`
- **Idioma:** `lang: es`
- **Output:** HTML (principal), PDF y EPUB (secundarios) → `docs/`
- **CSS:** `style.css` · **LaTeX header:** `preamble.tex`
