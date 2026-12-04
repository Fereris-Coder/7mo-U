# Guía Maestra de Estudio para Examen: Aplicaciones Móviles (1er Parcial)
**Carrera de Software en Línea — 7mo Semestre (UNIANDES)**  
**Docente:** Ing. Fausto Alberto Viscaino Naranjo  
**Estudiante:** Felipe Renato Ricaurte Solis  

---

## 🧭 Estructura General del Parcial
El contenido evaluable del 1er Parcial se divide en 3 bloques fundamentales:
1. **Fundamentos y Arquitectura Android (S1 - S2):** Conceptos, ciclo de vida, layouts, variables y mapeo de vistas.
2. **Componentes UI Avanzados (S2):** ListView, RadioButton, CheckBox, ExpandableListView y Adapters.
3. **Integración con Web Services y Base de Datos (S3 - S4):** Volley, JSON, PHP (Backend), MySQL y flujo CRUD.

---

## 📌 BLOQUE 1: Fundamentos de Android y Kotlin

### 1. Variables en Kotlin
* **`val` (Inmutable):** Solo lectura, no puede reasignarse una vez inicializada (equivalente a `final` o constante).  
  *Ejemplo:* `val pi: Double = 3.1416`
* **`var` (Mutable):** Puede cambiar su valor durante la ejecución.  
  *Ejemplo:* `var contador: Int = 0`
* **Inferencia de tipos:** Kotlin detecta automáticamente el tipo sin necesidad de escribirlo explícitamente (`val nombre = "Android"` es inferido como `String`).
* **Tipos de datos primitivos:** `Int`, `Double`, `Float` (sufijo `f`), `Boolean`, `String`, `Char` (comillas simples `'A'`), `Long` (sufijo `L`), `Short`.

### 2. Estructura y Ciclo de Vida de una Activity
* Una **Activity** representa una pantalla única con la que el usuario interactúa. Extiende de `AppCompatActivity`.
* **Registro obligatorio:** Toda Activity debe estar declarada en `AndroidManifest.xml` dentro de `<application>`. Si es la pantalla de inicio, lleva el filtro `android.intent.action.MAIN` y `android.intent.category.LAUNCHER`.
* **Ciclo de vida (en orden de ejecución):**
  1. `onCreate()`: Se crea la actividad, se infla el XML (`setContentView`) y se inicializan variables/vistas.
  2. `onStart()`: La actividad se hace visible para el usuario.
  3. `onResume()`: Pasa a primer plano y el usuario puede interactuar con ella.
  4. `onPause()`: Pierde el foco (por ejemplo, al abrir un diálogo o salir parcialmente).
  5. `onStop()`: Ya no es visible en pantalla.
  6. `onDestroy()`: Se destruye por completo y se libera la memoria.

### 3. Layouts Principales
* **`LinearLayout`:** Alinea sus elementos hijos en una sola dirección, definida por `android:orientation="vertical"` o `"horizontal"`.
* **`ConstraintLayout`:** Layout moderno y flexible que posiciona vistas mediante restricciones relativas (bordes superior, inferior, laterales con respecto al padre u otras vistas). Evita anidamientos innecesarios y optimiza el renderizado.
* **`RelativeLayout`:** Posiciona vistas en relación a otras vistas (`android:layout_below`, `layout_toRightOf`).
* **`ScrollView`:** Permite desplazamiento vertical cuando el contenido supera el tamaño de la pantalla física. Solo admite un único hijo directo.

### 4. Mapeo de Vistas (`findViewById`)
* `setContentView(R.layout.activity_main)`: Infla el archivo XML para convertirlo en objetos Java/Kotlin en memoria. **Debe llamarse obligatoriamente antes de cualquier `findViewById`**.
* `val txtUsu = findViewById<EditText>(R.id.txt_usu)`: Obtiene la referencia en código del control visual a través de la clase autogenerada `R.id.*`.
* `btnIngresar.setOnClickListener { ... }`: Listener o callback que captura el evento clic del usuario.

### 5. Navegación entre Pantallas y Paso de Parámetros (`Intent`)
* **Intent Explícito:** Se usa para navegar entre actividades de la misma aplicación.
  ```kotlin
  val intent = Intent(this, Contactos::class.java)
  intent.putExtra("cod_persona", codigo) // Enviar dato
  startActivity(intent)
  ```
