
import os
import re
import math

# --- LOGIC WITH CSS VARIABLES ---

# Using CSS variables for theme awareness
COLOR_STROKE = "var(--fig-stroke)"  # Dark: White, Light: Navy
COLOR_FILL = "var(--fig-fill)"      # Dark: Blue, Light: Navy (or should be Navy for visibility?)
                                    # User said Light: "figFill: #1C1E5A".
COLOR_ACCENT = "var(--fig-accent)"  # Green
COLOR_MUTED = "var(--fig-muted)"    # Translucent

# Helper for text (numbers etc) - usually Stroke color (High contrast)
COLOR_TEXT = "var(--fig-stroke)"

def get_svg_01():
    width, height = 500, 120
    box_w = 100
    margin = 20
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}">'
    
    for i in range(4):
        x_offset = margin + i * (box_w + 15)
        num_lines = i + 1 if i < 3 else 0
        
        # Container: Stroke
        svg += f'\n  <rect x="{x_offset}" y="10" width="{box_w}" height="{box_w}" fill="none" stroke="{COLOR_STROKE}" stroke-width="3"/>'
        if i < 3:
            spacing = box_w / (num_lines + 1)
            for j in range(num_lines):
                lx = x_offset + spacing * (j + 1)
                # Lines: Green (Accent)
                svg += f'\n  <line x1="{lx}" y1="20" x2="{lx}" y2="100" stroke="{COLOR_ACCENT}" stroke-width="3"/>'
        else:
            svg += f'\n  <text x="{x_offset + 50}" y="70" font-size="40" fill="{COLOR_ACCENT}" text-anchor="middle" font-family="Arial">?</text>'
    
    svg += '\n</svg>'
    return svg

def get_svg_02():
    width, height = 500, 120
    r = 45
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}">'
    
    filled_quadrants = [0, 1, 2, -1]
    for i, filled in enumerate(filled_quadrants):
        cx = 70 + i * 115
        cy = 60
        # Circle & Lines: Stroke
        svg += f'\n  <circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{COLOR_STROKE}" stroke-width="3"/>'
        svg += f'\n  <line x1="{cx-r}" y1="{cy}" x2="{cx+r}" y2="{cy}" stroke="{COLOR_STROKE}" stroke-width="2"/>'
        svg += f'\n  <line x1="{cx}" y1="{cy-r}" x2="{cx}" y2="{cy+r}" stroke="{COLOR_STROKE}" stroke-width="2"/>'
        
        if filled >= 0:
            # Filled Quadrant: Fill Color
            path = ""
            if filled == 0: path = f'M{cx},{cy} L{cx+r},{cy} A{r},{r} 0 0 0 {cx},{cy-r} Z'
            elif filled == 1: path = f'M{cx},{cy} L{cx},{cy+r} A{r},{r} 0 0 0 {cx+r},{cy} Z'
            elif filled == 2: path = f'M{cx},{cy} L{cx-r},{cy} A{r},{r} 0 0 0 {cx},{cy+r} Z'
            elif filled == 3: path = f'M{cx},{cy} L{cx},{cy-r} A{r},{r} 0 0 0 {cx-r},{cy} Z'
            
            svg += f'\n  <path d="{path}" fill="{COLOR_FILL}"/>'
        else:
            svg += f'\n  <text x="{cx}" y="{cy+10}" font-size="30" fill="{COLOR_ACCENT}" text-anchor="middle" font-family="Arial">?</text>'
            
    svg += '\n</svg>'
    return svg

def get_svg_03():
    width, height = 500, 120
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}">'
    patterns = [(40, 8), (25, 15), (40, 8), (-1, -1)]
    for i, (rc, rp) in enumerate(patterns):
        cx = 70 + i * 115
        cy = 60
        if rc > 0:
            # Outer: Stroke
            svg += f'\n  <circle cx="{cx}" cy="{cy}" r="{rc}" fill="none" stroke="{COLOR_STROKE}" stroke-width="3"/>'
            # Inner point: Accent (Green) or Fill? "Punto grande/pequeño". Usually emphasis.
            svg += f'\n  <circle cx="{cx}" cy="{cy}" r="{rp}" fill="{COLOR_ACCENT}"/>'
        else:
            svg += f'\n  <circle cx="{cx}" cy="{cy}" r="40" fill="none" stroke="{COLOR_STROKE}" stroke-width="3" stroke-dasharray="5,5"/>'
            svg += f'\n  <text x="{cx}" y="{cy+10}" font-size="30" fill="{COLOR_ACCENT}" text-anchor="middle" font-family="Arial">?</text>'
    svg += '\n</svg>'
    return svg

