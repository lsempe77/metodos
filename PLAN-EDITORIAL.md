# Plan editorial — Handbook de metodología

> Documento de trabajo. No se renderiza como parte del libro (no está en `_quarto.yml`).
> Última actualización: 2026-08-23

---

## 0. Decisión de alcance

El proyecto deja de ser "un manual corto e irreverente" y pasa a ser un **handbook de referencia metodológicamente plural**.

| | Antes | Ahora |
|---|---|---|
| Extensión | ~52.500 palabras | **260.000–270.000** |
| Capítulos | 20 | **58** |
| Partes | 4 | **9** |
| Alcance | Énfasis cuantitativo | Cuanti + cuali + small-n + mixto, con rigor equivalente |
| Función | Manual introductorio | Obra de referencia y consulta |

**Consecuencia asumida:** el libro se lee de forma no lineal. Cada capítulo debe funcionar de manera razonablemente autónoma, con referencias cruzadas explícitas hacia los capítulos que lo sostienen.

### Título y subtítulo

El subtítulo actual —*"Algo políticamente incorrecto y con un énfasis en lo cuantitativo"*— deja de ser exacto cuando la Parte VII dedica seis capítulos al análisis cualitativo.

**Recomendación:** conservar el título y sustituir el subtítulo por:

> *Algo políticamente incorrecto, técnicamente intransigente y sin lealtades de tribu*

Alternativas: *"Rigor sin tribu"* · *"Sin dogmas de método ni lealtades de tribu"*.

**Pendiente de confirmación del autor.** Actualizar también `date:` en `_quarto.yml` (hoy dice 2021-09-06).

---

## 1. Diagnóstico que motiva el plan

Huecos detectados en la versión de 52.500 palabras:

| Hueco | Estado previo | Gravedad |
|---|---|---|
| Inferencia estadística (TCL, error estándar, IC) | Inexistente | Crítico |
| p-valor, potencia, tamaño de efecto | Una sección suelta | Crítico |
| Causalidad formal (DAGs, confusores, colliders) | Inexistente | Crítico |
| Supuestos de OLS y sus violaciones | Una sección | Crítico |
| Modelos no lineales (logit, conteos, ordinal) | Inexistente | Alto |
| Datos jerárquicos, panel, supervivencia | Inexistente | Alto |
| Estadística bayesiana | Inexistente | Alto |
| Medición: validez, confiabilidad, invarianza | Inexistente | Crítico |
| Medición latente (factorial, SEM, IRT) | Inexistente | Alto |
| Datos faltantes, atípicos, error de medición | Inexistente | Alto |
| Crisis de replicación | Mención al pasar | Crítico |
| Análisis cualitativo (codificación, temático, tradiciones) | Superficial | Crítico |
| Rigor cualitativo (criterios de calidad) | Inexistente | Alto |
| Selección de casos | Inexistente | Alto |
| Diseños mixtos con integración real | Una sección | Alto |
| Etnografía, grupos focales, participativos | Inexistente | Alto |
| Machine learning / text-as-data | Inexistente | Alto |
| IA generativa y LLMs a lo largo del flujo de investigación | Inexistente | Crítico |
| Sesgo ideológico como problema de validez | Inexistente | Alto (identidad del libro) |

---

## 2. Doctrina editorial

Tres principios innegociables que gobiernan toda la escritura. Están replicados en `.github/copilot-instructions.md`.

### D1 — Los capítulos técnicos se organizan alrededor del error, no del cálculo

No se compite con Wooldridge, Gelman o McElreath en exposición formal, y no tiene sentido intentarlo. Cada capítulo técnico se estructura como *qué sale mal, por qué, y cómo detectarlo*. La matemática entra como soporte del argumento, nunca como columna vertebral.

Nadie aprende regresión en un manual de metodología. Sí puede aprender a no arruinarla.

### D2 — Escepticismo simétrico

El libro es crítico de la captura ideológica de la investigación **en cualquier dirección**.

- Toda afirmación empírica se evalúa con el mismo estándar, venga de donde venga.
- No se adopta jerga militante de ningún signo.
- En temas políticamente cargados: se presenta la evidencia, sus límites y la contraevidencia.
- El criterio para incluir una crítica es su solidez metodológica, no su conveniencia política.
- Se evitan por igual el moralismo y el contrarianismo performativo.

Un capítulo que solo golpea hacia un lado no es incorrecto políticamente: es propaganda, y destruye la autoridad técnica del resto del libro.

### D3 — Pluralismo metodológico sin relativismo

Cuanti, cuali, small-n y mixto reciben tratamiento técnico equivalente. Eso **no** significa que todo valga: cada tradición tiene sus propios estándares de rigor, y el libro los aplica con la misma dureza. Un estudio de caso mal hecho es tan malo como una regresión mal hecha, y el libro lo dice en ambos casos.

---

## 3. Arquitectura objetivo

