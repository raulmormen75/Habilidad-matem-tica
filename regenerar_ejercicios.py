"""
Script para regenerar ejercicios.js desde los archivos TXT fuente
Instituto Fernando Ramírez - Habilidad Matemática
"""
import os
import re
import math
import json

BASE_DIR = r"C:\Users\spart\IFR\Habilidad matemática"

# Configuración de secciones
SECTIONS = [
    {"file": "01_Series_de_numeros.txt", "name": "Series de Números", "shortName": "Series", "desc": "Encontrar el patrón y completar términos faltantes"},
    {"file": "02_Tablas_con_numeros.txt", "name": "Tablas con Números", "shortName": "Tablas", "desc": "Número faltante por regla horizontal y vertical"},
    {"file": "03_Figuras_en_secuencia.txt", "name": "Figuras en Secuencia", "shortName": "Figuras", "desc": "Identificar el cambio (crece, alterna, se mueve, se repite)"},
    {"file": "04_Giros_de_figuras.txt", "name": "Giros de Figuras", "shortName": "Giros", "desc": "Rotaciones de 90° y 180°"},
    {"file": "05_Conteo_visual.txt", "name": "Conteo Visual", "shortName": "Conteo", "desc": "Contar cuadrados, hexágonos y figuras combinadas sin duplicar ni omitir"},
    {"file": "06_Series_dos_reglas.txt", "name": "Series con Dos Reglas", "shortName": "Dos Reglas", "desc": "Series con dos reglas que se turnan"},
    {"file": "07_Series_por_ciclos.txt", "name": "Series por Ciclos", "shortName": "Ciclos", "desc": "Patrón que se repite cada k pasos"},
    {"file": "08_Problemas_proporciones.txt", "name": "Problemas de Proporciones", "shortName": "Proporciones", "desc": "Elegir datos, comparar, descartar y resolver"},
    {"file": "09_Dos_datos_cruzados.txt", "name": "Dos Datos Cruzados", "shortName": "Cruzados", "desc": "Encontrar valores usando pistas y relaciones"},
    {"file": "10_Proporcionalidad_en_contexto.txt", "name": "Proporcionalidad en Contexto", "shortName": "Contexto", "desc": "Proporcionalidad simple en contexto"},
]

# ------------------------------------------------------------------------------
# ------------------------------------------------------------------------------
# FUNCIONES SVG (Para eval)
# ------------------------------------------------------------------------------
def svg_wrap(elements, w=140, h=140):
    if isinstance(elements, str): elements = [elements]
    body = "\n".join(elements)
    # Centrar contenido si es necesario o dejarlo como está.
    # El viewBox 0 0 140 140 es consistente.
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">\n{body}\n</svg>'

def svg_rect(x, y, w, h, stroke="var(--fig-stroke)", sw=4, fill="none", dash=None):
    da = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{da}/>'

def svg_line(x1, y1, x2, y2, stroke="var(--fig-stroke)", sw=4, dash=None):
    da = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{stroke}" stroke-width="{sw}"{da}/>'

def svg_circle(cx, cy, r, stroke="var(--fig-stroke)", sw=4, fill="none", dash=None):
    da = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{da}/>'

def poly_points(cx, cy, r, n, rot_deg=-90):
    rot = math.radians(rot_deg)
    pts = []
    for k in range(n):
        a = rot + 2*math.pi*k/n
        x = cx + r*math.cos(a)
        y = cy + r*math.sin(a)
        pts.append((x,y))
    return " ".join(f"{x:.1f},{y:.1f}" for x,y in pts)

def svg_polygon(cx, cy, r, n, rot_deg=-90, stroke="var(--fig-stroke)", sw=4, fill="none", dash=None):
    da = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<polygon points="{poly_points(cx,cy,r,n,rot_deg)}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{da}/>'

def svg_text(x, y, txt, size=22, fill="var(--fig-stroke)", anchor="middle"):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" font-family="Arial">{txt}</text>'

def svg_sector_quadrant(cx, cy, r, quadrant, fill="var(--fig-fill)"):
    angles = {"UR": (0,90), "LR": (90,180), "LL": (180,270), "UL": (270,360)}
    a1, a2 = angles[quadrant]
    x1 = cx + r*math.cos(math.radians(a1))
    y1 = cy - r*math.sin(math.radians(a1))
    x2 = cx + r*math.cos(math.radians(a2))
    y2 = cy - r*math.sin(math.radians(a2))
    return f'<path d="M {cx},{cy} L {x1:.1f},{y1:.1f} A {r},{r} 0 0 0 {x2:.1f},{y2:.1f} Z" fill="{fill}"/>'

