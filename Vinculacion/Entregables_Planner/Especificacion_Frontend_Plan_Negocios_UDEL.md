# Especificación Funcional Frontend — Módulo Plan de Negocios y Evaluación Financiera (UDEL / GAD Ibarra)

> **Base Documental Oficial (Reunión 08/12/2026):** `Plan de Negocios Choco Boom 2026.xlsx` (14 hojas) + `Sistema_Integral_Desarrollo_Empresarial (1).pptx` (15 diapositivas — UDEL GAD Ibarra)  
> **Ruta Frontend Asignada:** `/asesorias/plan-negocios` *(coexiste con `/asesorias/modelo-negocio`, reutilizando sus datos sin volver a digitar)*  
> **Responsable de Área:** Felipe Renato Ricaurte Solis *(Líder Frontend)*  
> **Fecha:** 10 de diciembre de 2026  

---

## 1. Regla Rectora del GAD Ibarra (Slide 3 y 12)
* **Modelo de Negocio ≠ Plan de Negocios:** Ambos módulos conviven bajo el mismo expediente del emprendimiento.
* **Un solo dato, múltiples usos:** El Plan de Negocios precarga automáticamente la Ficha, Productos, Costos y Canvas del Modelo de Negocio SIME para que el analista/emprendedor **no vuelva a digitar información**.
* **Navegación no bloqueante (Slide 4):** La etapa de madurez orienta la ruta, pero el usuario puede retroceder, actualizar datos y trabajar módulos en paralelo.

---

## 2. Arquitectura de Pantallas / Pestañas del Módulo `/asesorias/plan-negocios`
Basado en las 14 hojas de `Plan de Negocios Choco Boom 2026.xlsx`:

| # | Pestaña / Vista Frontend | Datos Clave & Fórmulas en Cliente (React 19 + TypeScript) | Responsable Frontend |
|---|---|---|---|
| 1 | **Dashboard Ejecutivo + Semáforo** | KPIs (Ventas, Margen %, Punto de Equilibrio, Utilidad Operativa, Inversión, Cobertura %, Flujo anual post-deuda), **Semáforo automático** (5 reglas), gráfico de barras de sensibilidad y tarjeta **VAN / TIR / Payback (36m)**. | **Hair Vargas** (`feature/dashboard-reportes`) |
| 2 | **01 Ficha + 02 Mercado** | 16 campos de Ficha (precargados de Fase 1/SIME) + 15 campos de Investigación de Mercado (tamaño, clientes atendibles, competencia, canales, riesgos y fuente de respaldo). | **Guido Rea** (`feature/fase2-sime-g1-g3`) |
| 3 | **03 Productos + 04 Costos Fijos** | Tablas dinámicas (hasta 20 ítems c/u): cálculo en vivo de ingresos, costos variables, margen de contribución, **Punto de Equilibrio** (`CF / Margen %` y `CF / Contribución unitaria`) y alerta anti-duplicidad de costos. | **Guido Rea** + **David Cañas** |
| 4 | **05 Inversión + 06 Financiamiento** | Inversión clasificada (*Activo fijo*, *Gasto preoperativo*, *Capital de trabajo*) + Financiamiento (Aporte propio, Capital semilla, Crédito, Tasa, Plazo) con cálculo en vivo de **cuota mensual (`PMT`)**, brecha y cobertura %. | **David Cañas** (`feature/fase2-sime-finanzas`) |
| 5 | **07 Proyección (12m) + 08 Escenarios** | Factores de estacionalidad mensuales (`0.70x–1.35x`) + Flujo de caja 12 meses (operativo y post-deuda) + Sensibilidad Conservador (`0.70x/0.95x`), Base (`1.00x/1.00x`) y Optimista (`1.30x/1.05x`). | **David Cañas** (`feature/fase2-sime-finanzas`) |
| 6 | **09 Canvas + 10 Plan de Acción + 11 Diagnóstico** | Lienzo Canvas de 9 bloques con columna de **Validación/Evidencia**, matriz de Plan de Fortalecimiento (hasta 20 brechas con presupuesto) y **Evaluación Técnica de 10 criterios (`0–2`)** con dictamen automático (`>=80%` Buena preparación, `>=50%` Requiere fortalecimiento). | **Allison Rodriguez** + **Fernando Castro** |
| 7 | **12 Evaluación Financiera (36 meses)** | Flujo libre del **PROYECTO sin deuda** a 36 meses (tasa descuento anual editable `15%`, crecimiento `3%`, recuperación capital de trabajo `100%` en mes 36): cálculo en vivo de **VAN**, **TIR efectiva anual `(1+IRR)^12-1`** y **Payback interpolado en meses**. | **David Cañas** (`feature/fase2-sime-finanzas`) |
| 8 | **Integración API, Permisos y Exportables** | Contratos REST con Backend/BD, control por roles (`Emprendedor`, `Técnico UDEL`, `Administrador`, `Dirección/Consulta`) y exportación coherente en **PDF, Word (`.docx`) y Excel (`.xlsx`)**. | **Renato Ricaurte** + **Cristian Angulo** + **Hair Vargas** |

---

## 3. Criterios Oficiales de Aceptación del GAD (Slide 14)
1. **Fase 1 — Núcleo:** Crear y recuperar un expediente completo con su Lienzo Canvas.
2. **Fase 2 — Costos:** Reproducir exactamente el caso de prueba de **256 unidades de equilibrio** (`Costos Fijos $480 / ($3.95 - $2.07) = 255.32 → 256 u.`) sin duplicar costos.
3. **Fase 3 — Plan y Finanzas:** Al modificar ventas/supuestos, recalcular todos los indicadores en tiempo real distinguiendo **Flujo del Proyecto (sin deuda)** vs. **Flujo del Socio (con deuda)** (caso *Choco Boom*: `VAN $10,694.68`, `TIR 380.0%`, `Payback 7.4 meses`).
4. **Fase 4 — Consolidación:** Exportar informe completo en PDF/Word/Excel coherente con los datos y permisos por rol.