58 capítulos en 9 partes. `[N]` = capítulo nuevo. `[E]` = existente a expandir. `[S]` = producto de dividir un capítulo existente.

### Parte I — Fundamentos · ~24.500

| # | Capítulo | Origen | Objetivo |
|---|---|---|---|
| 1 | ¿Otro libro más? | `01-intro` [E] | 2.500 |
| 2 | ¿Para qué investigamos? | `02-para-que` [E] | 3.500 |
| 3 | Paradigmas y epistemología | `03-paradigmas` [E] | 4.500 |
| 4 | La crisis de replicación | [N] | 5.000 |
| 5 | Sesgo, ideología y tribalismo | [N] | 4.500 |
| 6 | Ética de la investigación | `04-etica` [E] | 4.500 |

### Parte II — El diseño · ~26.000

| # | Capítulo | Origen | Objetivo |
|---|---|---|---|
| 7 | La pregunta de investigación | `05-pregunta` [E] | 4.000 |
| 8 | Revisión de literatura | `06-revision-literatura` [E] | 4.000 |
| 9 | Síntesis de evidencia: revisiones sistemáticas y meta-análisis | [N] | 4.500 |
| 10 | Marco teórico y teorización | `07-marco-teorico` [E] | 4.500 |
| 11 | Hipótesis, objetivos y variables | `08-hipotesis` [E] | 4.000 |
| 12 | Conceptualización y medición | [N] | 5.000 |

### Parte III — Inferencia y causalidad · ~24.000

*Parte enteramente nueva. Es el aparato conceptual que hoy falta y sin el cual la evaluación de impacto y los métodos comparados quedan colgando.*

| # | Capítulo | Origen | Objetivo |
|---|---|---|---|
| 13 | Probabilidad e inferencia | [N] | 5.000 |
| 14 | El p-valor y sus descontentos | [N] | 5.000 |
| 15 | Pensar causalmente: DAGs | [N] | 5.000 |
| 16 | El enfoque bayesiano | [N] | 4.500 |
| 17 | Causalidad en N pequeño: necesidad, suficiencia y mecanismos | [N] | 4.500 |

### Parte IV — Estrategias de diseño · ~22.500

| # | Capítulo | Origen | Objetivo |
|---|---|---|---|
| 18 | Cuantitativo, cualitativo, mixto | `09-enfoques` [E] | 4.000 |
| 19 | Diseños de investigación | `10-disenos` [E] | 4.500 |
| 20 | Diseños mixtos en serio | [N] | 4.500 |
| 21 | Selección de casos | [N] | 4.500 |
| 22 | Muestreo y potencia | `11-muestreo` [E] | 5.000 |

### Parte V — Producción de datos · ~30.500

| # | Capítulo | Origen | Objetivo |
|---|---|---|---|
| 23 | Encuestas y cuestionarios | `12-recoleccion` [S] | 4.500 |
| 24 | Experimentos de encuesta y viñetas | [N] | 4.000 |
| 25 | Entrevistas en profundidad | `12-recoleccion` [S] | 4.500 |
| 26 | Métodos grupales y participativos | [N] | 4.000 |
| 27 | Etnografía y observación | [N] | 4.500 |
| 28 | Fuentes secundarias, archivos y datos digitales | `12-recoleccion` [S] | 4.500 |
| 29 | Datos imperfectos: faltantes, atípicos y error de medición | [N] | 4.500 |

### Parte VI — Análisis cuantitativo · ~35.000

| # | Capítulo | Origen | Objetivo |
|---|---|---|---|
| 30 | Exploración y análisis descriptivo | `13-analisis` [E] | 4.000 |
| 31 | Regresión I: OLS y sus violaciones | [N] | 5.500 |
| 32 | Regresión II: variables dependientes limitadas | [N] | 5.000 |
| 33 | Datos jerárquicos, panel y supervivencia | [N] | 5.000 |
| 34 | Medición latente: factorial, SEM e IRT | [N] | 4.500 |
| 35 | Evaluación de impacto | `14-evaluacion-impacto` [E] | 6.000 |
| 36 | Machine learning y text-as-data | [N] | 5.000 |

### Parte VII — Análisis cualitativo y comparado · ~27.500

| # | Capítulo | Origen | Objetivo |
|---|---|---|---|
| 37 | Codificación y análisis temático | [N] | 5.000 |
| 38 | Tradiciones analíticas: teoría fundamentada, narrativo, discurso | [N] | 4.500 |
| 39 | QCA y métodos configuracionales | `15-metodos-comparados` [S] | 5.000 |
| 40 | Process tracing | `15-metodos-comparados` [S] | 4.500 |
| 41 | Estudios de caso y análisis histórico comparado | `15-metodos-comparados` [S] | 4.500 |
| 42 | Rigor y calidad en investigación cualitativa | [N] | 4.000 |

### Parte VIII — Inteligencia artificial y LLMs · ~48.000