def svg_L_shape(rot_deg=0, stroke="var(--fig-stroke)", sw=10):
    return (f'<g transform="rotate({rot_deg} 70 70)">'
            f'<line x1="45" y1="95" x2="45" y2="45" stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round"/>'
            f'<line x1="45" y1="95" x2="95" y2="95" stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round"/>'
            f'</g>')

def svg_arrow(cx=70, cy=70, length=45, angle_deg=0, stroke="var(--fig-stroke)", sw=6, fill="var(--fig-stroke)"):
    a = math.radians(angle_deg)
    head = 16 # Increased head size
    
    # End point of full arrow
    x2 = cx + length*math.cos(a)
    y2 = cy - length*math.sin(a)

    # Head vertices
    left = a + math.radians(150)
    right = a - math.radians(150)
    xL = x2 + head*math.cos(left)
    yL = y2 - head*math.sin(left)
    xR = x2 + head*math.cos(right)
    yR = y2 - head*math.sin(right)
    
    # Shaft end point (retracted to base of head to avoid overlap artifacts)
    # Cos(30) is approx 0.866. Let's retract about 0.7 * head
    shaft_len = length - (head * 0.7)
    xs = cx + shaft_len*math.cos(a)
    ys = cy - shaft_len*math.sin(a)
    
    return "\n".join([
        svg_line(cx, cy, xs, ys, stroke=stroke, sw=sw, dash=None), # Shaft
        f'<polygon points="{x2:.1f},{y2:.1f} {xL:.1f},{yL:.1f} {xR:.1f},{yR:.1f}" fill="{fill}"/>' # Head
    ])

def svg_grid_3x3_with_point(px, py):
    m = {0:40, 1:70, 2:100}
    elems = []
    for i in [0,1,2]:
        for j in [0,1,2]:
            elems.append(svg_circle(m[i], m[j], 4, stroke="var(--fig-muted)", sw=2, fill="var(--fig-muted)"))
    elems.append(svg_circle(m[px], m[py], 8, stroke="var(--fig-accent)", sw=2, fill="var(--fig-accent)"))
    return elems

