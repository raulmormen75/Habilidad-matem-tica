"""
Script para agregar acentos/tildes correctos al español mexicano
en los archivos TXT de ejercicios.
"""
import re
import os

# Diccionario de reemplazos de palabras sin acentos a palabras con acentos
REPLACEMENTS = {
    # Palabras comunes
    "numero": "número",
    "Numero": "Número",
    "numeros": "números",
    "Numeros": "Números",
    "sucesion": "sucesión",
    "Sucesion": "Sucesión",
    "solucion": "solución",
    "Solucion": "Solución",
    "patron": "patrón",
    "Patron": "Patrón",
    "termino": "término",
    "Termino": "Término",
    "terminos": "términos",
    "Terminos": "Términos",
    "division": "división",
    "Division": "División",
    "multiplicacion": "multiplicación",
    "Multiplicacion": "Multiplicación",
    "operacion": "operación",
    "Operacion": "Operación",
    "operaciones": "operaciones",  # ya correcto
    "ecuacion": "ecuación",
    "Ecuacion": "Ecuación",
    "fraccion": "fracción",
    "Fraccion": "Fracción",
    "fracciones": "fracciones",  # ya correcto
    "calculo": "cálculo",
    "Calculo": "Cálculo",
    "analisis": "análisis",
    "Analisis": "Análisis",
    "metodo": "método",
    "Metodo": "Método",
    "rapido": "rápido",
    "Rapido": "Rápido",
    "tipicas": "típicas",
    "tipicos": "típicos",
    "aritmetica": "aritmética",
    "Aritmetica": "Aritmética",
    "geometrica": "geométrica",
    "Geometrica": "Geométrica",
    "razon": "razón",
    "Razon": "Razón",
    "razones": "razones",  # ya correcto
    "incognita": "incógnita",
    "Incognita": "Incógnita",
    "posicion": "posición",
    "Posicion": "Posición",
    "posiciones": "posiciones",  # ya correcto
    "seccion": "sección",
    "Seccion": "Sección",
    "explicacion": "explicación",
    "Explicacion": "Explicación",
    "verificacion": "verificación",
    "Verificacion": "Verificación",
    "resolucion": "resolución",
    "Resolucion": "Resolución",
    "cual": "cuál",
    "Cual": "Cuál",
    "cuales": "cuáles",
    "Cuales": "Cuáles",
    "como": "cómo",
    "Como": "Cómo",
    "asi": "así",
    "Asi": "Así",
    "mas": "más",
    "Mas": "Más",
    "tambien": "también",
    "Tambien": "También",
    "ademas": "además",
    "Ademas": "Además",
    "ultima": "última",
    "Ultima": "Última",
    "ultimo": "último",
    "Ultimo": "Último",
    "proxima": "próxima",
    "Proxima": "Próxima",
    "proximo": "próximo",
    "Proximo": "Próximo",
    "unica": "única",
    "Unica": "Única",
    "unico": "único",
    "Unico": "Único",
    "facil": "fácil",
    "Facil": "Fácil",
    "dificil": "difícil",
    "Dificil": "Difícil",
    "valido": "válido",
    "Valido": "Válido",
    "valida": "válida",
    "Valida": "Válida",
    "logica": "lógica",
    "Logica": "Lógica",
    "logico": "lógico",
    "Logico": "Lógico",
    "matematica": "matemática",
    "Matematica": "Matemática",
    "matematicas": "matemáticas",
    "Matematicas": "Matemáticas",
    "grafica": "gráfica",
    "Grafica": "Gráfica",
    "graficas": "gráficas",
    "Graficas": "Gráficas",
    "triangulo": "triángulo",
    "Triangulo": "Triángulo",
    "triangulos": "triángulos",
    "Triangulos": "Triángulos",
    "rectangulo": "rectángulo",
    "Rectangulo": "Rectángulo",
    "circulo": "círculo",
    "Circulo": "Círculo",
    "angulo": "ángulo",
    "Angulo": "Ángulo",
    "angulos": "ángulos",
    "Angulos": "Ángulos",
    "linea": "línea",
    "Linea": "Línea",
    "lineas": "líneas",
    "Lineas": "Líneas",
    "area": "área",
    "Area": "Área",
    "areas": "áreas",
    "Areas": "Áreas",
    "pagina": "página",
    "Pagina": "Página",
    "paginas": "páginas",
    "Paginas": "Páginas",
    "cuadratica": "cuadrática",
    "Cuadratica": "Cuadrática",
    "cuadratico": "cuadrático",
    "Cuadratico": "Cuadrático",
    "cubica": "cúbica",
    "Cubica": "Cúbica",
    "cubico": "cúbico",
    "Cubico": "Cúbico",
    "exponencial": "exponencial",  # ya correcto
    "logaritmica": "logarítmica",
    "Logaritmica": "Logarítmica",
    "funcion": "función",
    "Funcion": "Función",
    "funciones": "funciones",  # ya correcto
    "relacion": "relación",
    "Relacion": "Relación",
    "proporcion": "proporción",
    "Proporcion": "Proporción",
    "proporciones": "proporciones",  # ya correcto
    "comparacion": "comparación",
    "Comparacion": "Comparación",
    "informacion": "información",
    "Informacion": "Información",
    "combinacion": "combinación",
    "Combinacion": "Combinación",
    "permutacion": "permutación",
    "Permutacion": "Permutación",
    "variacion": "variación",
    "Variacion": "Variación",
    "sustitucion": "sustitución",
    "Sustitucion": "Sustitución",
    "representacion": "representación",
    "Representacion": "Representación",
    "interpretacion": "interpretación",
    "Interpretacion": "Interpretación",
    "conclusion": "conclusión",
    "Conclusion": "Conclusión",
    "afirmacion": "afirmación",
    "Afirmacion": "Afirmación",
    "negacion": "negación",
    "Negacion": "Negación",
    "identificacion": "identificación",
    "Identificacion": "Identificación",
    "aplicacion": "aplicación",
    "Aplicacion": "Aplicación",
    "multiplicar": "multiplicar",  # ya correcto
    "dividir": "dividir",  # ya correcto
    "sumar": "sumar",  # ya correcto
    "restar": "restar",  # ya correcto
    # Verbos conjugados comunes
    "salio": "salió",
    "paso": "pasó",  # cuidado: contexto
    "multiplico": "multiplicó",
    "dividio": "dividió",
    "sumo": "sumó",
    "resto": "restó",
    "calculo": "calculó",  # cuidado: sustantivo vs verbo
    "verifico": "verificó",
    "obtuvo": "obtuvo",  # ya correcto
    "encontro": "encontró",
    "determino": "determinó",
    "identifico": "identificó",
    "concluyo": "concluyó",
    "aplico": "aplicó",
    "analizo": "analizó",
    "resolvio": "resolvió",
    "sustituyo": "sustituyó",
    "comparo": "comparó",
    # Adverbios interrogativos (para preguntas)
    "que ": "qué ",  # Cuidado con contexto
    "Que ": "Qué ",
    # Otras palabras
    "segun": "según",
    "Segun": "Según",
    "traves": "través",
    "aqui": "aquí",
    "ahi": "ahí",
    "alli": "allí",
    "atras": "atrás",
    "despues": "después",
    "Despues": "Después",
}

