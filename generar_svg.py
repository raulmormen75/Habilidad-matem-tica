"""
Generador de figuras SVG para Sección 3: Figuras en Secuencia
Instituto Fernando Ramírez - Habilidad Matemática
"""
import os

# Colores IFR
AZUL = "#1C1E5A"
VERDE = "#2CE51E"
FONDO = "#14143A"

OUTPUT_DIR = r"C:\Users\spart\IFR\Habilidad matemática\svg"
os.makedirs(OUTPUT_DIR, exist_ok=True)

def save_svg(filename, content):
    path = os.path.join(OUTPUT_DIR, filename)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"[OK] {filename}")

# ============================================================
# EJERCICIO 01: Secuencia Lineal Aditiva (1, 2, 3, 4 líneas)
# ============================================================
def ejercicio_01():
    width, height = 500, 120
    box_w = 100
    margin = 20
    
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}">
  <rect width="{width}" height="{height}" fill="{FONDO}"/>'''
    
    for i in range(4):
        x_offset = margin + i * (box_w + 15)
        num_lines = i + 1 if i < 3 else 0  # 4th is question mark
        
        # Draw container square
        svg += f'\n  <rect x="{x_offset}" y="10" width="{box_w}" height="{box_w}" fill="none" stroke="{AZUL}" stroke-width="3"/>'
        
        if i < 3:
            # Draw vertical lines
            spacing = box_w / (num_lines + 1)
            for j in range(num_lines):
                lx = x_offset + spacing * (j + 1)
                svg += f'\n  <line x1="{lx}" y1="20" x2="{lx}" y2="100" stroke="{VERDE}" stroke-width="3"/>'
        else:
            # Question mark
            svg += f'\n  <text x="{x_offset + 50}" y="70" font-size="40" fill="{VERDE}" text-anchor="middle" font-family="Arial">?</text>'
    
    svg += '\n</svg>'
    save_svg("ej01_lineas_verticales.svg", svg)

# ============================================================
# EJERCICIO 02: Rotación de Relleno (Cuadrantes)
# ============================================================
def ejercicio_02():
    width, height = 500, 120
    r = 45
    
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}">
  <rect width="{width}" height="{height}" fill="{FONDO}"/>'''
    
    # Cuadrantes: 0=NE, 1=SE, 2=SW, 3=NW (orden horario)
    filled_quadrants = [0, 1, 2, -1]  # -1 = question
    
    for i, filled in enumerate(filled_quadrants):
        cx = 70 + i * 115
        cy = 60
        
        # Draw circle outline
        svg += f'\n  <circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{AZUL}" stroke-width="3"/>'
        
        # Draw dividing lines
        svg += f'\n  <line x1="{cx-r}" y1="{cy}" x2="{cx+r}" y2="{cy}" stroke="{AZUL}" stroke-width="2"/>'
        svg += f'\n  <line x1="{cx}" y1="{cy-r}" x2="{cx}" y2="{cy+r}" stroke="{AZUL}" stroke-width="2"/>'
        
        if filled >= 0:
            # Draw filled quadrant as path
            angles = [(0, -90), (0, 90), (180, 90), (180, -90)]  # start, sweep for each quadrant
            # Using simpler rectangles clipped
            if filled == 0:  # NE (top-right)
                svg += f'\n  <path d="M{cx},{cy} L{cx+r},{cy} A{r},{r} 0 0 0 {cx},{cy-r} Z" fill="{AZUL}"/>'
            elif filled == 1:  # SE (bottom-right)
                svg += f'\n  <path d="M{cx},{cy} L{cx},{cy+r} A{r},{r} 0 0 0 {cx+r},{cy} Z" fill="{AZUL}"/>'
            elif filled == 2:  # SW (bottom-left)
                svg += f'\n  <path d="M{cx},{cy} L{cx-r},{cy} A{r},{r} 0 0 0 {cx},{cy+r} Z" fill="{AZUL}"/>'
            elif filled == 3:  # NW (top-left)
                svg += f'\n  <path d="M{cx},{cy} L{cx},{cy-r} A{r},{r} 0 0 0 {cx-r},{cy} Z" fill="{AZUL}"/>'
        else:
            svg += f'\n  <text x="{cx}" y="{cy+10}" font-size="30" fill="{VERDE}" text-anchor="middle" font-family="Arial">?</text>'
    
    svg += '\n</svg>'
    save_svg("ej02_rotacion_cuadrante.svg", svg)

