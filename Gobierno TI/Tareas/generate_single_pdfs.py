# -*- coding: utf-8 -*-
import os
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle

BASE_DIR = r"C:\Users\renat\OneDrive\UNI\7mo semestre\Gobierno TI\Tareas"
P1 = os.path.join(BASE_DIR, "Propuesta_Plan_de_Accion_Gestion_TI.pdf")
P2 = os.path.join(BASE_DIR, "Evaluacion_Automatizacion_Procesos_Mision_TI.pdf")

styles = getSampleStyleSheet()
title_s = ParagraphStyle('T', parent=styles['Normal'], fontName='Times-Bold', fontSize=12, leading=15,
                         textColor=colors.HexColor('#1E3A8A'), alignment=1, spaceAfter=3)
sub_s = ParagraphStyle('S', parent=styles['Normal'], fontName='Times-Roman', fontSize=9, leading=11,
                       textColor=colors.HexColor('#475569'), alignment=1, spaceAfter=8)
h1_s = ParagraphStyle('H1', parent=styles['Normal'], fontName='Times-Bold', fontSize=10.5, leading=13,
                      textColor=colors.HexColor('#1E3A8A'), spaceBefore=6, spaceAfter=3)
body_s = ParagraphStyle('B', parent=styles['Normal'], fontName='Times-Roman', fontSize=9, leading=12.2,
                        alignment=4, textColor=colors.HexColor('#1E293B'), spaceAfter=4)
th_s = ParagraphStyle('TH', parent=styles['Normal'], fontName='Times-Bold', fontSize=8, leading=10, textColor=colors.white)
td_s = ParagraphStyle('TD', parent=styles['Normal'], fontName='Times-Roman', fontSize=7.8, leading=9.8, alignment=4, textColor=colors.HexColor('#1E293B'))
tdb_s = ParagraphStyle('TDB', parent=styles['Normal'], fontName='Times-Bold', fontSize=8, leading=10, textColor=colors.HexColor('#1E3A8A'))

# ==================== P1: Plan de Acción ====================
s1 = [
    Paragraph("PROPUESTA DE PLAN DE ACCIÓN PARA MEJORAR LA GESTIÓN TECNOLÓGICA", title_s),
    Paragraph("Universidad Regional Autónoma de Los Andes (UNIANDES) · Gobierno de TI · Felipe Renato Ricaurte Solis", sub_s),
    Paragraph("1. Objetivo General", h1_s),
    Paragraph(
        "Fortalecer la gestión y gobernanza de TI mediante la estandarización de procesos, modernización de la infraestructura y adopción de buenas prácticas (COBIT 2019, ITIL 4 e ISO/IEC 38500), garantizando alineamiento con los objetivos institucionales y operatividad 24/7/365.", body_s
    ),
    Paragraph("2. Plan de Acción Alineado a Objetivos Estratégicos", h1_s),
]
rows1 = [
    [Paragraph("Objetivo Estratégico", th_s), Paragraph("Acción Estratégica de TI", th_s),
     Paragraph("Responsable", th_s), Paragraph("Plazo", th_s), Paragraph("KPI / SLA de Éxito", th_s)],
    [Paragraph("1. Calidad y continuidad del servicio", tdb_s),
     Paragraph("Formalizar el Service Desk con sistema de tickets y establecer Acuerdos de Nivel de Servicio (SLA) para aulas virtuales y soporte.", td_s),
     Paragraph("Gerencia TI y Service Desk", td_s), Paragraph("Corto (1–3 m)", td_s),
     Paragraph("Disponibilidad >= 99.8%; incidentes críticos <= 2h.", td_s)],
    [Paragraph("2. Eficiencia y cero duplicidad", tdb_s),
     Paragraph("Implementar Arquitectura Empresarial integrada vía APIs (LMS/ERP/Académico) y modelo organizacional híbrido con Matriz RACI.", td_s),
     Paragraph("Planificación TI y Aplicaciones", td_s), Paragraph("Mediano (3–6 m)", td_s),
     Paragraph("Reducción de procesos manuales en 40%; cero silos.", td_s)],
    [Paragraph("3. Seguridad y cumplimiento", tdb_s),
     Paragraph("Políticas ISO/IEC 27001, autenticación MFA, segmentación por VLANs, respaldos inmutables 3-2-1 y cumplimiento LOPDP.", td_s),
     Paragraph("Control de Riesgos / CISO", td_s), Paragraph("Corto (1–4 m)", td_s),
     Paragraph("0 pérdidas de datos; 100% backups verificados.", td_s)],
    [Paragraph("4. Optimización y ROI", tdb_s),
     Paragraph("Implementar Modelo de Asignación de Costos (ABC o por servicio) y migrar cargas críticas a infraestructura híbrida escalable.", td_s),
     Paragraph("Gerencia TI y Gestión Técnica", td_s), Paragraph("Mediano (4–8 m)", td_s),
     Paragraph("100% transparencia de costos; -25% gasto correctivo.", td_s)],
    [Paragraph("5. Innovación con datos", tdb_s),
     Paragraph("Consolidar la Arquitectura de Información con tableros de Business Intelligence (BI) para indicadores académicos y financieros.", td_s),
     Paragraph("Aplicaciones y Datos", td_s), Paragraph("Largo (6–12 m)", td_s),
     Paragraph("Reportes en tiempo real (< 1 min); 90% adopción BI.", td_s)]
]
t1 = Table(rows1, colWidths=[105, 160, 80, 52, 102])
t1.setStyle(TableStyle([
    ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1E3A8A')),
    ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
    ('TOPPADDING', (0, 0), (-1, -1), 4),
    ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
    ('LEFTPADDING', (0, 0), (-1, -1), 5),
    ('RIGHTPADDING', (0, 0), (-1, -1), 5),
    ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#CBD5E1')),
    ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.HexColor('#F8FAFC'), colors.white]),
]))
s1.append(t1)
s1.append(Spacer(1, 5))
s1.append(Paragraph("3. Seguimiento y Gobernanza (ISO/IEC 38500 y COBIT 2019)", h1_s))
s1.append(Paragraph(
    "Para asegurar la ejecución efectiva del plan, se conformará un <b>Comité de Gobierno de TI</b> que aplicará el ciclo de <b>Evaluar, Dirigir y Monitorear (ISO/IEC 38500)</b> mediante revisiones trimestrales de los KPIs, SLAs y niveles de madurez de procesos bajo el marco <b>COBIT 2019</b>.", body_s
))
doc1 = SimpleDocTemplate(P1, pagesize=A4, leftMargin=45, rightMargin=45, topMargin=35, bottomMargin=35)
doc1.build(s1)
print("P1 OK:", P1)