# Palabras que NO deben cambiarse (para evitar falsos positivos)
SKIP_PATTERNS = [
    "como resultado",  # "como" no interrogativo
    "como se",
    "como el",
    "como la",
    "como un",
    "como una",
    "asi que",
    r"que [a-z]+ que",  # "que" relativo
]

def add_accents(text):
    """Agrega acentos a palabras en español"""
    result = text
    
    # Primero, manejar casos especiales de palabras completas
    for old, new in REPLACEMENTS.items():
        # Solo reemplazar palabras completas (no partes de otras palabras)
        pattern = r'\b' + re.escape(old) + r'\b'
        result = re.sub(pattern, new, result)
    
    # Casos especiales que necesitan contexto
    # "Que" al inicio de pregunta
    result = re.sub(r'\bQue numero\b', 'Qué número', result)
    result = re.sub(r'\bQue numeros\b', 'Qué números', result)
    result = re.sub(r'\bQue valor\b', 'Qué valor', result)
    result = re.sub(r'\bQue figura\b', 'Qué figura', result)
    result = re.sub(r'\bQue opcion\b', 'Qué opción', result)
    result = re.sub(r'\bQue resultado\b', 'Qué resultado', result)
    
    return result

def process_file(filepath):
    """Procesa un archivo TXT y agrega acentos"""
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Contar cambios
    original_len = len(content)
    
    # Aplicar acentos
    new_content = add_accents(content)
    
    # Calcular diferencias
    changes = sum(1 for a, b in zip(content, new_content) if a != b)
    
    # Guardar
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(new_content)
    
    return changes

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1:
        filepath = sys.argv[1]
    else:
        filepath = r"C:\Users\spart\IFR\Habilidad matemática\01_Series_de_numeros.txt"
    
    if os.path.exists(filepath):
        changes = process_file(filepath)
        print(f"[OK] Procesado: {os.path.basename(filepath)}")
        print(f"     Caracteres modificados: {changes}")
    else:
        print(f"[ERROR] Archivo no encontrado: {filepath}")
