import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np

# Generar versión ultra nítida, perfectamente espaciada y con fondo transparente
fig, ax = plt.subplots(figsize=(11, 15.5), dpi=300)
fig.patch.set_alpha(0.0)
ax.set_facecolor('none')

milestones = [
    {
        'year': '1973 - 1983',
        'title': 'Motorola DynaTAC 8000X',
        'badge': '1G ANALÓGICO',
        'desc': 'Primera llamada celular móvil por Martin Cooper.\nPeso: 790g, batería 30 min. Nacimiento de la red celular.',
        'color': '#1E3A8A'
    },
    {
        'year': '1992 - 1994',
        'title': 'IBM Simon Personal Communicator',
        'badge': 'PRIMER CONCEPTO SMARTPHONE',
        'desc': 'Pantalla táctil LCD con lápiz stylus.\nIntegró teléfono celular, PDA, fax, correo y calendario.',
        'color': '#0284C7'
    },
    {
        'year': '1996',
        'title': 'Nokia 9000 Communicator',
        'badge': 'CONVERGENCIA PDA + MÓVIL (2G)',
        'desc': 'Diseño bisagra con teclado QWERTY completo,\npantalla LCD gráfica, CPU Intel 386 y navegador web.',
        'color': '#0D9488'
    },
    {
        'year': '2000 - 2002',
        'title': 'Ericsson R380 & BlackBerry 5810',
        'badge': 'DEBUT SYMBIAN OS Y PUSH MAIL',
        'desc': 'Primer teléfono vendido bajo término "Smartphone".\nBlackBerry consolida el correo corporativo seguro.',
        'color': '#4F46E5'
    },
    {
        'year': '2007',
        'title': 'Apple iPhone (1ra Generación)',
        'badge': 'REVOLUCIÓN TÁCTIL MULTI-TOUCH',
        'desc': 'Eliminación del teclado físico y stylus.\nPantalla capacitiva, gestos, Safari web y núcleo Darwin.',
        'color': '#B91C1C'
    },
    {
        'year': '2008',
        'title': 'HTC Dream & Android 1.0',
        'badge': 'ECOSISTEMA ABIERTO (AOSP)',
        'desc': 'Google lanza Android sobre kernel Linux.\nInauguración del Android Market y arquitectura modular.',
        'color': '#15803D'
    },
    {
        'year': '2010 - 2012',
        'title': 'Samsung Galaxy S & iPhone 4',
        'badge': 'SUPER AMOLED, RETINA Y 4G',
        'desc': 'Pantallas de alta densidad, procesadores SoC a 1 GHz\ncon GPU dedicada, videollamadas y salto a 4G LTE.',
        'color': '#D97706'
    },
    {
        'year': '2013 - 2015',
        'title': 'Apple A7 (64-Bit) & Biometría',
        'badge': 'SOC 64-BIT Y TOUCH ID',
        'desc': 'Transición a ARM64, lectores de huellas digitales en\nenclave seguro (TEE) y auge de APIs REST/JSON.',
        'color': '#7C3AED'
    },
    {
        'year': '2017 - 2018',
        'title': 'iPhone X & Galaxy S8',
        'badge': 'PANTALLAS OLED BEZEL-LESS Y NPU',
        'desc': 'Diseño todo pantalla sin marcos, biometría 3D\n(Face ID) y primeros coprocesadores de red neuronal.',
        'color': '#C026D3'
    },
    {
        'year': '2019 - 2022',
        'title': 'Galaxy Fold, Redes 5G & 120Hz',
        'badge': 'PANTALLAS PLEGABLES Y 5G NR',
        'desc': 'Formatos plegables con vidrio ultradelgado (UTG),\nconectividad 5G ultrarrápida y refresco adaptativo 120Hz.',
        'color': '#2563EB'
    },
    {
        'year': '2024 - 2026',
        'title': 'Era de la Inteligencia Artificial On-Device',
        'badge': 'MODELOS LLM Y SLM LOCALES',
        'desc': 'NPUs con más de 45 TOPS de procesamiento local.\nIA generativa local, agentes contextuales y privacidad.',
        'color': '#0F172A'
    }
]