# ==================== P2: Automatización de Procesos ====================
s2 = [
    Paragraph("EVALUACIÓN DE LA AUTOMATIZACIÓN DE PROCESOS ADMINISTRATIVOS EN EL FORTALECIMIENTO DE LA MISIÓN INSTITUCIONAL", title_s),
    Paragraph("Universidad Regional Autónoma de Los Andes (UNIANDES) · Gobierno de TI · Felipe Renato Ricaurte Solis", sub_s),
    Paragraph("1. Planteamiento y Enfoque Estratégico", h1_s),
    Paragraph(
        "Desde la perspectiva del Gobierno de TI (COBIT 2019 e ITIL 4), la automatización de procesos administrativos no representa un simple reemplazo de tareas manuales por software, sino una <b>capacidad estratégica habilitadora</b> que transforma la operación interna para respaldar directamente la misión institucional (formación académica de excelencia, investigación y vinculación social) (Rodríguez Bouza, 2024; Falagán, 2020).", body_s
    ),
    Paragraph("2. Ejes de Impacto Tecnológico y Estratégico", h1_s),
]
rows2 = [
    [Paragraph("Dimensión Tecnológica", th_s), Paragraph("Impacto de la Automatización en el Proceso", th_s),
     Paragraph("Contribución Directa a la Misión Institucional", th_s)],
    [Paragraph("1. Eficiencia y reducción de re-trabajo", tdb_s),
     Paragraph("Integración automatizada entre matrículas, cobros, validación de prerrequisitos y facturación electrónica autorizada por el SRI sin intervención humana.", td_s),
     Paragraph("Elimina tiempos muertos y burocracia, liberando al personal docente y administrativo para enfocarse en la atención pedagógica del estudiante.", td_s)],
    [Paragraph("2. Integridad y disponibilidad de datos", tdb_s),
     Paragraph("Centralización en base de datos única y orquestación por APIs (LMS/ERP/Académico), erradicando hojas de cálculo dispersas y duplicidad de registros.", td_s),
     Paragraph("Garantiza una versión única de la verdad académica y financiera, facilitando procesos de acreditación y transparencia institucional.", td_s)],
    [Paragraph("3. Continuidad operativa 24/7/365", tdb_s),
     Paragraph("Autoservicio web y móvil para emisión de certificados, matrículas y trámites en línea con alta disponibilidad en la nube y cumplimiento de SLAs.", td_s),
     Paragraph("Democratiza el acceso para estudiantes presenciales y a distancia sin importar su horario o ubicación, fortaleciendo la inclusión y equidad.", td_s)],
    [Paragraph("4. Toma de decisiones y gobernanza", tdb_s),
     Paragraph("Consolidación automática de datos en tableros de Business Intelligence (BI) para monitoreo de deserción, rendimiento y ejecución presupuestaria.", td_s),
     Paragraph("Permite a las autoridades actuar de forma predictiva con datos confiables para optimizar recursos y elevar la calidad académica.", td_s)],
    [Paragraph("5. Ciberseguridad y cumplimiento", tdb_s),
     Paragraph("Trazabilidad digital completa (auditoría de cada transacción), autenticación segura y políticas de protección de datos personales (LOPDP).", td_s),
     Paragraph("Protege el patrimonio y reputación institucional frente a riesgos legales, fugas de información sensible y fraudes académicos.", td_s)]
]
t2 = Table(rows2, colWidths=[120, 185, 194])
t2.setStyle(TableStyle([
    ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1E3A8A')),
    ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
    ('TOPPADDING', (0, 0), (-1, -1), 4),
    ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
    ('LEFTPADDING', (0, 0), (-1, -1), 5),
    ('RIGHTPADDING', (0, 0), (-1, -1), 5),
    ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#CBD5E1')),
    ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.HexColor('#F8FAFC'), colors.white]),
]))
s2.append(t2)
s2.append(Spacer(1, 5))
s2.append(Paragraph("3. Conclusión Evaluativa", h1_s))
s2.append(Paragraph(
    "<b>En conclusión:</b> La automatización transforma la tecnología de un centro de costos reactivo a un <b>socio estratégico de la misión institucional</b>. Al acatar el principio de negocio de <i>englobar aplicaciones para eliminar el re-trabajo y maximizar el valor</i> (Rodríguez Bouza, 2024), la institución consolida procesos ágiles, auditables y centrados en el estudiante.", body_s
))
doc2 = SimpleDocTemplate(P2, pagesize=A4, leftMargin=45, rightMargin=45, topMargin=35, bottomMargin=35)
doc2.build(s2)
print("P2 OK:", P2)
