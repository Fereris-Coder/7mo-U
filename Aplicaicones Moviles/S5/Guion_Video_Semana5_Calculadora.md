# Guion Corto para Video — Semana 5: Calculadora Básica en Ionic

**Duración estimada:** 2:00 – 2:30 minutos  
**Estudiante:** Felipe Renato Ricaurte Solis  
**Docente:** Ing. Fausto Alberto Viscaino Naranjo  
**Entrega en Blackboard:** Grabar video demostrativo y explicativo → subir a YouTube (No listado) o Drive → pegar el link.

---

## Paso a Paso del Video

### [00:00 - 00:25] 1. Introducción y Estructura
> *"Saludos cordiales, estimado ingeniero. Soy Felipe Renato Ricaurte Solis y presento la tarea de la Semana 5: **Calculadora Básica en Ionic Framework** con Angular y Capacitor. En `src/app/home/` tenemos la vista (`home.page.html`), la lógica (`home.page.ts`) y los estilos (`home.page.scss`)."*

### [00:25 - 00:55] 2. Explicación del Código
- **En `home.page.html`:** Muestra `<ion-header>`, `<ion-card>` con `<ion-input [readonly]="true">`, el teclado en `<ion-grid>` con `<ion-button>` (Suma, Resta, Multiplicación, División, Potenciación `xʸ`, Raíz Cuadrada `√x`, Borrar memoria `CE`, Borrar dígito `<-`) y el `<ion-modal>` con `<ion-list>` para el historial.
- **En `home.page.ts`:** Señala `ejecutarCalculo()` (incluyendo `Math.pow(a, b)` y validación de división para cero con `ToastController`), `raizCuadrada()` (`Math.sqrt()` + `ToastController` si es negativo), `limpiar()` (`CE`) y `borrarUltimo()` (`<-`).

### [00:55 - 02:10] 3. Demostración en Vivo (Emulador / Navegador)
1. **Suma:** `25 + 15 =` → `40`
2. **Resta:** `40 − 12 =` → `28`
3. **Multiplicación:** `7 × 6 =` → `42`
4. **División:** `15 ÷ 4 =` → `3.75`
5. **Potenciación:** `2 xʸ 5 =` → `32`
6. **Raíz Cuadrada:** `81 √x` → `9`
7. **Borrar un dígito (`<-`):** escribe `1234` → pulsa `<-` → queda `123`
8. **Borrar memoria (`CE`) + Toast:** pulsa `CE` → reinicia a `0` y muestra el Toast *"Memoria borrada (CE)"*.
9. **Toast de error:** `9 ÷ 0 =` → muestra Toast rojo *"Error: No es posible dividir para cero"* (y opcional: `-9 √x` → Toast de raíz negativa).
10. **Modal:** pulsa **Historial** arriba a la derecha → muestra todas las operaciones en el `<ion-modal>` → toca una para reutilizar el resultado o pulsa **Limpiar historial**.

### [02:10 - 02:20] 4. Cierre
> *"Con esto quedan demostradas todas las operaciones solicitadas, además del uso de Toast y Modal en Ionic. Muchas gracias."*