| # | Capítulo | Origen | Objetivo |
|---|---|---|---|
| 43 | Qué hace un LLM (y qué no) | [N] | 5.500 |
| 44 | Buscar literatura sin fabricar una revisión | [N] | 4.500 |
| 45 | Extraer y sintetizar evidencia con IA | [N] | 4.500 |
| 46 | Escribir con IA sin tercerizar el pensamiento | [N] | 4.000 |
| 47 | Código y análisis con copilotos | [N] | 5.000 |
| 48 | LLMs como codificadores e instrumentos de medición | [N] | 5.000 |
| 49 | Prompts, RAG, agentes y flujos reproducibles | [N] | 5.000 |
| 50 | Evaluar LLMs sin enamorarse del benchmark | [N] | 5.000 |
| 51 | Integridad, privacidad, autoría y gobernanza | [N] | 5.000 |
| 52 | Estudiar LLMs: experimentos, simulación y consecuencias sociales | [N] | 4.500 |

### Parte IX — Comunicación y oficio · ~27.500

| # | Capítulo | Origen | Objetivo |
|---|---|---|---|
| 53 | Visualización de datos | `16-visualizacion` [E] | 5.000 |
| 54 | Escribir la tesis | `17-escribir` [E] | 4.500 |
| 55 | Resultados y discusión | `18-resultados` [E] | 4.500 |
| 56 | Reproducibilidad y flujo de trabajo | [N] | 4.500 |
| 57 | Errores más comunes | `19-errores` [E] | 5.000 |
| 58 | Después de la tesis | `20-despues` [E] | 4.000 |

**Total:** ~265.500 palabras (incluye código, tablas y callouts). Prosa neta estimada: ~220.000.

---

## 4. Contenido de los capítulos nuevos

### Parte I

**Cap. 4 — La crisis de replicación.** Va temprano a propósito: es la demostración empírica de que el campo falló en honestidad intelectual, y reencuadra todo lo que sigue. Open Science Collaboration 2015, Many Labs, tasas de replicación por subdisciplina. Grados de libertad del investigador (Simmons, Nelson & Simonsohn 2011), jardín de senderos que se bifurcan (Gelman & Loken 2013), HARKing, sesgo de publicación. Casos: Stapel, Ariely, Gino, *power posing*, *ego depletion*, priming social. Marco formal: Ioannidis 2005. Contracrítica obligatoria: ¿es la replicación exacta el estándar correcto en un campo donde el contexto es constitutivo?

**Cap. 5 — Sesgo, ideología y tribalismo.** Se argumenta como **problema de validez**, no como agravio político (ver D2). Duarte et al. 2015 y sus réplicas críticas. Evidencia sobre revisión por pares. *Concept creep* (Haslam 2016). Teorías infalsables y estructura *motte-and-bailey*. Investigación activista: cuándo el compromiso normativo contamina la inferencia. El mismo bisturí sobre la investigación "anti-woke", igual de expuesta al razonamiento motivado. Cierre en la causa estructural: Goodhart, Campbell, *publish or perish*.

### Parte II

**Cap. 9 — Síntesis de evidencia.** Protocolo de revisión sistemática, PRISMA, estrategia de búsqueda reproducible. Meta-análisis: tamaños de efecto, heterogeneidad ($I^2$), modelos de efectos fijos vs. aleatorios. Sesgo de publicación: gráficos de embudo, p-curve, selection models. Síntesis cualitativa: meta-etnografía, síntesis temática. Revisiones rápidas y de alcance. Herramientas de IA para cribado.

**Cap. 12 — Conceptualización y medición.** El hueco más caro de la versión previa. De concepto a indicador. Validez de contenido, constructo y criterio. Confiabilidad y por qué el alfa de Cronbach es mal indicador (omega). Escalas Likert: ordinal vs. intervalar y cuándo importa. Invarianza de medición: sin ella toda comparación entre grupos o países es inválida. Flake & Fried 2020 sobre la crisis de validez de medición. Conceptualización en la tradición cualitativa: Goertz, Sartori y el estiramiento conceptual.

### Parte III

**Cap. 13 — Probabilidad e inferencia.** Aleatorización, distribución muestral, TCL, error estándar. Intervalos de confianza y qué significan realmente. Bootstrap. Inferencia bajo muestreo no aleatorio: el problema que casi nadie declara.

**Cap. 14 — El p-valor y sus descontentos.** NHST: qué mide y qué no. Potencia y el sub-dimensionamiento endémico de las ciencias sociales. Tamaño de efecto. Comparaciones múltiples y FDR. Maldición del ganador. Declaración ASA 2016, Amrhein et al. 2019, debate sobre α = 0.005. Pruebas de equivalencia. Meehl y la crítica clásica al ritual del NHST.

**Cap. 15 — Pensar causalmente: DAGs.** Pearl. Criterio de puerta trasera. Confusores, mediadores, colliders. El desastre de "controlar por todo": buenos y malos controles (Cinelli, Forney & Pearl). Sesgo de selección y de colisión. Sensibilidad a variables omitidas (Oster 2019, E-values). Debe preceder al capítulo de evaluación de impacto.