# Distribución vertical amplia y sin colisiones
y_positions = np.linspace(13.8, 0.7, len(milestones))

# Línea vertical central
ax.plot([5.5, 5.5], [0.3, 14.1], color='#94A3B8', linewidth=3.5, zorder=1)

# Título y subtítulo en la cabecera
ax.text(5.5, 15.0, 'LÍNEA DE TIEMPO: EVOLUCIÓN DEL SMARTPHONE', 
        fontsize=13.5, fontweight='bold', color='#1E3A8A', ha='center', va='center')
ax.text(5.5, 14.55, 'Hitos tecnológicos e innovaciones trascendentales en la historia del teléfono inteligente (1973 – 2026)', 
        fontsize=8.5, color='#475569', ha='center', va='center')

for i, (m, y) in enumerate(zip(milestones, y_positions)):
    is_left = (i % 2 == 0)
    ax.scatter([5.5], [y], s=140, color=m['color'], edgecolors='white', linewidth=2.5, zorder=4)
    
    card_w = 4.6
    card_h = 0.96
    
    if is_left:
        card_x = 0.3
        anchor_x = card_x + card_w
        ax.plot([anchor_x, 5.5], [y, y], color=m['color'], linestyle='--', linewidth=1.2, zorder=2)
        rect = patches.FancyBboxPatch(
            (card_x, y - card_h/2), card_w, card_h,
            boxstyle='round,pad=0.06,rounding_size=0.10',
            linewidth=1.3, edgecolor=m['color'], facecolor='#FFFFFF', zorder=3
        )
        ax.add_patch(rect)
        tx = card_x + card_w - 0.15
        ax.text(tx, y + 0.28, f"{m['year']} - {m['title']}", fontsize=8.4, fontweight='bold', color='#0F172A', ha='right', va='center', zorder=5)
        ax.text(tx, y + 0.10, m['badge'], fontsize=6.8, fontweight='bold', color=m['color'], ha='right', va='center', zorder=5)
        ax.text(tx, y - 0.18, m['desc'], fontsize=7.1, color='#334155', ha='right', va='center', zorder=5, linespacing=1.2)
    else:
        card_x = 6.1
        anchor_x = card_x
        ax.plot([5.5, anchor_x], [y, y], color=m['color'], linestyle='--', linewidth=1.2, zorder=2)
        rect = patches.FancyBboxPatch(
            (card_x, y - card_h/2), card_w, card_h,
            boxstyle='round,pad=0.06,rounding_size=0.10',
            linewidth=1.3, edgecolor=m['color'], facecolor='#FFFFFF', zorder=3
        )
        ax.add_patch(rect)
        tx = card_x + 0.15
        ax.text(tx, y + 0.28, f"{m['year']} - {m['title']}", fontsize=8.4, fontweight='bold', color='#0F172A', ha='left', va='center', zorder=5)
        ax.text(tx, y + 0.10, m['badge'], fontsize=6.8, fontweight='bold', color=m['color'], ha='left', va='center', zorder=5)
        ax.text(tx, y - 0.18, m['desc'], fontsize=7.1, color='#334155', ha='left', va='center', zorder=5, linespacing=1.2)

ax.set_xlim(0, 11.0)
ax.set_ylim(0.0, 15.5)
ax.axis('off')

out_path = r'C:\Users\renat\OneDrive\UNI\7mo semestre\Aplicaicones Moviles\S1\infografia_linea_tiempo.png'
plt.tight_layout()
plt.savefig(out_path, dpi=300, bbox_inches='tight', transparent=True, edgecolor='none')
print('Grafico transparente generado exitosamente en:', out_path)