def svg_cube_iso(cx, cy, size=40, fill_top="#eee", fill_left="#ccc", fill_right="#aaa", stroke="#1C1E5A"):
    # Cubo isométrico centrado en cx, cy (aprox)
    # size: longitud de arista
    dx = size * 0.866 # cos 30
    dy = size * 0.5   # sin 30
    
    # Vertices
    #     0
    #   1   2   (top face vertices around 0)
    #     3     (center point)
    #   4   5   (bottom corners)
    #     6     (lowest point)
    
    # Coordinates relative to center p3 (cx, cy)
    p3 = (cx, cy)
    p0 = (cx, cy - size) # Topmost? No, in iso projections height is usually scaled.
    # Let's use standard iso: x axis 30deg, y axis 150deg, z axis 90deg.
    # But for a simple cube drawing:
    p3x, p3y = cx, cy
    
    # Center (p3)
    # Top face: p0(top), p1(left-top), p3(center), p2(right-top) 
    # height of top face is 2*dy. width is 2*dx.
    
    # Adjust p0 to be top corner
    p0x, p0y = cx, cy - size
    # Actually, usually drawing starts from center p3.
    
    # Center (p3)
    # p1 = p3 + (-dx, -dy)
    # p2 = p3 + (dx, -dy)
    # p0 = p3 + (0, -2*dy)
    # p4 = p3 + (-dx, dy)
    # p5 = p3 + (dx, dy)
    # p6 = p3 + (0, 2*dy) -- this would be if looking from side?
    
    # Z axis is vertical. Side edges are vertical.
    # Edge length 'size'.
    # p3 (center of Y junction)
    # p4 = p3 - (0, size) -> p0 in previous logic?
    # Let's map standard "Y" shape
    # Center C (cx,cy)
    # Top P1 (cx, cy-size) ? No, vertical edge is p3 to p_down.
    
    # Correct Isomertic Cube logic:
    # Center point C (visible corner) = (cx, cy)
    # Top face center is above C.
    
    # Visual center of the whole hex = cx, cy.
    # Center point C = (cx, cy)
    
    # P_top = (cx, cy - size)
    # P_bottom = (cx, cy + size)
    # P_left_top = (cx - dx, cy - dy)
    # P_right_top = (cx + dx, cy - dy)
    # P_left_bot = (cx - dx, cy + dy)
    # P_right_bot = (cx + dx, cy + dy)
    
    # Faces:
    # Top: P_top, P_right_top, C, P_left_top
    # Left: P_left_top, C, P_left_bot, (no, P_left_bot connects to something else?)
    
    # Let's use simple hex geometry.
    # Center (cx, cy).
    # Vertices (starting top, clockwise):
    v1 = (cx, cy - size)
    v2 = (cx + dx, cy - dy)
    v3 = (cx + dx, cy + dy)
    v4 = (cx, cy + size)
    v5 = (cx - dx, cy + dy)
    v6 = (cx - dx, cy - dy)
    
    # Center point
    c = (cx, cy)
    
    # Top face: v1, v2, c, v6
    # Right face: v2, v3, v4, c
    # Left face: v6, c, v4, v5
    
    path_top = f"{v1[0]},{v1[1]} {v2[0]},{v2[1]} {c[0]},{c[1]} {v6[0]},{v6[1]}"
    path_right = f"{v2[0]},{v2[1]} {v3[0]},{v3[1]} {v4[0]},{v4[1]} {c[0]},{c[1]}"
    path_left = f"{v6[0]},{v6[1]} {c[0]},{c[1]} {v4[0]},{v4[1]} {v5[0]},{v5[1]}"
    
    return "\n".join([
        f'<polygon points="{path_top}" fill="{fill_top}" stroke="{stroke}" stroke-width="2" stroke-linejoin="round"/>',
        f'<polygon points="{path_left}" fill="{fill_left}" stroke="{stroke}" stroke-width="2" stroke-linejoin="round"/>',
        f'<polygon points="{path_right}" fill="{fill_right}" stroke="{stroke}" stroke-width="2" stroke-linejoin="round"/>'
    ])

def svg_text_iso(x, y, txt, face="top", size=22, fill="var(--fig-stroke)"):
    """
    Renders text aligned to an isometric face.
    face: 'top', 'left', 'right'
    """
    transform = ""
    # Standard isometric transforms for text on faces
    if face == "top":
        # Flatten Y to match isometric foreshortening (horizontal text)
        transform = 'scale(1, 0.577)'
    elif face == "left":
        # Left face: Horizontal lines slope +30 deg (Down-Right)
        transform = 'skewY(30)'
    elif face == "right":
        # Right face: Horizontal lines slope -30 deg (Up-Right)
        transform = 'skewY(-30)'
        
    return (f'<g transform="translate({x},{y}) {transform}">'
            f'<text x="0" y="0" font-size="{size}" fill="{fill}" '
            f'text-anchor="middle" dominant-baseline="middle" '
            f'font-family="Arial" font-weight="bold">{txt}</text>'
            f'</g>')