def get_svg_04():
    width, height = 500, 130
    grid_size = 3
    cell = 30
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}">'
    positions = [(0, 0), (1, 1), (2, 2), (-1, -1)]
    for fig, (px, py) in enumerate(positions):
        x_off = 30 + fig * 120
        y_off = 15
        for row in range(grid_size):
            for col in range(grid_size):
                gx = x_off + col * cell
                gy = y_off + row * cell
                # Grid points: Muted (User requested avoid dark blue)
                svg += f'\n  <circle cx="{gx + cell/2}" cy="{gy + cell/2}" r="5" fill="{COLOR_MUTED}"/>'
        if px >= 0:
            mx = x_off + px * cell + cell/2
            my = y_off + py * cell + cell/2
            # Active point: Accent
            svg += f'\n  <circle cx="{mx}" cy="{my}" r="12" fill="{COLOR_ACCENT}"/>'
        else:
            svg += f'\n  <text x="{x_off + cell*1.5}" y="{y_off + cell*1.5 + 10}" font-size="30" fill="{COLOR_ACCENT}" text-anchor="middle" font-family="Arial">?</text>'
    svg += '\n</svg>'
    return svg

def get_svg_05():
    width, height = 500, 130
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}">'
    # shapes: [(sides, color_type)]
    # Color types: 'BLUE' or 'GREEN'.
    shapes = [(3, 'BLUE'), (4, 'GREEN'), (5, 'BLUE'), (-1, None)]
    for i, (sides, ctype) in enumerate(shapes):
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
            
            fill = COLOR_FILL if ctype == 'BLUE' else COLOR_ACCENT
            # Add Stroke to shape
            svg += f'\n  <polygon points="{" ".join(points)}" fill="{fill}" stroke="{COLOR_STROKE}" stroke-width="2"/>'
        else:
            svg += f'\n  <circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{COLOR_STROKE}" stroke-width="2" stroke-dasharray="5,5"/>'
            svg += f'\n  <text x="{cx}" y="{cy+10}" font-size="30" fill="{COLOR_ACCENT}" text-anchor="middle" font-family="Arial">?</text>'
    svg += '\n</svg>'
    return svg

def get_svg_06():
    width, height = 500, 130
    cell = 40
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}">'
    states = [[True, True, True, True], [True, False, True, True], [True, False, True, False], None]
    for fig, state in enumerate(states):
        x_off = 30 + fig * 115
        y_off = 25
        # Frame: Stroke
        svg += f'\n  <rect x="{x_off}" y="{y_off}" width="{cell*2}" height="{cell*2}" fill="none" stroke="{COLOR_STROKE}" stroke-width="2"/>'
        if state:
            positions = [(0, 0), (1, 0), (0, 1), (1, 1)]
            for idx, (dx, dy) in enumerate(positions):
                if state[idx]:
                    # Filled blocks: Fill Color
                    svg += f'\n  <rect x="{x_off + dx*cell + 2}" y="{y_off + dy*cell + 2}" width="{cell-4}" height="{cell-4}" fill="{COLOR_FILL}"/>'
        else:
            svg += f'\n  <text x="{x_off + cell}" y="{y_off + cell + 10}" font-size="30" fill="{COLOR_ACCENT}" text-anchor="middle" font-family="Arial">?</text>'
    svg += '\n</svg>'
    return svg