# ============================================================
# EJERCICIO 03: Alternancia de Tamaño
# ============================================================
def ejercicio_03():
    width, height = 500, 120
    
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}">
  <rect width="{width}" height="{height}" fill="{FONDO}"/>'''
    
    # Patrones: (radio_circulo, radio_punto)
    patterns = [(40, 8), (25, 15), (40, 8), (-1, -1)]  # -1 = question
    
    for i, (rc, rp) in enumerate(patterns):
        cx = 70 + i * 115
        cy = 60
        
        if rc > 0:
            svg += f'\n  <circle cx="{cx}" cy="{cy}" r="{rc}" fill="none" stroke="{AZUL}" stroke-width="3"/>'
            svg += f'\n  <circle cx="{cx}" cy="{cy}" r="{rp}" fill="{VERDE}"/>'
        else:
            svg += f'\n  <circle cx="{cx}" cy="{cy}" r="40" fill="none" stroke="{AZUL}" stroke-width="3" stroke-dasharray="5,5"/>'
            svg += f'\n  <text x="{cx}" y="{cy+10}" font-size="30" fill="{VERDE}" text-anchor="middle" font-family="Arial">?</text>'
    
    svg += '\n</svg>'
    save_svg("ej03_alternancia_tamano.svg", svg)

# ============================================================
# EJERCICIO 04: Movimiento Matricial
# ============================================================
def ejercicio_04():
    width, height = 500, 130
    grid_size = 3
    cell = 30
    
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}">
  <rect width="{width}" height="{height}" fill="{FONDO}"/>'''
    
    positions = [(0, 0), (1, 1), (2, 2), (-1, -1)]  # -1 = question
    
    for fig, (px, py) in enumerate(positions):
        x_off = 30 + fig * 120
        y_off = 15
        
        # Draw grid
        for row in range(grid_size):
            for col in range(grid_size):
                gx = x_off + col * cell
                gy = y_off + row * cell
                svg += f'\n  <circle cx="{gx + cell/2}" cy="{gy + cell/2}" r="5" fill="{AZUL}"/>'
        
        # Draw position
        if px >= 0:
            mx = x_off + px * cell + cell/2
            my = y_off + py * cell + cell/2
            svg += f'\n  <circle cx="{mx}" cy="{my}" r="12" fill="{VERDE}"/>'
        else:
            svg += f'\n  <text x="{x_off + cell*1.5}" y="{y_off + cell*1.5 + 10}" font-size="30" fill="{VERDE}" text-anchor="middle" font-family="Arial">?</text>'
    
    svg += '\n</svg>'
    save_svg("ej04_movimiento_matricial.svg", svg)