def svg_staircase_exploded(cx, cy, size=30, gap=15):
    """
    Generates an exploded view of a 3-layer staircase.
    Layer 1: 3x2
    Layer 2: 2x2
    Layer 3: 1x2
    """
    cubes = []
    dx = size * 0.866
    dy = size * 0.5
    
    # Define layers (Z index, usually 0 is bottom)
    # Drawing order: Back to Front, Bottom to Top.
    # However, SVG draws last on top. So we want frontmost/topmost drawn last.
    # Sort order: (row + col) ascending? No.
    # We want to draw things that are "behind" first.
    # Behind means "lower row index" (lighter y), "lower col index"? 
    # Actually, in standard iso:
    # Row 0 is far back. Row N is front.
    # Col 0 is left. Col N is right.
    # Z 0 is bottom. Z N is top.
    
    # We should iterate:
    # Z from 0 to 2
    #   Row from 0 to max_row
    #     Col from 0 to max_col
    
    # Layers configuration:
    # Layer 0 (Base): Rows 0,1,2. Cols 0,1.
    # Layer 1 (Mid): Rows 0,1. Cols 0,1.
    # Layer 2 (Top): Row 0. Cols 0,1.
    
    layers_config = [
        {"z": 0, "rows": [0,1,2], "cols": [0,1]},
        {"z": 1, "rows": [0,1], "cols": [0,1]},
        {"z": 2, "rows": [0], "cols": [0,1]}
    ]
    
    # To handle "exploded", we shift Y based on Z.
    # Normal Z shift is -size * z.
    # Exploded Z shift is -(size + gap) * z.
    
    # Drawing order loop
    # Ideally simply loops correct order.
    
    for layer in layers_config:
        z = layer["z"]
        # Exploded gap logic:
        # We can shift the whole layer up.
        # But we must ensure correct overlap within the layer?
        # Within a layer, standard sorting applies.
        # Between layers, if gap is large, higher layer is strictly above (visually separated).
        # If gap is small, we still want higher layer on top of lower layer.
        # SVG list order determines Z-order. So appending later = drawn on top.
        # So iterating Z 0->2 is correct.
        
        # Color nuances for depth perception?
        # User requested: "Caras superiores ligeramente más claras" 
        # svg_cube_iso defaults: fill_top="#eee", fill_left="#ccc", fill_right="#aaa"
        # We can keep slight variation or just standard. Standard is good.
        
        rows = layer["rows"]
        cols = layer["cols"]
        
        # Add visual separator (like a phantom plane?) No, just space.
        
        for r in rows:
            for c in cols:
                # Calculate screen position
                # Center (cx, cy) is ... where?
                # Let's align center of the structure to cx, cy.
                # Or just start at cx, cy as back-top reference?
                # Let's pivot around 0,0 relative and shift to cx, cy.
                
                # Iso transform:
                # x = (c - r) * dx
                # y = (c + r) * dy
                # z_shift = z * (size + gap) 
                
                # Center adjustment (approximate for 3x2 structure)
                # Max width approx 2*dx + 3*dx.
                
                # Let's just use cx, cy as top-center of the grid origin (0,0)
                
                tx = cx + (c - r) * dx
                ty = cy + (c + r) * dy - (z * (size + gap))
                
                # Make top face lighter?
                # Default is #eee. Let's make top layer brighter?
                # User said: "Caras superiores ligeramente más claras que las laterales" 
                # This is already the default in svg_cube_iso (#eee vs #ccc/#aaa).
                
                cubes.append(svg_cube_iso(tx, ty, size))
                
    return "\n".join(cubes)

def svg_rubik_missing(cx, cy, size=15, n=3, nx=None, ny=None, nz=None, missing_coords=None):
    """
    Generates a 3D structure of cubes with specific blocks missing.
    n: default dimension for cube (nx=n, ny=n, nz=n)
    nx, ny, nz: specific dimensions (Cols, Rows, Levels)
    missing_coords: list of tuples (r, c, z) to skip.
    r (row/depth): 0 (Back) to ny-1 (Front)
    c (col/width): 0 (Left) to nx-1 (Right)
    z (level/height): 0 (Bottom) to nz-1 (Top)
    """
    if missing_coords is None:
        missing_coords = []
    
    if nx is None: nx = n
    if ny is None: ny = n
    if nz is None: nz = n
    
    cubes = []
    dx = size * 0.866
    dy = size * 0.5
    
    # cx, cy is effectively the top-center of the bounding box of the grid ground plane?
    # We want to center the whole object. 
    # Let's keep existing positioning logic which worked for 3x3.
    
    for z in range(nz):
        for r in range(ny):
            for c in range(nx):
                if (r, c, z) in missing_coords:
                    continue
                
                tx = cx + (c - r) * dx
                ty = cy + (c + r) * dy - (z * size)
                
                cubes.append(svg_cube_iso(tx, ty, size))
    
    return "\n".join(cubes)

