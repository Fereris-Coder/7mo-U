# Taller Práctico de Redacción Científica

**Asignatura:** Documentos Científicos  
**Programa:** Ingeniería de Software (7mo Semestre)  
**Competencia desarrollada:** Comunicación escrita clara, precisa y objetiva.  
**Entregable:** Taller práctico de análisis, corrección, reescritura y justificación.

---

## 1. Fundamentación Teórica del Lenguaje Científico

Para garantizar la validez, comprensión y reproducibilidad del conocimiento en ingeniería de software, la redacción técnica y académica se rige por tres principios ineludibles:

1. **Claridad:** Empleo de lenguaje unívoco y denotativo, donde cada término exprese exactamente lo que pretende transmitir sin dar lugar a múltiples interpretaciones. Se suprimen metáforas, ambigüedades y oraciones excesivamente complejas.
2. **Precisión:** Uso riguroso del léxico disciplinar propio de la ingeniería y medición estricta de variables. Se proscriben calificativos abstractos (*mucho, rápido, importante, gigantesco*) o términos informales de divulgación/marketing (*boosting, revolucionario, vibe*).
3. **Objetividad y Neutralidad:** Presentación despersonalizada de metodologías, datos empíricos y hallazgos. Se eliminan juicios de valor moral, sesgos emocionales, retórica entusiasta y el uso de la primera persona gramatical (*yo creo, nosotros esperamos, debemos hacer*).

---

## 2. Caso de Estudio 1: Interacción Humano-IA en Desarrollo de Software

* **Referencia del documento:** Terragni, V. et al. (2023). *The Future of Software Engineering in an AI-Driven World*. IEEE / Research Preprint.
* **Dominio temático:** Productividad, adopción de Large Language Models (LLMs) y colaboración humano-máquina.

### A. Fragmento Original Analizado
> *"AI systems such as LLMs are playing an **increasingly important role** in **boosting** software development productivity. In the next years, **we expect** a growing **symbiotic partnership** between human developers and AI. The research community **cannot afford to overlook** this trend; **we must address** the key research challenges posed by this integration."*

### B. Matriz de Análisis de Términos y Diagnóstico de Fallas

| Término original en el extracto | Principio transgredido | Problema identificado en lenguaje científico | Propuesta de reemplazo técnico |
| :--- | :--- | :--- | :--- |
| **"increasingly important role"** | **Precisión** | Calificativo vago e indefinido. No proporciona métricas cuantitativas de adopción ni magnitud del efecto observado. | *"un incremento verificable en la tasa de adopción"* o *"un impacto medible"* |
| **"boosting"** | **Claridad / Registro formal** | Coloquialismo anglosajón común en marketing técnico, carente de rigor lexicográfico para un contexto formal. | *"incrementar"*, *"optimizar el rendimiento"* o *"reducir los tiempos de entrega"* |
| **"we expect"** | **Objetividad** | Uso de la primera persona plural e introducción de expectativas/deseos de los autores en lugar de proyecciones basadas en datos. | *"las proyecciones indican que"*, *"se estima empíricamente que"* |
| **"symbiotic partnership"** | **Claridad / Precisión** | Metáfora biológica ambigua. Carece de constructo operacional para modelar la interacción software/humano. | *"flujos de trabajo interactivos"* o *"paradigma de interacción humano-computador (HCI)"* |
| **"cannot afford to overlook" / "we must address"** | **Objetividad** | Tono admonitorio, urgente y prescriptivo. Emite un juicio de valor moral sobre las prioridades de la comunidad científica. | *"constituye una prioridad investigativa"*, *"requiere la formalización de líneas de estudio"* |

### C. Párrafo Reescrito

* **Versión en Español:**
  > *"La integración de modelos de lenguaje extenso (LLM) genera un incremento verificable en la tasa de entrega y mantenimiento del software. Las tendencias observadas proyectan una transición hacia esquemas formales de interacción humano-computador en las fases de codificación y depuración. En consecuencia, la evaluación empírica de la consistencia, confiabilidad y seguridad del código generado constituye un área prioritaria de investigación."*

* **Versión en Inglés (formato IEEE/ACM):**
  > *"The adoption of Large Language Models (LLMs) contributes to a measurable increase in software development throughput. Current empirical trends indicate a transition toward structured human-computer interaction workflows. Consequently, evaluating the reliability and security of AI-generated artifacts constitutes a research priority."*