def get_svg_07():
    width, height = 600, 120
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}">'
    # Symbols + =
    svg += f'\n  <line x1="30" y1="60" x2="70" y2="60" stroke="{COLOR_STROKE}" stroke-width="3"/>'
    svg += f'\n  <text x="85" y="70" font-size="25" fill="{COLOR_ACCENT}" font-family="Arial">+</text>'
    svg += f'\n  <line x1="110" y1="30" x2="110" y2="90" stroke="{COLOR_STROKE}" stroke-width="3"/>'
    svg += f'\n  <text x="135" y="70" font-size="25" fill="{COLOR_ACCENT}" font-family="Arial">=</text>'
    # Cross
    svg += f'\n  <line x1="160" y1="60" x2="200" y2="60" stroke="{COLOR_STROKE}" stroke-width="3"/>'
    svg += f'\n  <line x1="180" y1="30" x2="180" y2="90" stroke="{COLOR_STROKE}" stroke-width="3"/>'
    # Sep
    svg += f'\n  <line x1="230" y1="10" x2="230" y2="110" stroke="{COLOR_ACCENT}" stroke-width="1" stroke-dasharray="5,5"/>'
    # Problem
    # Square
    svg += f'\n  <rect x="260" y="30" width="60" height="60" fill="none" stroke="{COLOR_STROKE}" stroke-width="3"/>'
    svg += f'\n  <text x="335" y="70" font-size="25" fill="{COLOR_ACCENT}" font-family="Arial">+</text>'
    # X
    svg += f'\n  <line x1="360" y1="30" x2="420" y2="90" stroke="{COLOR_STROKE}" stroke-width="3"/>'
    svg += f'\n  <line x1="420" y1="30" x2="360" y2="90" stroke="{COLOR_STROKE}" stroke-width="3"/>'
    svg += f'\n  <text x="445" y="70" font-size="25" fill="{COLOR_ACCENT}" font-family="Arial">=</text>'
    # Question
    svg += f'\n  <rect x="470" y="30" width="60" height="60" fill="none" stroke="{COLOR_STROKE}" stroke-width="2" stroke-dasharray="5,5"/>'
    svg += f'\n  <text x="500" y="70" font-size="30" fill="{COLOR_ACCENT}" text-anchor="middle" font-family="Arial">?</text>'
    svg += '\n</svg>'
    return svg

def get_svg_08():
    width, height = 500, 130
    r = 40
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}">'
    arrow_angles = [0, 45, 90, -1]
    point_angles = [0, 270, 180, -1]
    for i in range(4):
        cx = 70 + i * 115
        cy = 65
        svg += f'\n  <circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{COLOR_STROKE}" stroke-width="2"/>'
        if arrow_angles[i] >= 0:
            angle_rad = math.radians(arrow_angles[i] - 90)
            ax = cx + (r-10) * math.cos(angle_rad)
            ay = cy + (r-10) * math.sin(angle_rad)
            # Arrow stem: Accent
            svg += f'\n  <line x1="{cx}" y1="{cy}" x2="{ax}" y2="{ay}" stroke="{COLOR_ACCENT}" stroke-width="2"/>'
            head_size = 8
            h1_angle = angle_rad + math.radians(150)
            h2_angle = angle_rad - math.radians(150)
            hx1, hy1 = ax + head_size * math.cos(h1_angle), ay + head_size * math.sin(h1_angle)
            hx2, hy2 = ax + head_size * math.cos(h2_angle), ay + head_size * math.sin(h2_angle)
            # Arrow head: Accent
            svg += f'\n  <polygon points="{ax},{ay} {hx1},{hy1} {hx2},{hy2}" fill="{COLOR_ACCENT}"/>'
            # Point on edge: Fill Color
            pangle_rad = math.radians(point_angles[i] - 90)
            px = cx + r * math.cos(pangle_rad)
            py = cy + r * math.sin(pangle_rad)
            svg += f'\n  <circle cx="{px}" cy="{py}" r="6" fill="{COLOR_FILL}"/>'
        else:
            svg += f'\n  <text x="{cx}" y="{cy+10}" font-size="30" fill="{COLOR_ACCENT}" text-anchor="middle" font-family="Arial">?</text>'
    svg += '\n</svg>'
    return svg

