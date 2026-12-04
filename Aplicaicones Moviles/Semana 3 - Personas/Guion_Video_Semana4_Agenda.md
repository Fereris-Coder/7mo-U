# Guion Directo para Video — Semana 4: Agenda Completa (Android + Volley + PHP/MySQL)

**Duración estimada:** 2:30 – 3:00 minutos  
**Estudiante:** Felipe Renato Ricaurte Solis  

---

## 📍 Preparación (Antes de grabar con `Win + Alt + R` o OBS)
1. **MAMP** encendido (Apache y MySQL en verde).
2. **Emulador** abierto con la app **Agenda** en la pantalla de **Login**.
3. **Android Studio** abierto con: `MainActivity.kt`, `cuenta.kt`, `RecuperarClaveActivity.kt`, `ContactosActivity.kt`.
4. **VS Code** abierto con: `C:\MAMP\htdocs\ws26\persona.php` y `C:\MAMP\htdocs\ws26\contacto.php`.

---

## 🎬 Paso a Paso del Video

### [00:00 - 00:40] 1. Código de la App Android
* **Dónde ubicarte:** Android Studio (cambia rápido entre las 4 pestañas).
* **Qué decir:**
  > *"Saludos cordiales, estimado ingeniero. Soy Felipe Renato Ricaurte Solis. Presento la tarea de la Semana 4 basada en el proyecto **Agenda**:*
  > - *En `MainActivity.kt` tenemos el Login que consume `persona.php` con Volley (`accion: loggin`) y al ingresar envía `cod_persona` a `ContactosActivity` mediante `Intent.putExtra`, además de los botones a Registrarse y Recuperar clave.*
  > - *En `cuenta.kt` validamos cédula de 10 dígitos, correo y clave de mínimo 8 caracteres antes de enviar `accion: crear`.*
  > - *En `RecuperarClaveActivity.kt` cambiamos la clave directo en la app validando cédula y correo con `accion: cclave`.*
  > - *En `ContactosActivity.kt` listamos los contactos del usuario en un `RecyclerView` con opciones para **crear**, **editar** y **eliminar con confirmación previa**."*

---

### [00:40 - 01:05] 2. Código del Web Service PHP
* **Dónde ubicarte:** VS Code ➔ `persona.php` y `contacto.php`.
* **Qué decir:**
  > *"En el Web Service PHP conectado a MySQL (`db_agenda24`):*
  > - *`persona.php` recibe JSON por `php://input` y gestiona `loggin`, `crear` (verificando antes que la cédula no exista) y `cclave` (`UPDATE persona SET clave_persona`).*
  > - *`contacto.php` gestiona `listar` filtrado por `persona_cod_persona`, `insertar`, `actualizar` (`UPDATE contacto`) y `eliminar` (`DELETE FROM contacto`)."*

---

### [01:05 - 02:45] 3. Demostración en Vivo en el Emulador ⭐
* **Dónde ubicarte:** Maximiza el **Emulador** con la app abierta en el Login.

1. **Crear Cuenta:**
   * Toca **Registrarse**.
   * Ingresa: Cédula `1850998877`, Nombre `Renato`, Apellido `Ricaurte`, Correo `renato@gmail.com`, Clave `12345678`.
   * Toca **Registrar Cuenta** ➔ muestra Toast *"✅ Cuenta creada satisfactoriamente"* y vuelve al Login.
   * **Dices:** *"Primero creamos una cuenta nueva y se guarda en la base de datos."*

2. **Recuperar Contraseña (directo en la app, sin correo):**
   * Toca **Recuperar clave**.
   * Ingresa: Cédula `1850998877`, Correo `renato@gmail.com`, Nueva clave `87654321`.
   * Toca **Actualizar Contraseña** ➔ muestra *"Clave actualizada correctamente"* y vuelve al Login.
   * **Dices:** *"Ahora probamos recuperar contraseña directo en la aplicación sin envío de correos, asignando la nueva clave."*

3. **Iniciar Sesión y Listar Contactos:**
   * En el Login ingresa: Usuario `1850998877`, Clave `87654321` ➔ Toca **Ingresar**.
   * *(Opcional: también puedes mostrar que con la clave anterior fallaría, o entrar directo).*
   * Entra a `ContactosActivity`.
   * **Dices:** *"Iniciamos sesión con la nueva contraseña y accedemos a la ventana de contactos del usuario."*

4. **Agregar, Editar y Eliminar Contacto:**
   * Toca **+ Nuevo** ➔ agrega un contacto (ej. `Carlos`, `Mendez`, `0991122334`, `carlos@gmail.com`) ➔ aparece en el `RecyclerView`.
   * Toca **Editar** en ese contacto ➔ cambia el nombre a `Carlos Editado` o el teléfono a `0987654321` ➔ **Guardar Cambios** ➔ se actualiza al instante.
   * Toca **Eliminar** ➔ aparece el diálogo de confirmación ➔ **Sí, eliminar** ➔ desaparece de la lista y de MySQL.
   * **Dices:** *"Agregamos un contacto, lo editamos actualizándolo en la base de datos y finalmente lo eliminamos con confirmación previa."*

---

### [02:45 - 02:55] 4. Cierre
* **Qué decir:**
  > *"Con esto queda demostrado el flujo completo de creación de cuenta, recuperación de clave, inicio de sesión y gestión de contactos. Muchas gracias."*