* **Recuperar datos en la Activity destino:**
  ```kotlin
  val cod = intent.getStringExtra("cod_persona") // Recibir dato
  ```

---

## 📌 BLOQUE 2: Componentes UI Avanzados

| Componente | Tipo de Selección | Requiere Adapter | Método / Propiedad Clave | Caso de Uso Típico |
|---|---|---|---|---|
| **`ListView`** | Selección de ítem | **Sí** (`ArrayAdapter` o personalizado) | `setOnItemClickListener { ... }` | Lista simple de contactos, ciudades, productos |
| **`CheckBox`** | Múltiple e independiente | No | `isChecked` / `setOnCheckedChangeListener` | Preferencias, opciones múltiples (ej. ingredientes) |
| **`RadioButton`** | Exclusiva (1 sola) | No | `isChecked` / agrupado en **`RadioGroup`** | Género, método de pago, opción correcta en quiz |
| **`RadioGroup`** | Contenedor | No | `checkedRadioButtonId` / `clearCheck()` | Agrupa RadioButtons para garantizar exclusividad |
| **`ExpandableListView`** | Jerárquica (Padre/Hijo) | **Sí** (`BaseExpandableListAdapter`) | `setOnChildClickListener` / `setOnGroupExpandListener` | Categorías con submenús, menús de restaurantes |

> [!IMPORTANT]
> **Pregunta típica de examen:** ¿Por qué un `RadioButton` debe ir dentro de un `RadioGroup`?  
> **Respuesta:** Para garantizar la selección mutuamente exclusiva; al marcar un RadioButton, el RadioGroup desmarca automáticamente a todos los demás del mismo grupo.

---

## 📌 BLOQUE 3: Integración Web Service (Android + Volley + PHP + MySQL)

### 1. Configuración de Red en Android
* **Permiso en `AndroidManifest.xml`:**
  ```xml
  <uses-permission android:name="android.permission.INTERNET" />
  ```
  *(Sin este permiso la aplicación arroja `SecurityException` al intentar conectarse).*
* **Tráfico en texto plano (HTTP sin SSL):**
  ```xml
  <application android:usesCleartextTraffic="true" ...>
  ```
  *(Obligatorio desde Android 9 / API 28 para comunicarse con servidores locales `http://` como XAMPP o MAMP).*
* **Dirección IP del localhost en el Emulador Oficial de Android:**
  * La IP especial es **`10.0.2.2`**.
  * En el emulador, `10.0.2.2` apunta al `localhost` / `127.0.0.1` de la computadora anfitriona donde corre Apache/PHP.

### 2. Librería Volley
* Es una biblioteca desarrollada por Google para gestionar peticiones de red asíncronas de manera rápida y eficiente en Android.
* **Componentes clave de Volley:**
  * `RequestQueue`: Cola que gestiona el despacho y ejecución en segundo plano de las peticiones HTTP (`Volley.newRequestQueue(context)`).
  * `JsonObjectRequest`: Clase que construye una petición HTTP (GET, POST, etc.) enviando y recibiendo objetos `JSONObject`.
  * `rq.add(jsor)`: Método indispensable para encolar y disparar la petición en la red.
* **Estructura típica de una petición POST con Volley:**
  ```kotlin
  val url = "http://10.0.2.2/ws26/persona.php"
  val datos = JSONObject()
  datos.put("accion", "loggin")
  datos.put("usuario", txtUsu.text.toString())
  datos.put("clave", txtCla.text.toString())

  val rq = Volley.newRequestQueue(this)
  val jsor = JsonObjectRequest(
      Request.Method.POST,
      url,
      datos,
      { response ->
          // Lambda de éxito: procesar JSONObject de respuesta
          val estado = response.getBoolean("estado")
      },
      { error ->
          // Lambda de fallo: manejar errores de red o timeout
          Toast.makeText(this, error.message, Toast.LENGTH_SHORT).show()
      }
  )
  rq.add(jsor)
  ```

### 3. Backend PHP y Patrón de Acciones
En el servidor PHP (`persona.php`), se recibe la petición mediante:
```php
header('Content-Type: application/json; charset=utf-8');
$post = json_decode(file_get_contents('php://input'), true);
```
*(Se usa `php://input` porque Volley envía los datos en el cuerpo crudo como `application/json`, por lo que la superglobal `$_POST` llega vacía).*

