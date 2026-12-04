# Tarea Semana 2 – RadioButtons (Aplicaciones Móviles)
**Autor:** Felipe Renato Ricaurte Solis · **Docente:** Ing. Fausto Alberto Viscaino Naranjo

Una sola app con un **menú principal** y **5 pantallas** (una por ejercicio):

| # | Pantalla | Archivos |
|---|----------|----------|
| 1 | Encuesta de Satisfacción | `EncuestaActivity.kt` + `activity_encuesta.xml` |
| 2 | Selector de Tema | `TemaActivity.kt` + `activity_tema.xml` |
| 3 | Quiz Simple | `QuizActivity.kt` + `activity_quiz.xml` |
| 4 | Calculadora de Propinas | `PropinaActivity.kt` + `activity_propina.xml` |
| 5 | Conversor de Unidades | `ConversorActivity.kt` + `activity_conversor.xml` |

---

## Cómo montarlo en Android Studio (5 minutos)

1. **File → New → New Project → Empty Views Activity** (la de Views/XML, NO la de Compose).
2. Configura exactamente:
   - **Name:** `RadioButtons`
   - **Package name:** `com.example.radiobuttons`
   - **Language:** Kotlin · **Minimum SDK:** API 24
3. Espera a que termine el *Gradle sync*.
4. Cambia la vista del panel izquierdo de **Android** a **Project** y copia/reemplaza desde este zip a `app/src/main/`:
   - `java/com/example/radiobuttons/` → los 6 archivos `.kt` (reemplaza `MainActivity.kt`)
   - `res/layout/` → los 6 archivos `.xml` (reemplaza `activity_main.xml`)
   - `res/values/strings.xml` → reemplaza el existente
   - `AndroidManifest.xml` → reemplaza el existente
5. **Build → Rebuild Project** y ejecuta ▶ en tu Samsung o emulador.

> Si al crear el proyecto le pones otro nombre, en `AndroidManifest.xml` cambia `@style/Theme.RadioButtons` por `@style/Theme.TuNombre` (lo ves en `res/values/themes.xml`), y la primera línea `package` de cada `.kt` por tu paquete.

---

## Conceptos clave que se usan (para explicarlos en el video)

- **RadioGroup**: agrupa RadioButtons para que solo se pueda marcar **uno**.
- **`checkedRadioButtonId`**: devuelve el id del RadioButton marcado (o **-1** si ninguno).
- **`when`**: según el id marcado decide qué hacer (igual que en clase con `rb_pequena`/`rb_grande`).
- **`setOnCheckedChangeListener`**: reacciona en el momento en que el usuario cambia de opción (Conversor).
- **`clearCheck()`**: desmarca todo el grupo (botón Reiniciar del Quiz).
- **`check(id)`**: marca un RadioButton por código (el Selector de Tema marca el tema guardado).
- **`AppCompatDelegate.setDefaultNightMode()`** + **SharedPreferences**: aplican y guardan el tema.
- **Intent**: navegación del menú a cada Activity; `finish()` para volver.

---

## Guion sugerido del video (8–10 min)

**0:00 – Intro (30 s).** Nombre, materia, "Tarea Semana 2: RadioButtons". Muestra el árbol del proyecto: 6 Activities, 6 layouts, `strings.xml` y el Manifest con las Activities registradas.

**Para cada ejercicio (≈1:30 c/u): primero el código, luego el funcionamiento.**

1. **Encuesta** – Muestra el `RadioGroup rg_calificacion` en el XML. En Kotlin: la validación `== -1`, el `when` que traduce el id a "Excelente/Bueno/Regular/Malo". Demo: pulsar Enviar sin marcar (aparece el Toast), luego marcar Excelente y luego Malo para ver el resumen con estrellas y colores distintos.
2. **Selector de Tema** – Explica `check()` para marcar el tema guardado y `setDefaultNightMode()`. Demo: Oscuro → Aplicar (toda la app se pone oscura), volver al menú para mostrar que se mantiene, luego Claro y Sistema.
3. **Quiz** – Muestra la lista `preguntas` (RadioGroup + respuesta correcta) y el `forEachIndexed` que suma el puntaje. Demo: responder con 2 errores a propósito → 3/5, Reiniciar, luego todas bien → 5/5.
4. **Propinas** – `toDoubleOrNull()` para validar, `when` para el porcentaje y la fórmula. Demo: monto vacío (muestra error), luego $45.80 con 10 %, 15 % y 20 %.
5. **Conversor** – Explica que `setOnCheckedChangeListener` muestra/oculta los campos con `View.VISIBLE / View.GONE`. Demo: elegir Longitud (aparece campo metros), Peso (campo kg), Temperatura (campo °C, prueba un valor negativo como -10).

**Cierre (20 s).** Conclusión: RadioButtons dentro de un RadioGroup garantizan una única selección, y con `checkedRadioButtonId` + `when` se toma la decisión en Kotlin.

**Tips de grabación:** OBS Studio o la grabadora de Windows (Win + Alt + R). Pon Android Studio y el *Running Devices* (espejo del teléfono) lado a lado como en tu captura. Sube a YouTube como **No listado** y pega ese link en la tarea.