**Cap. 16 — El enfoque bayesiano.** Priors, verosimilitud, posterior. Por qué un intervalo de credibilidad dice lo que la gente cree erróneamente que dice un IC frecuentista. Factores de Bayes. Regularización y encogimiento. McElreath, Gelman. Cuándo el bayesiano resuelve algo real y cuándo es cosmética.

**Cap. 17 — Causalidad en N pequeño.** El puente entre las dos culturas. Causalidad determinista vs. probabilística. Condiciones INUS, necesidad y suficiencia. Goertz & Mahoney, *A Tale of Two Cultures*. Mecanismos causales y qué cuenta como explicación. Coyuntura crítica, dependencia de trayectoria, equifinalidad. Fundamenta los caps. 39–41.

### Parte IV

**Cap. 20 — Diseños mixtos en serio.** Más allá de "hice encuestas y entrevistas". Tipologías (Creswell, Teddlie & Tashakkori). Secuencia, prioridad y punto de integración. *Joint displays*. Triangulación: qué es y qué no. Divergencia entre componentes: el hallazgo que la mayoría esconde. Análisis anidado (Lieberman 2005).

**Cap. 21 — Selección de casos.** Seawright & Gerring. Casos típicos, desviados, extremos, influyentes, cruciales. Sistemas más similares y más diferentes. Selección sobre la variable dependiente: cuándo es error fatal y cuándo es legítima. Selección de casos guiada por regresión. Cuántos casos y por qué.

### Parte V

**Cap. 24 — Experimentos de encuesta y viñetas.** Conjoint, *list experiments*, *endorsement experiments*, *priming*, viñetas factoriales. Deseabilidad social y medición de actitudes sensibles. Potencia en experimentos de encuesta. Validez externa de muestras en línea.

**Cap. 26 — Métodos grupales y participativos.** Grupos focales: cuándo aportan algo que la entrevista no. Dinámica grupal como dato y como amenaza. Investigación-acción participativa y la tradición latinoamericana (Fals Borda). Cartografía social, talleres. Rigor en contextos participativos.

**Cap. 27 — Etnografía y observación.** Observación participante y no participante. Acceso, negociación de entrada, informantes clave. Notas de campo: sistema, no memoria. Reflexividad y posicionalidad sin autoindulgencia. Etnografía multisituada y digital. Cuánto tiempo es suficiente.

**Cap. 28 — Fuentes secundarias, archivos y datos digitales.** Datos de encuesta secundaria y el problema de heredar el diseño ajeno. Archivos históricos y crítica de fuentes. Datos administrativos y enlace de registros. Scraping y APIs: viabilidad, ética y legalidad. Fuentes latinoamericanas concretas (ver §7).

**Cap. 29 — Datos imperfectos.** Faltantes: MCAR/MAR/MNAR, por qué la eliminación por lista sesga, imputación múltiple. Atípicos: cuándo son error y cuándo son el hallazgo. Error de medición y atenuación. Datos truncados y censurados.

### Parte VI

**Cap. 31 — Regresión I.** Los supuestos uno por uno y qué pasa cuando fallan. Heterocedasticidad, errores robustos, clustering y cuándo cambia la conclusión. Multicolinealidad y por qué casi todos se preocupan por la razón equivocada. Forma funcional. Interacciones e interpretación de términos de interacción, que la mayoría hace mal.

**Cap. 32 — Regresión II.** Logit/probit y la interpretación de coeficientes: efectos marginales, no *odds ratios* sueltos. Comparación de coeficientes entre modelos no lineales (el error de Mood). Multinomial y ordinal, supuesto de razones proporcionales. Conteos: Poisson, binomial negativa, exceso de ceros.

**Cap. 33 — Jerárquicos, panel y supervivencia.** Multinivel: intercepto y pendiente aleatorios, cuándo importa, cuántos grupos hacen falta. Efectos fijos vs. aleatorios y Hausman. Panel dinámico. Análisis de supervivencia e historia de eventos.

**Cap. 34 — Medición latente.** Análisis factorial exploratorio y confirmatorio. Índices de ajuste y su uso ritual. SEM: qué resuelve y qué no. Modelos de ecuaciones estructurales como afirmaciones causales encubiertas. IRT y sus ventajas sobre la teoría clásica de tests. Invarianza de medición aplicada.

**Cap. 36 — Machine learning y text-as-data.** Predicción vs. explicación (Breiman 2001, Shmueli 2010): la distinción que resuelve el 80% de la confusión. Sobreajuste, validación cruzada y fuga de datos. Clasificación supervisada, *topic models* y *embeddings* como representaciones. Bosques causales y ML para efectos heterogéneos. La IA generativa, la codificación con LLMs, RAG y agentes quedan deliberadamente en la Parte VIII. Crítica: cuándo ML es la herramienta correcta y cuándo es *cargo cult*.