### D. Justificación de las Correcciones
1. **Desmetaforización:** La expresión figurativa *"asociación simbiótica"* fue sustituida por constructos consolidados de la ingeniería de software (*esquemas de interacción humano-computador*, *flujos de trabajo*).
2. **Impersonalidad y Neutralidad:** Se eliminaron las formas en primera persona (*we expect, we must*), reemplazándolas por construcciones pasivas e impersonales (*las tendencias proyectan*, *constituye una prioridad*), garantizando imparcialidad epistémica.
3. **Formalización Léxica:** Se descartó el término coloquial *"boosting"* en favor de parámetros operacionales (*tasa de entrega*, *mantenimiento*), vinculando el texto a variables evaluables.

---

## 3. Caso de Estudio 2: Síntesis Asistida y "Vibe Coding"

* **Referencia del documento:** IEEE Access (Doc. 11303023) / Al-Kindi JCSTS (2025).
* **Dominio temático:** Síntesis probabilística de código a partir de especificaciones en lenguaje natural.

### A. Fragmento Original Analizado
> *"Software development is undergoing a **huge revolution** because vibe coding is becoming **super popular**, making coding **extremely easy** for anyone. We believe this new magic will soon eliminate traditional programming entirely."*

### B. Matriz de Análisis de Términos y Diagnóstico de Fallas

| Término original en el extracto | Principio transgredido | Problema identificado en lenguaje científico | Propuesta de reemplazo técnico |
| :--- | :--- | :--- | :--- |
| **"huge revolution" / "super popular"** | **Objetividad y Precisión** | Uso de hipérboles y superlativos sensacionalistas. No aporta estadísticas ni referencias muestrales. | *"una transición metodológica caracterizada por un incremento en la tasa de adopción"* |
| **"extremely easy" / "magic"** | **Claridad y Objetividad** | Descriptores esotéricos e informales. Ocultan los mecanismos computacionales reales y la complejidad subyacente. | *"abstracción de la sintaxis formal mediante inferencia probabilística en lenguaje natural"* |
| **"We believe"** | **Objetividad** | Declaración de creencia subjetiva o acto de fe, carente de sustento en evidencia experimental. | *"Los modelos teóricos y la evidencia preliminar sugieren que"* |
| **"eliminate traditional programming entirely"** | **Precisión** | Generalización absoluta y categórica no comprobada empíricamente (falta de matiz científico o *hedging*). | *"reconfigura la distribución del esfuerzo cognitivo hacia tareas de validación y arquitectura"* |

### C. Párrafo Reescrito
> *"La ingeniería de software experimenta una evolución metodológica impulsada por herramientas de síntesis generativa, las cuales reducen la barrera sintáctica mediante interfaces basadas en lenguaje natural. La evidencia preliminar sugiere que este paradigma no suprime la labor de desarrollo, sino que redistribuye el esfuerzo cognitivo hacia la verificación formal, auditoría de seguridad y especificación rigurosa de requerimientos."*

### D. Justificación de las Correcciones
1. **Descarte de sensacionalismo:** Se eliminaron los superlativos informales (*huge, super, extremely*) a favor de una descripción fenomenológica sobria y técnica.
2. **Definición de mecanismos subyacentes:** En vez de atribuir efectos a *"magia"* o *"facilidad extrema"*, se explicitó el mecanismo tecnológico (*reducción de la barrera sintáctica mediante procesamiento de lenguaje natural*).
3. **Cautela Epistémica (*Hedging*):** Se sustituyó una afirmación dogmática (*"eliminará por completo"*) por una formulación probabilística y matizada acorde a los estándares de la investigación científica contemporánea.

---

## 4. Cuadro Comparativo de Buenas Prácticas de Redacción

| Redacción Deficiente / Informal ❌ | Redacción Científica Corregida ✔ | Criterio aplicado |
| :--- | :--- | :--- |
| *"Creemos que la aplicación es súper rápida."* | *"Las pruebas de estrés determinaron una latencia media de 120 ms bajo una carga de 1000 RPS."* | **Precisión y Cuantificación** |
| *"Esta tecnología es mágica y revolucionará todo."* | *"El algoritmo propuesto optimiza la complejidad temporal de O(n²) a O(n log n)."* | **Claridad y Objetividad** |
| *"Debemos cambiar el framework urgentemente."* | *"Se sugiere evaluar la migración técnica a partir de los indicadores de mantenibilidad obtenidos."* | **Neutralidad e Impersonalidad** |
| *"El software quedó perfecto sin ningún error."* | *"El artefacto superó el 99.2% de los casos de prueba unitarios y de regresión."* | **Evidencia Empírica y Verificabilidad** |
