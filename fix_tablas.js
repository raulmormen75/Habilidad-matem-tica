
const fs = require('fs');
const path = 'c:\\Users\\spart\\IFR\\Habilidad matemática\\ejercicios.js';

try {
    const fileContent = fs.readFileSync(path, 'utf8');

    // Mock window to capture the data
    const window = {};
    eval(fileContent);

    const data = window.HM_DATA;
    const sectionIndex = data.sections.findIndex(s => s.name === "Tablas con Números");

    if (sectionIndex !== -1) {
        const section = data.sections[sectionIndex];
        console.log(`Found section: ${section.name} with ${section.exercises.length} exercises.`);

        // Updates map: Old Num -> New Data
        const updates = {
            "1": {
                newNum: "11",
                opciones: [{ label: "A", text: "(82)" }, { label: "B", text: "(83)" }, { label: "C", text: "(84)" }, { label: "D", text: "(85)" }]
            },
            "2": {
                newNum: "12",
                opciones: [{ label: "A", text: "(18)" }, { label: "B", text: "(19)" }, { label: "C", text: "(20)" }, { label: "D", text: "(21)" }]
            },
            "3": {
                newNum: "13",
                opciones: [{ label: "A", text: "(7)" }, { label: "B", text: "(8)" }, { label: "C", text: "(9)" }, { label: "D", text: "(10)" }]
            },
            "4": {
                newNum: "14",
                opciones: [{ label: "A", text: "(26)" }, { label: "B", text: "(27)" }, { label: "C", text: "(28)" }, { label: "D", text: "(29)" }]
            },
            "5": {
                newNum: "15",
                opciones: [{ label: "A", text: "(23)" }, { label: "B", text: "(24)" }, { label: "C", text: "(25)" }, { label: "D", text: "(26)" }]
            }
        };

        let updatedCount = 0;
        section.exercises.forEach(ex => {
            if (updates[ex.num]) {
                const update = updates[ex.num];
                console.log(`Updating Exercise ${ex.num} -> ${update.newNum}`);

                ex.num = update.newNum;
                ex.opciones = update.opciones;

                // Clean enunciado: remove options text "A) ..."
                // Simple heuristic: take the part before "A)"
                if (ex.enunciado.includes("A)")) {
                    ex.enunciado = ex.enunciado.split("A)")[0].trim();
                } else if (ex.enunciado.trim() === "") {
                    ex.enunciado = "Encuentra el número faltante:";
                }

                updatedCount++;
            }
        });

        console.log(`Updated ${updatedCount} exercises.`);

        // Serialize back to file
        // We use null, 2 for indentation to make it readable
        const newContent = `window.HM_DATA = ${JSON.stringify(data, null, 2)};`;
        fs.writeFileSync(path, newContent);
        console.log("File saved successfully.");

    } else {
        console.error("Section 'Tablas con Números' not found.");
    }

} catch (e) {
    console.error("Error modifying file:", e);
}