# ============================================================
# EJERCICIO 05: Polígonos Progresivos + Color
# ============================================================
def ejercicio_05():
    import math
    width, height = 500, 130
    
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}">
  <rect width="{width}" height="{height}" fill="{FONDO}"/>'''
    
    # (lados, color)
    shapes = [(3, AZUL), (4, VERDE), (5, AZUL), (-1, None)]  # -1 = question
    
    for i, (sides, color) in enumerate(shapes):
        cx = 70 + i * 115
        cy = 65
        r = 40
        
        if sides > 0:
            points = []
            for j in range(sides):
                angle = (2 * math.pi * j / sides) - math.pi/2
                px = cx + r * math.cos(angle)
                py = cy + r * math.sin(angle)
                points.append(f"{px},{py}")
            svg += f'\n  <polygon points="{" ".join(points)}" fill="{color}" stroke="{AZUL}" stroke-width="2"/>'
        else:
            svg += f'\n  <circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{AZUL}" stroke-width="2" stroke-dasharray="5,5"/>'
            svg += f'\n  <text x="{cx}" y="{cy+10}" font-size="30" fill="{VERDE}" text-anchor="middle" font-family="Arial">?</text>'
    
    svg += '\n</svg>'
    save_svg("ej05_poligonos_color.svg", svg)

# ============================================================
# EJERCICIO 06: Sustracción de Partes (2x2 grid)
# ============================================================
def ejercicio_06():
    width, height = 500, 130
    cell = 40
    
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}">
  <rect width="{width}" height="{height}" fill="{FONDO}"/>'''
    
    # Cuadrados visibles: TL, TR, BL, BR (True = filled)
    # Desaparición horaria desde TR: TR → BR → BL → TL
    states = [
        [True, True, True, True],   # Fig 1: all
        [True, False, True, True],  # Fig 2: sin TR
        [True, False, True, False], # Fig 3: sin TR, BR
        None                        # Fig 4: question
    ]
    
    for fig, state in enumerate(states):
        x_off = 30 + fig * 115
        y_off = 25
        
        # Draw container
        svg += f'\n  <rect x="{x_off}" y="{y_off}" width="{cell*2}" height="{cell*2}" fill="none" stroke="{AZUL}" stroke-width="2"/>'
        
        if state:
            positions = [(0, 0), (1, 0), (0, 1), (1, 1)]  # TL, TR, BL, BR
            for idx, (dx, dy) in enumerate(positions):
                if state[idx]:
                    svg += f'\n  <rect x="{x_off + dx*cell + 2}" y="{y_off + dy*cell + 2}" width="{cell-4}" height="{cell-4}" fill="{AZUL}"/>'
        else:
            svg += f'\n  <text x="{x_off + cell}" y="{y_off + cell + 10}" font-size="30" fill="{VERDE}" text-anchor="middle" font-family="Arial">?</text>'
    
    svg += '\n</svg>'
    save_svg("ej06_sustraccion_partes.svg", svg)