#### Las 5 Acciones del Web Service (`persona.php`):
1. **`loggin`:** Valida usuario (`ci_persona`) y clave (`clave_persona`).  
   *SQL:* `SELECT cod_persona FROM persona WHERE ci_persona='%s' AND clave_persona='%s'`  
   *Salida JSON:* `{"estado": true, "codigo": "1"}` o `{"estado": false, "mensaje": "..."}`
2. **`vcedula`:** Verifica si una cédula ya existe en la base de datos antes de registrar una cuenta.  
   *SQL:* `SELECT ci_persona FROM persona WHERE ci_persona='%s'`  
   *Salida JSON:* Si existe `{"estado": true, "mensaje": "cedula registrada"}`; si está disponible `{"estado": false, "mensaje": "OK"}`.
3. **`cuenta` (o `crear`):** Inserta un nuevo usuario en la tabla `persona`.  
   *SQL:* `INSERT INTO persona (ci_persona, nom_persona, ape_persona, clave_persona, correo_persona) VALUES ('%s','%s','%s','%s','%s')`  
   *Salida JSON:* `{"estado": true, "mensaje": "Cuenta creada"}`.
4. **`consulta`:** Obtiene los datos personales de un usuario por su código.  
   *SQL:* `SELECT * FROM persona WHERE cod_persona='%s'`  
   *Salida JSON:* `{"estado": true, "persona": {"codigo": "...", "nombre": "...", "apellido": "..."}}`.
5. **`cclave`:** Actualiza la contraseña validando previamente cédula y correo.  
   *SQL:* `UPDATE persona SET clave_persona='%s' WHERE ci_persona='%s' AND correo_persona='%s'`  
   *Salida JSON:* `{"estado": true, "mensaje": "clave actualizada"}`.

### 4. Parseo de JSON anidado en Kotlin
Cuando la respuesta del servidor contiene objetos anidados:
```kotlin
// Respuesta: {"estado": true, "persona": {"nombre": "Fausto", "apellido": "Viscaino"}}
val personaObj = response.getJSONObject("persona")
val nombre = personaObj.getString("nombre")
val apellido = personaObj.getString("apellido")
```

---

## 🎯 Preguntas y Respuestas Clave de la Evaluación Formativa Oficial

1. **¿Qué devuelve `vcedula` si la cédula ya existe?**  
   👉 **`estado true` y el mensaje `"cedula registrada en el sistema"`** (o el número de filas `mysqli_num_rows > 0`).
2. **¿Por qué se llama a `vcedula` antes de `cuenta`?**  
   👉 **Para no registrar una cédula repetida** y evitar violaciones de clave primaria / unicidad en la base de datos.
3. **¿Qué sentencia SQL usa la acción `cuenta`?**  
   👉 **`INSERT INTO persona (...) VALUES (...)`**
4. **¿Cómo llega el código a Contactos?**  
   👉 **Con `putExtra` en el login y `getStringExtra` en Contactos** a través de un `Intent`.
5. **¿Cómo se leen el nombre y el apellido de la respuesta JSON?**  
   👉 **`response.getJSONObject("persona").getString(...)`**
6. **¿Qué error ocurre si en Android no se agrega el permiso INTERNET?**  
   👉 Arroja un error de seguridad en tiempo de ejecución: **`SecurityException`**.
7. **¿Por qué se requiere `android:usesCleartextTraffic="true"` en AndroidManifest?**  
   👉 Porque a partir de Android 9 (API 28), el sistema bloquea por defecto el tráfico HTTP sin cifrar (puerto 80) y exige HTTPS; esta propiedad habilita las conexiones locales HTTP hacia el servidor de desarrollo.
8. **¿Cuál es la función de `php://input` en PHP al trabajar con Volley?**  
   👉 Permite leer el flujo de datos crudo (*raw body*) de la petición HTTP, ya que Volley envía el JSON como `application/json`, contenido que no se parsea en la superglobal `$_POST`.
9. **¿Qué diferencia existe entre `ListView` y `ExpandableListView`?**  
   👉 `ListView` presenta una lista plana de elementos de un solo nivel gestionada por `ArrayAdapter`, mientras que `ExpandableListView` soporta una jerarquía de dos niveles (grupos e hijos expandibles) mediante `BaseExpandableListAdapter`.
10. **¿Cuál es la diferencia entre `val` y `var` en Kotlin?**  
    👉 `val` es inmutable (de solo lectura / constante, no se puede reasignar) y `var` es mutable (su valor puede modificarse durante el ciclo de vida del programa).