def svg_painted_cube_exploded(cx, cy, size=14, gap=20):
    """
    Generates an exploded 3-layer view of a 3x3x3 cube to illustrate
    the 'painted cube' theorem.
    - Exterior cubes are shown as wireframes (transparent).
    - The single interior cube (center of middle layer) is shown solid
      to highlight it as the answer.
    Layers are separated vertically for clarity.
    """
    cubes = []
    dx = size * 0.866
    dy = size * 0.5
    
    # Colors
    # User request: "que los cubos que no están pintados no tengan fondo"
    # referring to the exterior ones (which are the 'distractors' here).
    # And "solo esté pintado ese cubo" (referring to the answer cube).
    
    interior_fill = "var(--fig-accent)" # Highlight color for the answer
    exterior_fill = "none" # Transparent for others
    exterior_stroke = "var(--fig-stroke)"
    
    n = 3
    # Painter's algorithm order: 
    # Z: 0 (bottom) -> 2 (top) ? No, exploded view separates them.
    # We can draw layers independently.
    # Within each layer: back to front.
    
    for z in range(n):
        layer_cubes = []
        # Calculate base Y for this layer
        # If we use original logic: ty = cy + ... - z*(size+gap)
        # cy needs to be lower to center them.
        # Let's adjust cy outside or just use the passed cy.
        # User reported cutoff at bottom. 
        # Bottom layer is z=0. y is highest (positive).
        # We need to shift everything UP (lower y).
        
        for r in range(n):
            for c in range(n):
                tx = cx + (c - r) * dx
                ty = cy + (c + r) * dy - (z * (size + gap))
                
                # Is this cube on the exterior or interior?
                is_interior = (r == 1 and c == 1 and z == 1)
                
                if is_interior:
                    layer_cubes.append(svg_cube_iso(
                        tx, ty, size,
                        fill_top=interior_fill,
                        fill_left=interior_fill, # Make it uniform or slightly shaded?
                        # Let's use standard shading for 3D effect even if solid color
                        # svg_cube_iso handles shading if we pass specific colors?
                        # No, it takes fill_top, fill_left...
                        # Let's pass the accent var, CSS will handle it? 
                        # CSS vars don't automatically shade.
                        # Let's use a specific color or just the accent.
                        fill_right=interior_fill
                    ))
                    # Add label? User wants clean look.
                else:
                    layer_cubes.append(svg_cube_iso(
                        tx, ty, size,
                        fill_top=exterior_fill,
                        fill_left=exterior_fill,
                        fill_right=exterior_fill,
                        stroke=exterior_stroke
                    ))
        
        cubes.extend(layer_cubes)
    
        cubes.extend(layer_cubes)
    
    return "\n".join(cubes)

# ------------------------------------------------------------------------------
# PARSERS
# ------------------------------------------------------------------------------

def svg_table_grid(rows, cell_size=60):
    """
    Genera una tabla SVG con los datos proporcionados.
    rows: lista de listas de strings/números.
    Detecta '?' para resaltar.
    """
    nrows = len(rows)
    ncols = len(rows[0]) if nrows > 0 else 0
    w = ncols * cell_size
    h = nrows * cell_size
    
    rects = []
    texts = []
    
    # Outer border defined by the sum of cells
    
    for r in range(nrows):
        for c in range(ncols):
            x = c * cell_size
            y = r * cell_size
            val = str(rows[r][c]).strip()
            
            # Styles
            is_missing = val == '?'
            fill = "var(--accent-soft)" if is_missing else "none"
            stroke = "var(--fig-stroke)"
            text_fill = "var(--fig-stroke)" # Use stroke color for text in figures usually
            
            # Rect
            rects.append(f'<rect x="{x}" y="{y}" width="{cell_size}" height="{cell_size}" fill="{fill}" stroke="{stroke}" stroke-width="2"/>')
            
            # Text
            # Adjust font size based on length
            fs = 28 if len(val) < 3 else (22 if len(val) < 4 else 18)
            # Center text: x + cell_size/2, y + cell_size/2 + adjustment
            tx = x + cell_size/2
            ty = y + cell_size/2 + (fs/3) 
            
            if is_missing:
                val = "?"
                text_fill = "var(--fig-accent)"
                
            texts.append(f'<text x="{tx}" y="{ty}" font-size="{fs}" fill="{text_fill}" text-anchor="middle" font-family="Outfit, sans-serif" font-weight="bold">{val}</text>')
            
    return svg_wrap(rects + texts, w, h)

# ------------------------------------------------------------------------------
# PARSERS
# ------------------------------------------------------------------------------

def escape_js_string(s):
    """Escapa una cadena para uso en JavaScript"""
    if not s: return ""
    return s.replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n").replace("\r", "").replace("\t", "\\t")

def extract_between(content, start_marker, end_markers):
    """Extrae contenido entre marcadores"""
    pattern = re.escape(start_marker).replace(r'\ ', r'\s*')
    match = re.search(pattern, content, re.IGNORECASE)
    if not match: return ""
    start_idx = match.end()
    end_idx = len(content)
    for marker in end_markers:
        pattern = re.escape(marker)
        m = re.search(pattern, content[start_idx:], re.IGNORECASE)
        if m and (start_idx + m.start()) < end_idx:
            end_idx = start_idx + m.start()
    result = content[start_idx:end_idx].strip()
    return re.sub(r'^[👀🧾🧠✍️✅🔎🧪🚫\s:]+', '', result)

