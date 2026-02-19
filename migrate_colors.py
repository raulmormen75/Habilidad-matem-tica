
import os
import glob

# Files to process
FILES = [
    r"C:\Users\spart\IFR\Habilidad matemática\03_Figuras_en_secuencia.txt",
    r"C:\Users\spart\IFR\Habilidad matemática\04_Giros_de_figuras.txt",
    r"C:\Users\spart\IFR\Habilidad matemática\05_Conteo_visual.txt"
]

REPLACEMENTS = [
    # Specific attribute replacements first (Fill vs Stroke logic)
    ('fill="#1C1E5A"', 'fill="var(--fig-fill)"'),
    ("fill='#1C1E5A'", "fill='var(--fig-fill)'"),
    
    ('stroke="#1C1E5A"', 'stroke="var(--fig-stroke)"'),
    ("stroke='#1C1E5A'", "stroke='var(--fig-stroke)'"),

    # Catch-all for #1C1E5A (likely Text fill or loose usage) -> Default to Stroke (High Contrast)
    ('"#1C1E5A"', '"var(--fig-stroke)"'),
    ("'#1C1E5A'", "'var(--fig-stroke)'"),
    
    # Accent Color
    ('"#2CE51E"', '"var(--fig-accent)"'),
    ("'#2CE51E'", "'var(--fig-accent)'"),
    
    # Background (should be removed or transparent, but if used as fill)
    ('"#14143A"', '"var(--fig-bg)"'),
    ("'#14143A'", "'var(--fig-bg)'"),
]

def process_file(path):
    if not os.path.exists(path):
        print(f"Skipping {path} (not found)")
        return

    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    original_content = content
    
    for old, new in REPLACEMENTS:
        content = content.replace(old, new)
        
    if content != original_content:
        with open(path, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Updated {os.path.basename(path)}")
    else:
        print(f"No changes in {os.path.basename(path)}")

if __name__ == "__main__":
    print("Migrating colors to CSS variables...")
    for f in FILES:
        process_file(f)
    print("Migration complete.")
