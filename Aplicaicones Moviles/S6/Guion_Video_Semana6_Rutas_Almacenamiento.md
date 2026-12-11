# Guion de Video — Aplicaciones Móviles (Semana 6: Rutas y Almacenamiento en Ionic)

* **Estudiante:** Felipe Renato Ricaurte Solis
* **Materia:** Aplicaciones Móviles (7mo Semestre – UNIANDES)
* **Proyecto:** `c:\Users\renat\OneDrive\UNI\7mo semestre\Aplicaicones Moviles\S6\Rutas_Almacenamiento_Ionic`
* **Duración estimada:** 2 min 30 s – 3 min
* **Comando para correr antes de grabar:**
  ```bash
  cd "c:\Users\renat\OneDrive\UNI\7mo semestre\Aplicaicones Moviles\S6\Rutas_Almacenamiento_Ionic"
  npm start
  ```
  *(Se abre en `http://localhost:4200` — pon la ventana en modo móvil con F12 → Toggle Device Toolbar).*

---

## Escena 1 — Presentación y Estructura del Código (0:00 – 0:45)
**En pantalla:** VS Code abierto mostrando 3 archivos: `app-routing.module.ts`, `auth.guard.ts` y `session.service.ts`.

**Qué decir:**
> "Buenas noches ingeniero, soy Felipe Ricaurte de séptimo semestre de Software. En este video presento la tarea de la Semana 6 sobre **Rutas, Navegación y Variables de Sesión en Ionic con Angular y `@capacitor/preferences`**."
>
> *(Muestra `app-routing.module.ts`)*: "Aquí tenemos definidas las rutas principales: `/login`, `/home` y `/detalle/:id`, donde `:id` recibe el parámetro por la URL. Tanto `home` como `detalle/:id` están protegidas por nuestro guard `authGuard`."
>
> *(Muestra `auth.guard.ts` y `session.service.ts`)*: "El `authGuard` consulta a `SessionService`, que usa el plugin **`@capacitor/preferences`** (`Preferences.set`, `Preferences.get` y `Preferences.remove`) para guardar, recuperar y eliminar la sesión de forma persistente aunque se cierre o recargue la app."

---

## Escena 2 — Prueba de Protección de Ruta y Login Persistente (0:45 – 1:30)
**En pantalla:** Navegador en `http://localhost:4200`.

**Qué hacer y decir:**
1. *(Intenta escribir manualmente `/home` en la barra de direcciones antes de iniciar sesión)*:
   > "Primero comprobamos la protección de rutas: si intento entrar directo a `/home` sin sesión activa, el `authGuard` me redirige automáticamente a `/login`."
2. *(Llena o deja los datos en `/login` y presiona **Guardar Sesión e Ingresar**)*:
   > "Ahora ingreso mis datos, elijo el rol y presiono **Guardar Sesión e Ingresar**. Se muestra el toast de confirmación, se guarda el objeto en `@capacitor/preferences` y el `Router` nos lleva a `/home`, donde vemos los datos recuperados de la sesión."
3. *(Presiona **F5 / Recargar página** en `/home`)*:
   > "Si recargo la aplicación con F5, la sesión se mantiene intacta porque se recupera desde `@capacitor/preferences`."

---

## Escena 3 — Navegación con Parámetros y Almacenamiento en Detalle (1:30 – 2:15)
**En pantalla:** Toca **Bloque B - Invernadero Central (ID 102)** en `/home`.

**Qué hacer y decir:**
1. *(Señala la URL `/detalle/102?nombre=...&estado=...` y la tarjeta)*:
   > "Al seleccionar un bloque, navegamos enviando el parámetro `:id` en la ruta y los `queryParams` (`nombre`, `estado`, `descripcion`). En `DetallePage` los recibimos con `ActivatedRoute`."
2. *(Escribe una nota rápida como "Revisar foco de trips en cama 5", presiona **Guardar Nota en Preferences** y recarga F5)*:
   > "También podemos guardar una observación persistente asociada a este ID en `@capacitor/preferences`. Al recargar la página, la nota sigue guardada y podemos eliminarla con el botón **Eliminar Nota**."

---

## Escena 4 — Cierre de Sesión y Despedida (2:15 – 2:40)
**En pantalla:** Regresa a `/home`, presiona **Cerrar Sesión y Borrar Preferences** y vuelve a probar `/home`.

**Qué hacer y decir:**
> "Finalmente, al presionar **Cerrar Sesión**, se ejecuta `Preferences.remove`, se borran las variables de sesión y el sistema nos devuelve a `/login`, quedando bloqueado nuevamente el acceso directo a `/home`. Con esto quedan demostradas las rutas, envío de parámetros, protección con guard y persistencia con `@capacitor/preferences`. Muchas gracias."