def parse_exercise_standard(block, exercise_num):
    """Parser para el formato original de texto"""
    ex = {
        "num": exercise_num,
        "tipo": "", "enunciado": "", "quePide": "", "datos": "",
        "guia": "", "resultado": "", "porQue": "", "verificacion": "",
        "errores": "", "opciones": [], "svg_principal": ""
    }
    end_markers = ["EJERCICIO", "----", "====", "PRÁCTICA EXTRA", "FIN DE SECCIÓN", "RETO"]
    ex["enunciado"] = extract_between(block, "ENUNCIADO ORIGINAL", ["¿QUÉ TE PIDE", "QUE TE PIDE"])
    ex["quePide"] = extract_between(block, "¿QUÉ TE PIDE", ["DATOS Y VARIABLES", "DATOS"])
    ex["datos"] = extract_between(block, "DATOS Y VARIABLES", ["GUÍA Y SOLUCIÓN", "GUIA"])
    ex["guia"] = extract_between(block, "GUÍA Y SOLUCIÓN PASO A PASO", ["RESULTADO FINAL"])
    ex["resultado"] = extract_between(block, "RESULTADO FINAL", ["¿POR QUÉ ESA RESPUESTA", "POR QUÉ ESA RESPUESTA"])
    ex["porQue"] = extract_between(block, "¿POR QUÉ ESA RESPUESTA ES CORRECTA", ["VERIFICACIÓN RÁPIDA", "VERIFICACION"])
    ex["verificacion"] = extract_between(block, "VERIFICACIÓN RÁPIDA", ["ERRORES COMUNES"])
    ex["errores"] = extract_between(block, "ERRORES COMUNES", end_markers)
    
    # Limpieza extra
    ex["enunciado"] = re.sub(r'\(COPIA EXACTA\):\s*', '', ex["enunciado"])
    ex["enunciado"] = re.sub(r'INSTRUCCIÓN_ANTIGRAVITY.*?(?=\n\n|\Z)', '', ex["enunciado"], flags=re.DOTALL).strip()
    
    # Clean "EJERCICIO 1 DE 1" garbage if present in title/tipo (though here it's empty)
    return ex

def parse_exercise_table(block, exercise_num):
    """Parser específico para Tablas (Sección 2) que genera SVG grid y limpia texto"""
    ex = parse_exercise_standard(block, exercise_num)
    
    # Logica para convertir "Fila X: ..." a SVG
    # Buscar patrón de Filas en el enunciado
    # Ejemplo: "Fila 1:  18   41   23"
    lines = ex["enunciado"].split('\n')
    rows = []
    clean_lines = []
    is_table_part = False
    
    for line in lines:
        stripped = line.strip()
        # Detectar linea de fila
        fila_match = re.match(r'Fila\s*\d+\s*:\s*(.+)', stripped, re.IGNORECASE)
        if fila_match:
            is_table_part = True
            # Extraer números
            # Usar regex para separar por espacios múltiples
            raw_nums = re.split(r'\s{2,}|\t', fila_match.group(1).strip())
            # Si split falla por tener solo espacios simples, intentar split simple
            if len(raw_nums) < 2:
                raw_nums = fila_match.group(1).split()
                
            clean_row = [x.strip() for x in raw_nums]
            rows.append(clean_row)
        else:
            # Mantener línea si no es parte de la tabla explicita (título, pregunta)
            if stripped and not is_table_part:
                clean_lines.append(stripped)
            # Si ya pasamos la tabla y hay más texto abajo (ej opciones), guardarlo?
            # En section 2, las opciones suelen estar en el bloque de opciones, no en enunciado (salvo que sea standard)
            # El campo 'enunciado' incluye las opciones A) B) etc en parse_exercise_standard si no se limpian
            # PERO parse_exercise_standard extrae opciones via regex en el JS normalmente, AQUI en python
            # las dejamos en el texto o las extraemos?
            # El parser estándar NO extrae opciones a la lista 'opciones', deja el texto plano.
            # Convertiremos las opciones a lista objetual también si es posible, pero prioridad es la TABLA.

    if rows:
        try:
            ex["svg_principal"] = svg_table_grid(rows)
            # Limpiar el enunciado para quitar las filas de texto, dejar solo la pregunta
            # Reconstruir enunciado sin las filas
            # Remove lines looking like "Fila X..."
            ex["enunciado"] = re.sub(r'Fila\s*\d+\s*:.*(\n|$)', '', ex["enunciado"]).strip()
            # Also remove the "Encuentra el número..." if redundant? No, keep instructions.
            # Ensure "Encuentra..." is kept.
        except Exception as e:
            print(f"Error generando SVG Tabla {exercise_num}: {e}")
            ex["svg_principal"] = f"<!-- Error Table SVG: {e} -->"

    return ex

