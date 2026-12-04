# Guion Rápido y Directo para Video: Semana 3 - Verificar Cédula

**Objetivo:** Cumplir al 100% con la rúbrica (10/10) en un video corto de 2 a 3 minutos.

---

## 📍 Preparación Antes de Grabar
1. Abre **Android Studio** con:
   - `activity_verificar_cedula.xml` en modo Split (diseño y código).
   - `VerificarCedula.kt` abierto.
   - El emulador o tu celular ya conectado y corriendo la aplicación.
2. Abre **VS Code** con:
   - `persona.php` y `cls_persona.php` (mostrando la acción `vcedula`).
3. Ten a mano dos números de cédula para la prueba:
   - **Cédula registrada (de la BD):** `1803610920`
   - **Cédula disponible (nueva):** `1850123456`

---

## 🎬 Paso a Paso del Video

### [00:00 - 00:25] Paso 1: Introducción y Layout
* **Dónde ubicarte:** Android Studio, pestaña `activity_verificar_cedula.xml`.
* **Qué decir:**
> *"Saludos cordiales, estimado ingeniero. Mi nombre es Felipe Renato Ricaurte Solis. Para esta actividad de la Semana 3 he desarrollado la pantalla **VerificarCédula**.  
> En el diseño contamos con un `EditText` numérico `txt_cedula` limitado a 10 caracteres, el botón `btn_verificar` y un `TextView` `txt_resultado` para mostrar la respuesta del servicio con IDs limpios y ordenados."*

---

### [00:25 - 01:00] Paso 2: Código Kotlin (Validación, Volley y Manejo de Errores)
* **Dónde ubicarte:** Android Studio, pestaña `VerificarCedula.kt`.
* **Qué decir (señalando con el cursor las líneas clave):**
> *"En el archivo `VerificarCedula.kt`:  
> 1. Primero validamos localmente que el texto tenga **exactamente 10 dígitos** con `cedula.length != 10`. Si no cumple, se muestra la advertencia y no se envía la petición.  
> 2. Una vez validada, preparamos el objeto JSON con la acción `vcedula` y la cédula ingresada.  
> 3. Ejecutamos una petición **POST con Volley** mediante `JsonObjectRequest`.  
> 4. Interpretamos el campo booleano `estado`: si es `true`, significa que la cédula ya existe en el sistema; si es `false`, nos indica que está disponible para registro.  
> 5. Finalmente, controlamos los fallos de red en el segundo listener para garantizar la estabilidad de la app."*

---

### [01:00 - 01:25] Paso 3: Web Service PHP
* **Dónde ubicarte:** Cambia a VS Code, pestaña `persona.php` y `cls_persona.php`.
* **Qué decir:**
> *"En el backend, en `persona.php` recibimos la acción `vcedula`, invocamos al método de la clase `cls_persona` que ejecuta la consulta `SELECT * FROM persona WHERE ci_persona = '%s'` y retornamos un JSON estructurado con el booleano `estado` y el mensaje correspondiente."*

---

### [01:25 - 02:15] Paso 4: Demostración en el Emulador / Teléfono (Evidencia Clave)
* **Dónde ubicarte:** Maximiza el Emulador de Android con la app abierta.
* **Prueba 1 (Validación de 10 dígitos):**
  - Escribe `12345` (5 dígitos) y presiona **Verificar Cédula**.
  - **Qué decir:** *"Como se observa, si ingreso menos de 10 dígitos, la app bloquea el envío y avisa que debe tener exactamente 10 dígitos."*
* **Prueba 2 (Cédula ya registrada en BD):**
  - Escribe `1803610920` y presiona **Verificar Cédula**.
  - **Qué decir:** *"Ahora ingreso una cédula ya registrada en la base de datos. El servicio responde con `estado: true` y la app muestra en rojo: 'Cédula ya registrada en el sistema'."*
* **Prueba 3 (Cédula disponible):**
  - Escribe `1850123456` y presiona **Verificar Cédula**.
  - **Qué decir:** *"Finalmente, ingreso una cédula que no existe. El servicio responde `estado: false` y la app muestra en verde: 'Cédula disponible para registro'."*

---

### [02:15 - 02:25] Cierre
* **Qué decir:**
> *"Con esto queda evidenciado el correcto funcionamiento de la validación, el consumo del Web Service con Volley y la interpretación del estado. Muchas gracias."*