# ============================================================
# EJERCICIO 07: Superposición (Cuadrado + X)
# ============================================================
def ejercicio_07():
    width, height = 600, 120
    
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}">
  <rect width="{width}" height="{height}" fill="{FONDO}"/>'''
    
    # Ejemplo: línea + línea = cruz
    # Problema: cuadrado + X = ?
    
    # Ejemplo
    svg += f'\n  <line x1="30" y1="60" x2="70" y2="60" stroke="{AZUL}" stroke-width="3"/>'
    svg += f'\n  <text x="85" y="70" font-size="25" fill="{VERDE}" font-family="Arial">+</text>'
    svg += f'\n  <line x1="110" y1="30" x2="110" y2="90" stroke="{AZUL}" stroke-width="3"/>'
    svg += f'\n  <text x="135" y="70" font-size="25" fill="{VERDE}" font-family="Arial">=</text>'
    # Cruz
    svg += f'\n  <line x1="160" y1="60" x2="200" y2="60" stroke="{AZUL}" stroke-width="3"/>'
    svg += f'\n  <line x1="180" y1="30" x2="180" y2="90" stroke="{AZUL}" stroke-width="3"/>'
    
    # Separator
    svg += f'\n  <line x1="230" y1="10" x2="230" y2="110" stroke="{VERDE}" stroke-width="1" stroke-dasharray="5,5"/>'
    
    # Problema
    # Cuadrado
    svg += f'\n  <rect x="260" y="30" width="60" height="60" fill="none" stroke="{AZUL}" stroke-width="3"/>'
    svg += f'\n  <text x="335" y="70" font-size="25" fill="{VERDE}" font-family="Arial">+</text>'
    # X
    svg += f'\n  <line x1="360" y1="30" x2="420" y2="90" stroke="{AZUL}" stroke-width="3"/>'
    svg += f'\n  <line x1="420" y1="30" x2="360" y2="90" stroke="{AZUL}" stroke-width="3"/>'
    svg += f'\n  <text x="445" y="70" font-size="25" fill="{VERDE}" font-family="Arial">=</text>'
    # Question
    svg += f'\n  <rect x="470" y="30" width="60" height="60" fill="none" stroke="{AZUL}" stroke-width="2" stroke-dasharray="5,5"/>'
    svg += f'\n  <text x="500" y="70" font-size="30" fill="{VERDE}" text-anchor="middle" font-family="Arial">?</text>'
    
    svg += '\n</svg>'
    save_svg("ej07_superposicion.svg", svg)

# ============================================================
# EJERCICIO 08: Rotación Compuesta (Flecha + Punto)
# ============================================================
def ejercicio_08():
    import math
    width, height = 500, 130
    r = 40
    
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}">
  <rect width="{width}" height="{height}" fill="{FONDO}"/>'''
    
    # Flecha: N(0), NE(45), E(90), SE(135) - horario 45° cada paso
    # Punto: N(0), W(270), S(180), E(90) - anti-horario 90° cada paso
    arrow_angles = [0, 45, 90, -1]  # degrees from N, -1 = question
    point_angles = [0, 270, 180, -1]  # degrees from N
    
    for i in range(4):
        cx = 70 + i * 115
        cy = 65
        
        # Draw circle
        svg += f'\n  <circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{AZUL}" stroke-width="2"/>'
        
        if arrow_angles[i] >= 0:
            # Draw arrow (from center outward)
            angle_rad = math.radians(arrow_angles[i] - 90)  # -90 to start from N
            ax = cx + (r-10) * math.cos(angle_rad)
            ay = cy + (r-10) * math.sin(angle_rad)
            svg += f'\n  <line x1="{cx}" y1="{cy}" x2="{ax}" y2="{ay}" stroke="{VERDE}" stroke-width="2"/>'
            # Arrow head
            head_size = 8
            h1_angle = angle_rad + math.radians(150)
            h2_angle = angle_rad - math.radians(150)
            hx1, hy1 = ax + head_size * math.cos(h1_angle), ay + head_size * math.sin(h1_angle)
            hx2, hy2 = ax + head_size * math.cos(h2_angle), ay + head_size * math.sin(h2_angle)
            svg += f'\n  <polygon points="{ax},{ay} {hx1},{hy1} {hx2},{hy2}" fill="{VERDE}"/>'
            
            # Draw point on edge
            pangle_rad = math.radians(point_angles[i] - 90)
            px = cx + r * math.cos(pangle_rad)
            py = cy + r * math.sin(pangle_rad)
            svg += f'\n  <circle cx="{px}" cy="{py}" r="6" fill="{AZUL}"/>'
        else:
            svg += f'\n  <text x="{cx}" y="{cy+10}" font-size="30" fill="{VERDE}" text-anchor="middle" font-family="Arial">?</text>'
    
    svg += '\n</svg>'
    save_svg("ej08_rotacion_compuesta.svg", svg)