### Parte VII

**Cap. 37 — Codificación y análisis temático.** Braun & Clarke paso a paso, incluida su propia corrección posterior sobre el uso mecánico de su método. Ciclos de codificación, libro de códigos, codificación inductiva vs. deductiva. Acuerdo intercodificador: cuándo tiene sentido calcularlo y cuándo es teatro positivista. Saturación: qué significa y por qué se abusa del término. Software (NVivo, Atlas.ti, taguette, `RQDA`).

**Cap. 38 — Tradiciones analíticas.** Teoría fundamentada y sus tres escuelas (Glaser, Strauss & Corbin, Charmaz) y en qué se contradicen. Análisis narrativo. Análisis del discurso: variantes crítica y foucaultiana, con evaluación honesta de sus problemas de falsabilidad. Fenomenología interpretativa. Análisis de contenido cuantitativo como puente.

**Cap. 42 — Rigor y calidad en investigación cualitativa.** Lincoln & Guba: credibilidad, transferibilidad, dependibilidad, confirmabilidad. Los ocho criterios de Tracy 2010. Transparencia y datos cualitativos abiertos: el debate DA-RT y sus objeciones legítimas. Reflexividad útil vs. confesional. Por qué "la muestra es pequeña" casi nunca es la crítica correcta a un estudio cualitativo, y cuál sí lo es.

### Parte VIII

**Cap. 43 — Qué hace un LLM (y qué no).** Tokens y predicción del siguiente token; preentrenamiento, ajuste de instrucciones y preferencias; contexto, temperatura y muestreo; modelo vs. producto vs. sistema. La alucinación se explica como consecuencia del objetivo generativo, no como accidente que desaparecerá con la próxima versión. Multimodalidad (texto, imagen, audio y video), OCR y transcripción como mediciones. Prompts, RAG, fine-tuning y adaptadores como estrategias distintas de personalización. Modelos abiertos, cerrados y locales; cuantización, destilación, versionado y deriva.

**Cap. 44 — Buscar literatura sin fabricar una revisión.** Descubrimiento, búsqueda, recuperación y cribado como tareas separadas. Cobertura, *recall*, sesgo anglófono y literatura latinoamericana. Citas inexistentes, metadatos mezclados y fuentes reales que no sostienen la afirmación. Protocolo reproducible de consultas y verificación contra el texto original. Comparación contra bases bibliográficas y cribado humano para decidir cuándo la asistencia compensa su costo de auditoría.

**Cap. 45 — Extraer y sintetizar evidencia con IA.** PDF, OCR, diseño de página, figuras, tablas y anexos; esquemas de extracción estructurada; respuestas ancladas en páginas y pasajes. Doble extracción, adjudicación, muestras de auditoría y propagación del error. Diferencia entre comprimir documentos y sintetizar convergencia, heterogeneidad y contraevidencia.

**Cap. 46 — Escribir con IA sin tercerizar el pensamiento.** Ideación, esquema, reescritura, traducción y contraargumentación. Falsa fluidez, homogeneización de voz y pérdida conceptual en la traducción. Responsabilidad autoral, dependencia y revisión por afirmación. La frontera entre asistencia legítima, uso declarable y sustitución fraudulenta se trata sin fingir que toda ayuda es equivalente.

**Cap. 47 — Código y análisis con copilotos.** Generación, explicación, depuración y revisión de código. Paquetes inventados, defaults invisibles, gráficos que calculan otra cosa y análisis conversacional sin trazabilidad. Sandboxes, secretos, ejecución segura, pruebas contra resultados conocidos y separación entre código que corre y análisis correcto. Datos sintéticos para probar pipelines, proteger acceso o aumentar entrenamiento: fidelidad, fuga, validación y prohibición de tratarlos como observaciones reales.

**Cap. 48 — LLMs como codificadores e instrumentos de medición.** Prompt, ejemplos y categorías como partes del instrumento. Gold standard, muestras ciegas, acuerdo humano-humano/humano-modelo, sensibilidad a modelo e idioma, abstención y adjudicación. Robustez a paráfrasis, ambigüedad, inyección en el texto y casos adversariales. Codificación inductiva, contexto latinoamericano y revalidación ante cualquier cambio. Este capítulo cubre **diseño y calibración del instrumento**; la evaluación del sistema completo pertenece al cap. 50. Conecta con @sec-ml-texto.

**Cap. 49 — Prompts, RAG, agentes y flujos reproducibles.** Prompt como especificación; recuperación, segmentación, ranking y generación como fuentes separadas de error. Agentes con herramientas, memoria y condiciones de detención. Inyección de prompts, permisos, observabilidad, reintentos y versionado. Cuándo un script determinista es mejor que un agente. Conecta con @sec-ml-texto y @sec-reproducibilidad.