def parse_exercise_visual(block, exercise_num):
    """Parser para el nuevo formato visual con SVG"""
    ex = {
        "num": exercise_num,
        "tipo": "", "enunciado": "", "quePide": "", "datos": "",
        "guia": "", "resultado": "", "porQue": "", "verificacion": "",
        "errores": "", "opciones": [], "svg_principal": ""
    }
    
    # Extraer campos principales
    ex["tipo"] = extract_between(block, "TIPO:", ["INSTRUCCIÓN_ANTIGRAVITY", "INSTRUCCION_ANTIGRAVITY", "GRAFICO_PRINCIPAL_SVG", "PREGUNTA_ECOEMS"])
    ex["enunciado"] = extract_between(block, "PREGUNTA_ECOEMS:", ["OPCIONES_ECOEMS"])
    
    # Extraer SVG Principal si existe
    svg_prin_block = extract_between(block, "GRAFICO_PRINCIPAL_SVG:", ["PREGUNTA_ECOEMS:", "OPCIONES_ECOEMS"])
    if svg_prin_block:
        svg_prin_match = re.search(r'SVG_PY(?:\s*\(.*?\))?:\s*(.+)', svg_prin_block, re.DOTALL)
        if svg_prin_match:
            code = svg_prin_match.group(1).strip()
            try:
                ex["svg_principal"] = eval(code, globals(), locals())
            except Exception as e:
                print(f"Error generando SVG PRINCIPAL para ejercicio {exercise_num}: {e}")
                ex["svg_principal"] = f"<!-- Error SVG Principal: {e} -->"

    # Extraer opciones (A-D) y generar SVGs
    opciones_block = extract_between(block, "OPCIONES_ECOEMS (A-D)", ["RESPUESTA_CORRECTA"])
    
    options_list = []
    parts = re.split(r'([A-D]\))', opciones_block)
    
    current_label = ""
    current_content = ""
    
    for part in parts:
        part = part.strip()
        if re.match(r'^[A-D]\)$', part):
            if current_label and current_content:
                options_list.append((current_label, current_content))
            current_label = part[0] # 'A'
            current_content = ""
        else:
            current_content = part
            
    if current_label and current_content:
        options_list.append((current_label, current_content))
        
    final_options = []
    for label, content in options_list:
        svg_split = content.split("SVG_PY")
        text_part = svg_split[0].strip()
        code_part = ""
        if len(svg_split) > 1:
            code_part = svg_split[1].strip()
            if code_part.startswith(":") or code_part.startswith("("):
                idx = code_part.find(":")
                if idx != -1:
                    code_part = code_part[idx+1:].strip()
        
        svg_content = ""
        if code_part:
            try:
                svg_content = eval(code_part, globals(), locals())
            except Exception as e:
                print(f"Error generando SVG para ejercicio {exercise_num} opcion {label}: {e}")
                svg_content = f"<!-- Error SVG: {e} -->"
        
        final_options.append({
            "label": label,
            "text": text_part,
            "svg": svg_content
        })
        
    ex["opciones"] = final_options
    
    ex["resultado"] = extract_between(block, "RESPUESTA_CORRECTA (para Antigravity):", ["PISTA_VISUAL"]).strip()
    if len(ex["resultado"]) <= 2: 
        ex["resultado"] = "Opción " + ex["resultado"]

    ex["guia"] = extract_between(block, "PISTA_VISUAL:", ["EXPLICACIÓN_ALUMNO", "EXPLICACION_ALUMNO"])
    ex["porQue"] = extract_between(block, "EXPLICACIÓN_ALUMNO:", ["[EJERCICIO", "FIN"])
    
    ex["quePide"] = ex["enunciado"]
    
    return ex