# ============================================================
# EJERCICIO 09: Serie en Dominó
# ============================================================
def ejercicio_09():
    width, height = 550, 120
    dw, dh = 50, 80
    
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}">
  <rect width="{width}" height="{height}" fill="{FONDO}"/>'''
    
    # Arriba: 1, 2, 4, 7, ? (diferencias +1, +2, +3, +4)
    # Abajo: 6, 6, 5, 5, ? (pares)
    top_vals = [1, 2, 4, 7, -1]
    bot_vals = [6, 6, 5, 5, -1]
    
    for i in range(5):
        x = 20 + i * (dw + 20)
        y = 20
        
        # Draw domino
        svg += f'\n  <rect x="{x}" y="{y}" width="{dw}" height="{dh}" fill="none" stroke="{AZUL}" stroke-width="2" rx="5"/>'
        svg += f'\n  <line x1="{x}" y1="{y + dh/2}" x2="{x + dw}" y2="{y + dh/2}" stroke="{AZUL}" stroke-width="2"/>'
        
        # Top value
        if top_vals[i] >= 0:
            svg += f'\n  <text x="{x + dw/2}" y="{y + dh/4 + 8}" font-size="20" fill="{VERDE}" text-anchor="middle" font-family="Arial">{top_vals[i]}</text>'
        else:
            svg += f'\n  <text x="{x + dw/2}" y="{y + dh/4 + 8}" font-size="20" fill="{VERDE}" text-anchor="middle" font-family="Arial">?</text>'
        
        # Bottom value
        if bot_vals[i] >= 0:
            svg += f'\n  <text x="{x + dw/2}" y="{y + 3*dh/4 + 8}" font-size="20" fill="{VERDE}" text-anchor="middle" font-family="Arial">{bot_vals[i]}</text>'
        else:
            svg += f'\n  <text x="{x + dw/2}" y="{y + 3*dh/4 + 8}" font-size="20" fill="{VERDE}" text-anchor="middle" font-family="Arial">?</text>'
    
    svg += '\n</svg>'
    save_svg("ej09_domino.svg", svg)

# ============================================================
# EJERCICIO 10: Transformación Forma + Textura
# ============================================================
def ejercicio_10():
    width, height = 620, 120
    
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}">
  <rect width="{width}" height="{height}" fill="{FONDO}"/>'''
    
    # (forma, textura) - forma: 'circle' o 'square', textura: 'dotted' o 'solid'
    shapes = [
        ('circle', 'dotted'),
        ('square', 'solid'),
        ('circle', 'solid'),
        ('square', 'dotted'),
        (None, None)  # question
    ]
    
    for i, (shape, tex) in enumerate(shapes):
        cx = 60 + i * 115
        cy = 60
        r = 35
        
        if shape:
            dash = "5,5" if tex == 'dotted' else "none"
            fill = AZUL if tex == 'solid' else "none"
            stroke = AZUL
            
            if shape == 'circle':
                if tex == 'solid':
                    svg += f'\n  <circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="3"/>'
                else:
                    svg += f'\n  <circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{stroke}" stroke-width="3" stroke-dasharray="{dash}"/>'
            else:  # square
                if tex == 'solid':
                    svg += f'\n  <rect x="{cx-r}" y="{cy-r}" width="{r*2}" height="{r*2}" fill="{fill}" stroke="{stroke}" stroke-width="3"/>'
                else:
                    svg += f'\n  <rect x="{cx-r}" y="{cy-r}" width="{r*2}" height="{r*2}" fill="none" stroke="{stroke}" stroke-width="3" stroke-dasharray="{dash}"/>'
        else:
            svg += f'\n  <circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{AZUL}" stroke-width="2" stroke-dasharray="5,5"/>'
            svg += f'\n  <text x="{cx}" y="{cy+10}" font-size="30" fill="{VERDE}" text-anchor="middle" font-family="Arial">?</text>'
    
    svg += '\n</svg>'
    save_svg("ej10_forma_textura.svg", svg)


# ============================================================
# MAIN
# ============================================================
if __name__ == "__main__":
    print("Generando SVGs para Sección 3: Figuras en Secuencia\n")
    
    ejercicio_01()
    ejercicio_02()
    ejercicio_03()
    ejercicio_04()
    ejercicio_05()
    ejercicio_06()
    ejercicio_07()
    ejercicio_08()
    ejercicio_09()
    ejercicio_10()
    
    print(f"\n✅ 10 archivos SVG generados en: {OUTPUT_DIR}")