**Cap. 50 — Evaluar LLMs sin enamorarse del benchmark.** Constructo, unidad, universo y costo del error. Prueba ciega, contaminación, baselines humanos y no-IA, métricas con incertidumbre, análisis por subgrupos y taxonomías de error. Robustez adversarial y evaluación multilingüe por país y variedad regional. LLM-as-a-judge, deriva longitudinal y evaluación conjunta de calidad, costo, latencia, privacidad y disponibilidad. Este capítulo cubre **validez de tarea y del sistema en uso**, no vuelve a diseñar el instrumento del cap. 48. Todo cambio de modelo, prompt, RAG o fine-tuning obliga a reevaluar.

**Cap. 51 — Integridad, privacidad, autoría y gobernanza.** Políticas editoriales 2024–2026, declaración de uso, responsabilidad y autoría. Datos confidenciales enviados a proveedores, consentimiento, retención, jurisdicción, propiedad intelectual y desigualdad de acceso. Energía, agua y costo computacional; accesibilidad, discapacidad, conectividad y barreras económicas. Soberanía de datos y capacidad institucional latinoamericana. Gobernanza proporcional al riesgo y respuesta ante incidentes.

**Cap. 52 — Estudiar LLMs: experimentos, simulación y consecuencias sociales.** Encuestas a personajes sintéticos, simulaciones multiagente y experimentos sobre modelos. Un LLM no es una muestra humana ni una población estable. Contaminación por datos públicos, antropomorfismo, unidad de análisis, independencia, validez ecológica y versionado. Adopción institucional, trabajo, autoridad epistémica y consecuencias sociales se distinguen del comportamiento del modelo en laboratorio. Una simulación aporta cuando permite probar teoría; no cuando imita distribuciones conocidas y las rebautiza como participantes.

**Mandato de la Parte VIII.** Cada capítulo incluye al menos un ejemplo latinoamericano sustantivo. Los capítulos de uso (44–47) comparan beneficios, costos y errores contra un flujo humano y una alternativa no generativa; no basta con enumerar fallos. Los capítulos 48–50 separan desarrollo, calibración y evaluación ciega. Las capacidades y políticas se identifican por sistema, versión y fecha.

### Parte IX

**Cap. 56 — Reproducibilidad y flujo de trabajo.** Estructura de proyecto, control de versiones, entornos (`renv`). Preregistro práctico y *registered reports*. Análisis multiverso y curvas de especificación. Cuadernos computacionales. Datos y código como productos citables. Fundamenta la trazabilidad exigida en la Parte VIII.

---

## 5. Rondas de ejecución

| Ronda | Contenido | Δ palabras |
|---|---|---|
| **5** | **Refactor estructural.** Renombrar archivos al esquema `PP-NN-slug.qmd` con `git mv`. Reordenar `_quarto.yml` a 8 partes. Crear los 27 archivos nuevos como esqueletos (título, etiqueta `{#sec-...}`, encabezados previstos, sin prosa). Actualizar subtítulo y fecha. Dividir `12-recoleccion` y `15-metodos-comparados`. | ~0 |
| **6** | Parte III completa (caps. 13–17) | +24.000 |
| **7** | Parte VI técnica (caps. 31, 32, 33, 34) | +20.000 |
| **8** | Parte VII: caps. 37, 38, 42 nuevos + expandir 39, 40, 41 | +19.000 |
| **9** | Parte V (caps. 24, 26, 27, 29 nuevos + 23, 25, 28 desde la división) | +30.000 |
| **10** | Parte I: caps. 4 y 5 nuevos + expandir 1, 2, 3, 6 | +15.000 |
| **11** | Parte II: caps. 9 y 12 nuevos + expandir 7, 8, 10, 11 | +15.000 |
| **12** | Parte IV: caps. 20 y 21 nuevos + expandir 18, 19, 22 | +14.000 |
| **13** | Parte VI restante: expandir 30 y 35, escribir 36 | +12.000 |
| **14** | Parte VIII, primera mitad: caps. 43–47 | +24.000 |
| **15** | Parte VIII, segunda mitad: caps. 48–52 | +24.000 |
| **16** | Parte IX: escribir 56 y expandir 53, 54, 55, 57 y 58 | +18.000 |
| **17** | Auditoría bibliográfica global (~350 entradas): depuración de duplicados, metadatos y registros de verificación acumulados en cada ronda | ±0 |
| **18** | Pasada de coherencia: referencias cruzadas, tono, ejercicios, index e intro finales | ±0 |

Al cierre de cada ronda: commit con mensaje `Ronda N: <resumen>` y push.

---

## 6. Convención de archivos

Esquema recomendado: **`PP-NN-slug.qmd`** donde `PP` es la parte y `NN` la posición dentro de la parte.