def get_svg_09():
    width, height = 550, 120
    dw, dh = 50, 80
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}">'
    top_vals = [1, 2, 4, 7, -1]
    bot_vals = [6, 6, 5, 5, -1]
    for i in range(5):
        x = 20 + i * (dw + 20)
        y = 20
        # Domino Outline: Stroke
        svg += f'\n  <rect x="{x}" y="{y}" width="{dw}" height="{dh}" fill="none" stroke="{COLOR_STROKE}" stroke-width="2" rx="5"/>'
        svg += f'\n  <line x1="{x}" y1="{y + dh/2}" x2="{x + dw}" y2="{y + dh/2}" stroke="{COLOR_STROKE}" stroke-width="2"/>'
        t_txt = str(top_vals[i]) if top_vals[i] >= 0 else "?"
        b_txt = str(bot_vals[i]) if bot_vals[i] >= 0 else "?"
        
        # Numbers: Use COLOR_TEXT (Stroke) as requested
        # But '?' should probably be Accent? User didn't specify question mark.
        # I'll keep numbers as COLOR_TEXT and '?' as COLOR_ACCENT if it's the target.
        # The logic below uses t_txt which is number or '?'.
        # I'll split logic.
        
        fill_t = COLOR_TEXT if top_vals[i] >= 0 else COLOR_ACCENT
        fill_b = COLOR_TEXT if bot_vals[i] >= 0 else COLOR_ACCENT
        
        svg += f'\n  <text x="{x + dw/2}" y="{y + dh/4 + 8}" font-size="20" fill="{fill_t}" text-anchor="middle" font-family="Arial">{t_txt}</text>'
        svg += f'\n  <text x="{x + dw/2}" y="{y + 3*dh/4 + 8}" font-size="20" fill="{fill_b}" text-anchor="middle" font-family="Arial">{b_txt}</text>'
    svg += '\n</svg>'
    return svg

def get_svg_10():
    width, height = 620, 120
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}">'
    shapes = [('circle', 'dotted'), ('square', 'solid'), ('circle', 'solid'), ('square', 'dotted'), (None, None)]
    for i, (shape, tex) in enumerate(shapes):
        cx = 60 + i * 115
        cy = 60
        r = 35
        if shape:
            dash = "5,5" if tex == 'dotted' else "none"
            # Fill logic: Solid = Fill Color, Dotted = None
            fill = COLOR_FILL if tex == 'solid' else "none"
            stroke = COLOR_STROKE
            
            # Stroke logic: if dotted, use Muted? User said "Punteado: usar figMuted".
            if tex == 'dotted':
                stroke = COLOR_MUTED
            
            if shape == 'circle':
                svg += f'\n  <circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="3" stroke-dasharray="{dash}"/>'
            else:
                svg += f'\n  <rect x="{cx-r}" y="{cy-r}" width="{r*2}" height="{r*2}" fill="{fill}" stroke="{stroke}" stroke-width="3" stroke-dasharray="{dash}"/>'
        else:
            svg += f'\n  <circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{COLOR_MUTED}" stroke-width="2" stroke-dasharray="5,5"/>'
            svg += f'\n  <text x="{cx}" y="{cy+10}" font-size="30" fill="{COLOR_ACCENT}" text-anchor="middle" font-family="Arial">?</text>'
    svg += '\n</svg>'
    return svg

# --- INJECTION LOGIC ---

GENERATORS = [
    get_svg_01, get_svg_02, get_svg_03, get_svg_04, get_svg_05,
    get_svg_06, get_svg_07, get_svg_08, get_svg_09, get_svg_10
]

def inject_in_file(path):
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    parts = re.split(r'(\[EJERCICIO_\d+\])', content)
    new_content = parts[0]
    
    for k in range(1, len(parts), 2):
        header = parts[k]
        body = parts[k+1]
        
        ex_num_match = re.search(r'(\d+)', header)
        if ex_num_match:
            ex_idx = int(ex_num_match.group(1)) - 1
            if 0 <= ex_idx < len(GENERATORS):
                svg_code = GENERATORS[ex_idx]()
                block = f"\nGRAFICO_PRINCIPAL_SVG:\nSVG_PY: '''\n{svg_code}\n'''\n"
                
                # Replace existing block if present to update it
                if "GRAFICO_PRINCIPAL_SVG:" in body:
                    # Regex remove existing block
                    body = re.sub(r'GRAFICO_PRINCIPAL_SVG:.*?SVG_PY: \'{3}.*?\'{3}\s*', '', body, flags=re.DOTALL)
                    # Insert new block
                    body = body.replace("PREGUNTA_ECOEMS:", block + "PREGUNTA_ECOEMS:")
                    print(f"Updated SVG for Exercise {ex_idx+1}")
                elif "PREGUNTA_ECOEMS:" in body:
                    body = body.replace("PREGUNTA_ECOEMS:", block + "PREGUNTA_ECOEMS:")
                    print(f"Injected SVG for Exercise {ex_idx+1}")
        
        new_content += header + body

    with open(path, 'w', encoding='utf-8') as f:
        f.write(new_content)
    print("Done.")

if __name__ == "__main__":
    inject_in_file(r"C:\Users\spart\IFR\Habilidad matemática\03_Figuras_en_secuencia.txt")
