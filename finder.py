
try:
    with open("ejercicios.js", "r", encoding="utf-8") as f:
        content = f.read()

    targets = [
        'Identifica el tipo de proporción: si compras más litros',
        'Identifica el tipo de proporción: si hay más personas',
        'Suma las partes de la razón (2:3)'
    ]
    
    found_count = 0
    with open("current_ex8.txt", "w", encoding="utf-8") as out:
        for target in targets:
            idx = content.find(target)
            if idx != -1:
                print(f"Found: {target}")
                start = max(0, idx - 50)
                end = min(len(content), idx + 200)
                out.write(f"--- MATCH FOR: {target} ---\n")
                out.write(content[start:end] + "\n\n")
                found_count += 1
            else:
                print(f"NOT FOUND: {target}")

    if found_count == len(targets):
        print("All targets found.")
    else:
        print(f"Only {found_count}/{len(targets)} targets found.")

except Exception as e:
    print(f"Error: {e}")