```
index.qmd
01-01-intro.qmd                 05-01-encuestas.qmd
01-02-para-que.qmd              05-02-experimentos-encuesta.qmd
01-03-paradigmas.qmd            05-03-entrevistas.qmd
01-04-replicacion.qmd           05-04-grupales.qmd
01-05-ideologia.qmd             05-05-etnografia.qmd
01-06-etica.qmd                 05-06-fuentes-secundarias.qmd
                                05-07-datos-imperfectos.qmd
02-01-pregunta.qmd
02-02-revision-lit.qmd          06-01-descriptivo.qmd
02-03-sintesis.qmd              06-02-regresion-1.qmd
02-04-marco-teorico.qmd         06-03-regresion-2.qmd
02-05-hipotesis.qmd             06-04-jerarquicos.qmd
02-06-medicion.qmd              06-05-medicion-latente.qmd
                                06-06-evaluacion-impacto.qmd
03-01-inferencia.qmd            06-07-ml-texto.qmd
03-02-pvalor.qmd
03-03-dags.qmd                  07-01-codificacion.qmd
03-04-bayesiano.qmd             07-02-tradiciones-cuali.qmd
03-05-causalidad-smalln.qmd     07-03-qca.qmd
                                07-04-process-tracing.qmd
04-01-enfoques.qmd              07-05-estudios-caso.qmd
04-02-disenos.qmd               07-06-rigor-cuali.qmd
04-03-mixtos.qmd
04-04-seleccion-casos.qmd       08-01-fundamentos-llm.qmd
04-05-muestreo.qmd              08-02-busqueda-literatura-ia.qmd
                                08-03-extraccion-sintesis-ia.qmd
08-04-escritura-ia.qmd          09-01-visualizacion.qmd
08-05-codigo-analisis-ia.qmd    09-02-escribir.qmd
08-06-codificacion-medicion-llm.qmd  09-03-resultados.qmd
08-07-prompts-rag-agentes.qmd   09-04-reproducibilidad.qmd
08-08-evaluacion-llm.qmd        09-05-errores.qmd
08-09-integridad-gobernanza-ia.qmd   09-06-despues.qmd
08-10-llm-objeto-investigacion.qmd

99-references.qmd
```

**Razón:** con 58 capítulos, insertar uno dentro de una parte no debe renumerar los prefijos de las partes posteriores. Renombrar siempre con `git mv` para preservar historia.

---

## 7. Bibliografía

De ~95 a **~350 entradas**. Convención de clave: apellido en minúsculas + año (`kuhn1996`); coautoría concatenada (`gubalincoln1994`).

**Núcleo técnico obligatorio por parte:**

- **I:** Ioannidis 2005 · Simmons, Nelson & Simonsohn 2011 · Gelman & Loken 2013 · Open Science Collaboration 2015 · Nosek et al. · Duarte et al. 2015 · Haslam 2016 · Meehl 1990
- **II:** Higgins & Green (Cochrane) · Page et al. 2021 (PRISMA) · Borenstein et al. · Flake & Fried 2020 · Goertz 2006 · Sartori 1970 · Adcock & Collier 2001
- **III:** Gelman, Hill & Vehtari 2020 · McElreath 2020 · Pearl & Mackenzie 2018 · Cinelli, Forney & Pearl 2024 · Cunningham 2021 · Huntington-Klein 2021 · Wasserstein & Lazar 2016 · Amrhein, Greenland & McShane 2019 · Lakens · Goertz & Mahoney 2012
- **IV:** Seawright & Gerring 2008 · Creswell & Plano Clark · Teddlie & Tashakkori · Lieberman 2005 · Cohen 1988
- **V:** Groves et al. · Tourangeau, Rips & Rasinski · Hainmueller, Hopkins & Yamamoto 2014 · Emerson, Fretz & Shaw · Little & Rubin 2019 · Salganik 2018
- **VI:** Wooldridge · Long 1997 · Mood 2010 · Snijders & Bosker · Kline (SEM) · Breiman 2001 · Shmueli 2010 · Grimmer, Roberts & Stewart 2022 · Athey & Imbens · Westreich & Greenland 2013 · Oster 2019
- **VII:** Braun & Clarke 2006 y 2019 · Charmaz 2014 · Saldaña · Tracy 2010 · Lincoln & Guba 1985 · Small 2009 · Ragin 2008 · Schneider & Wagemann 2012 · Beach & Pedersen 2019 · Mahoney 2015
- **VIII:** Bender et al. 2021 · Bommasani et al. 2021 · Mitchell et al. 2019 · Gebru et al. 2021 · Liang et al. (HELM) · Ji et al. 2023 · Messeri & Crockett 2024 · evidencia comparativa sobre anotación, agentes y participantes sintéticos · políticas oficiales 2024–2026
- **IX:** Nosek et al. 2018 (preregistro) · Simonsohn, Simmons & Nelson (curvas de especificación) · Steegen et al. 2016 (multiverso) · Wilson et al. (Good Enough Practices)

---

## 8. Fuentes de datos latinoamericanas para ejemplos

