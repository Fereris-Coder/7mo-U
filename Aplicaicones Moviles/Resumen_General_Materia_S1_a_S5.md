# Mapa y Resumen General — Aplicaciones Móviles (UNIANDES)
**Docente:** Ing. Fausto Alberto Viscaino Naranjo  
**Estudiante:** Felipe Renato Ricaurte Solis | 7mo Semestre — Software en Línea  

---

## 📁 Estructura Organizada de Tu Carpeta
- **`00_Introduccion/`**: Sílabo oficial (`Silabo_AplicacionesMoviles.pdf`), Ficha docente, Horario, Indicaciones, Bibliografía, Rúbrica y Ruta de aprendizaje general.
- **`S1/`**: Semana 1 — Introducción a TIC móviles, Sistemas Operativos, estructura de Android Studio y mapeo de elementos + Tarea 1.
- **`S2/`**: Semana 2 — Variables Kotlin (`val`/`var`), Activities, Ciclo de vida, Layouts, `Intent`, `ListView`, `CheckBox`, `RadioButton`, `ExpandableListView`.
- **`S3/`**: Semana 3 — Almacenamiento remoto con Web Services y JSON, estructura de servicios PHP + video entrega S3.
- **`S4/`**: Semana 4 — CRUD completo con Volley + PHP + MySQL (`Proyecto_Android_Volley_Ws.pdf`, `db_agenda24.sql`, Guía 1er Parcial).
- **`S5/`**: Semana 5 — **Ionic Framework** (Angular + Capacitor), estructura de proyectos, comandos CLI y vistas/componentes UI.
- **`Semana 3 - Personas/Agenda/`**: Proyecto Android Studio integrador (Login, Registro, Recuperar Clave, Verificar Cédula, Contactos CRUD).
- **`Tarea 2/RadioButtons/`**: Proyecto Android Studio de la Tarea 2.
- **`Recordings/`**: Grabaciones de clases sincrónicas.

---

## 📚 Resumen de Contenidos por Semana

### 🔹 1er Parcial — Desarrollo Nativo Android (Kotlin + Volley + PHP/MySQL)
1. **Semana 1 — Fundamentos y Android Studio:**
   - Generaciones móviles (1G voz analógica, 2G digital/SMS, 3G internet/smartphones, 4G LTE, 5G).
   - Tipos de apps: Nativas (Android Studio/Xcode), Híbridas (una sola base de código), Web y PWA (funcionan offline).
   - Estructura de proyecto Android (`AndroidManifest.xml`, `res/layout`, `java/kotlin`, `build.gradle.kts`) y mapeo (`setContentView`, `findViewById`).
2. **Semana 2 — Kotlin, Navegación y Componentes UI:**
   - Variables (`val` inmutable vs `var` mutable) y tipos de datos.
   - Ciclo de vida de una `Activity`: `onCreate` ➔ `onStart` ➔ `onResume` ➔ `onPause` ➔ `onStop` ➔ `onDestroy`.
   - Layouts (`LinearLayout`, `ConstraintLayout`, `RelativeLayout`, `ScrollView`) y navegación con `Intent` + `putExtra` / `getStringExtra`.
   - Componentes avanzados: `RadioButton` dentro de `RadioGroup` (selección única), `CheckBox` (múltiple), `ListView` (`ArrayAdapter`), `ExpandableListView` (`BaseExpandableListAdapter`).
3. **Semana 3 — Web Services y JSON:**
   - Permisos en Manifest: `INTERNET` y `usesCleartextTraffic="true"`. IP del localhost en emulador: `10.0.2.2`.
   - Librería **Volley** (`RequestQueue`, `JsonObjectRequest`, `rq.add()`).
   - Backend PHP leyendo JSON crudo con `json_decode(file_get_contents('php://input'), true)`.
4. **Semana 4 — CRUD Completo (`Agenda`):**
   - Acciones en `persona.php`: `loggin`, `vcedula`, `crear`/`cuenta`, `consulta`, `cclave`.
   - Acciones en `contacto.php`: `listar`, `insertar`, `actualizar`, `eliminar` usando `RecyclerView` + `AlertDialog`.

---

### 🔹 2do Parcial — Desarrollo Híbrido con Ionic Framework (Semana 5 en adelante)
5. **Semana 5 — Ionic Framework, Estructura y Componentes UI:**
   - **¿Qué es Ionic?:** Framework open source para apps híbridas multiplataforma (Android, iOS, Web/PWA) con una sola base de código usando **HTML5, CSS3, TypeScript + Angular + Capacitor**.
   - **Requisitos:** Node.js 18+, Angular CLI (`npm i -g @angular/cli`), Ionic CLI (`npm i -g @ionic/cli`).
   - **Comandos esenciales:**
     - `ionic start miApp blank --type=angular` (plantillas: `blank`, `tabs`, `sidemenu`)
     - `ionic serve` (levantar servidor local en navegador)
     - `ionic generate page nombre` (crear nueva página)
   - **Estructura de una página Ionic:** `<ion-header>` + `<ion-toolbar>` + `<ion-title>`, `<ion-content>`, `<ion-footer>`.
   - **Comunicación HTML ↔ TypeScript:** Interpolación `{{ variable }}`, eventos `(click)="metodo()"`, enlace bidireccional `[(ngModel)]="campo"`, `signal()`.
   - **Componentes principales:** `ion-button` (`color`, `fill`, `expand`, `shape`, `disabled`), `ion-list` / `ion-item` / `ion-label`, `ion-input`, `ToastController`, `LoadingController`, `ModalController` / `ion-modal`.
- **Semanas futuras (S6–S9 según temario):** Rutas y navegación (`Routers`), variables de sesión (`Capacitor`), CRUD con Web Services desde Ionic y Evaluación Final.

---

## ✅ Estado de Tareas y Evaluaciones en Blackboard

| Actividad | Fecha Límite | Estado |
|---|---|---|
| Semana 1: Línea de Tiempo Evolución Smartphone | 06/11/2026 | ✅ Calificado |
| Semana 2: RadioButtons | 12/11/2026 | ✅ Calificado |
| Semana 3: Personas (Verificar Cédula) | 20/11/2026 | ✅ Calificado |
| Evaluación 1er Parcial | 22/11/2026 | ✅ Calificado |
| Semana 4: Crear Cuenta Personas | 26/11/2026 | ✅ Enviado (Sin calificar) |
| **Semana 5: Desarrolla una calculadora Básica** | **03/12/2026 23:59** | ⏳ **Pendiente (Sin abrir — 10 pts)** |