def split_into_exercises(content):
    """Divide el contenido en bloques"""
    patterns = [
        r'-{10,}\s*\n\s*EJERCICIO\s*\d+',
        r'\[EJERCICIO[_\s]*\d+\]',
        r'-{10,}\s*\n\s*RETO\s*\d+'
    ]
    combined_pattern = '|'.join(f'({p})' for p in patterns)
    matches = list(re.finditer(combined_pattern, content, re.IGNORECASE))
    
    if not matches: return []
    
    blocks = []
    for i, match in enumerate(matches):
        start = match.start()
        end = matches[i + 1].start() if i + 1 < len(matches) else len(content)
        block = content[start:end]
        
        num_match = re.search(r'(?:EJERCICIO|RETO)[_\s]*(\d+)', block, re.IGNORECASE)
        num = num_match.group(1) if num_match else str(i + 1)
        blocks.append((num, block))
    return blocks

def parse_txt_file(filepath):
    """Parsea archivo decidiendo el formato"""
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    blocks = split_into_exercises(content)
    exercises = []
    
    is_tables = "Tablas" in filepath or "02_" in filepath # Detect section 2
    
    for num, block in blocks:
        # Decidir parser
        if is_tables:
            ex = parse_exercise_table(block, num)
            if ex["enunciado"] or ex["quePide"]:
                exercises.append(ex)
        elif "SVG_PY" in block or "TIPO:" in block:
            ex = parse_exercise_visual(block, num)
            if ex["opciones"]: 
                exercises.append(ex)
        else:
            ex = parse_exercise_standard(block, num)
            if ex["enunciado"] or ex["quePide"]:
                exercises.append(ex)
            
    return exercises

def generate_js():
    """Genera el archivo ejercicios.js"""
    all_sections = []
    total_exercises = 0
    
    for sec_config in SECTIONS:
        filepath = os.path.join(BASE_DIR, sec_config["file"])
        if not os.path.exists(filepath):
            print(f"[SKIP] {sec_config['file']} no encontrado")
            continue
            
        exercises = parse_txt_file(filepath)
        total_exercises += len(exercises)
        
        all_sections.append({
            "name": sec_config["name"],
            "shortName": sec_config["shortName"],
            "description": sec_config["desc"],
            "exercises": exercises
        })
        print(f"[OK] {sec_config['file']}: {len(exercises)} ejercicios")
    
    js_lines = ["window.HM_DATA = { sections: ["]
    
    for si, section in enumerate(all_sections):
        ex_strings = []
        for ex in section["exercises"]:
            opts_json = json.dumps(ex["opciones"]) if ex["opciones"] else "[]"
            
            fields = [
                f'num:"{escape_js_string(ex["num"])}"',
                f'tipo:"{escape_js_string(ex["tipo"])}"',
                f'enunciado:"{escape_js_string(ex["enunciado"])}"',
                f'quePide:"{escape_js_string(ex["quePide"])}"',
                f'datos:"{escape_js_string(ex["datos"])}"',
                f'guia:"{escape_js_string(ex["guia"])}"',
                f'resultado:"{escape_js_string(ex["resultado"])}"',
                f'porQue:"{escape_js_string(ex["porQue"])}"',
                f'verificacion:"{escape_js_string(ex["verificacion"])}"',
                f'errores:"{escape_js_string(ex["errores"])}"',
                f'opciones:{opts_json}',
                f'svg_principal:"{escape_js_string(ex.get("svg_principal", ""))}"'
            ]
            ex_strings.append("{" + ",".join(fields) + "}")
        
        sec_fields = [
            f'name:"{escape_js_string(section["name"])}"',
            f'shortName:"{escape_js_string(section["shortName"])}"',
            f'description:"{escape_js_string(section["description"])}"',
            f'exercises:[{",".join(ex_strings)}]'
        ]
        js_lines.append("{" + ",".join(sec_fields) + "}" + ("," if si < len(all_sections)-1 else ""))
        
    js_lines.append("]};")
    
    output_path = os.path.join(BASE_DIR, "ejercicios.js")
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write("\n".join(js_lines))
    
    print(f"\n=== RESULTADO ===")
    print(f"Total ejercicios: {total_exercises}")
    print(f"Archivo generado: {output_path}")

if __name__ == "__main__":
    generate_js()