Mandato: los ejemplos priorizan América Latina. Reutilizar estas fuentes de forma recurrente para dar continuidad al libro.

| Fuente | Uso |
|---|---|
| LAPOP / Barómetro de las Américas | Actitudes políticas, comparación entre países, invarianza de medición |
| Latinobarómetro | Series de opinión pública, datos de panel repetido |
| CEPALSTAT | Indicadores socioeconómicos agregados |
| ENAHO (Perú), CASEN (Chile), ENIGH (México), EPH (Argentina), PNAD (Brasil) | Encuestas de hogares, diseño complejo, ponderadores |
| IPUMS-International | Censos armonizados, análisis multinivel |
| PISA / ERCE-UNESCO | Medición educativa, IRT, comparación internacional |
| PROGRESA/Oportunidades, Juntos, Bolsa Família | Evaluación de impacto (ya usados en el libro) |
| Portales de datos abiertos nacionales | Datos administrativos, enlace de registros |

---

## 9. Riesgos y mitigaciones

| Riesgo | Mitigación |
|---|---|
| El tono se pierde en los capítulos técnicos | Anatomía obligatoria de capítulo (ver instrucciones). Apertura provocadora y ejercicio final son innegociables |
| El libro se vuelve un manual de estadística de segunda | Doctrina D1: organizar por error, no por cálculo |
| El cap. 5 se lee como panfleto | Doctrina D2: escepticismo simétrico, contraevidencia obligatoria |
| Los capítulos cualitativos quedan como relleno | Doctrina D3: mismo estándar de rigor y misma extensión |
| Inconsistencia entre 58 capítulos escritos en 14 rondas | `.github/copilot-instructions.md` como fuente única de convenciones + ronda 18 de coherencia |
| La parte de IA se vuelve un catálogo de productos | Organizar por tarea, error y validación; interfaces concretas solo como ejemplos fechados |
| La parte de IA solo enumera fallos y se vuelve catastrofista | Cada capítulo de uso compara contra alternativas humanas y no-IA, e identifica cuándo la asistencia sí compensa el costo de validación |
| El estado del arte de IA caduca antes de publicar | Registrar modelo, versión y fecha; priorizar afirmaciones estructurales; auditoría de actualidad en ronda 18 |
| Un benchmark sustituye la validez de tarea | Cap. 50 exige evaluación ciega, baseline, subgrupos, incertidumbre y deriva |
| Referencias cruzadas rotas | Toda etiqueta de capítulo lleva prefijo `sec-`; verificación automatizada en ronda 18 |
| Citas inexistentes o mal atribuidas | Cada ronda registra fuente, pasaje, afirmación y límites; la ronda 17 audita el conjunto |
| Tiempo de render con 58 capítulos y código R | `freeze: auto` en `_quarto.yml` si el render se vuelve lento |

---

## 10. Estado

| Ronda | Estado |
|---|---|
| 1–4 | Completadas (expansión de los 20 capítulos originales, 52.500 palabras) |
| Fix cross-references `sec-` | Completado |
| **5 — Refactor estructural** | **Completado.** Repo migrado fuera de sincronización a `C:\Users\LucasSempe\repos\libro_metodologia`. 21 archivos renombrados con `git mv` al esquema `PP-NN-slug`. `12-recoleccion` dividido en 5 capítulos; `15-metodos-comparados` dividido en 3. 23 esqueletos creados. `_quarto.yml` reordenado a 8 partes y 49 capítulos. Subtítulo actualizado. Verificado: 49 etiquetas únicas, 28 referencias cruzadas, 0 huérfanas. |
| **Ampliación IA/LLMs — 2026-08-23** | **Esqueletos y arquitectura completados.** Nueva Parte VIII de 10 capítulos y 48.000 palabras; Comunicación y oficio pasa a Parte IX. Escritura pendiente en rondas 14–15. Total objetivo: 58 capítulos y ~265.500 palabras. |
| 6–18 | Pendientes |

### Notas de la Ronda 5

- El repositorio **ya no vive en Google Drive**. La copia antigua quedó intacta en `g:\Other computers\...\libro_metodologia` y puede borrarse cuando se confirme.
- Causa raíz del incidente de sincronización: 146 archivos `desktop.ini` inyectados dentro de `.git` (5 en `refs/`, 133 en `objects/`), que abortaban `git fetch` y produjeron un falso "branch behind". El clon nuevo nace limpio.
- Contenido migrado y su destino: triangulación y análisis anidado → `04-03-mixtos`; grupos focales → `05-04-grupales`; observación → `05-05-etnografia`; datos secundarios → `05-06-fuentes-secundarias`.
- **Deuda pendiente:** la sección "El consentimiento informado en la práctica" se eliminó de recolección y debe reubicarse en `01-06-etica.qmd` durante la Ronda 10.
- Los esqueletos llevan un comentario HTML `<!-- ESQUELETO — Ronda N -->` con el contenido planificado. No se renderiza.

