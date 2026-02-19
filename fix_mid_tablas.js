
const fs = require('fs');
const path = 'c:\\Users\\spart\\IFR\\Habilidad matemática\\ejercicios.js';

try {
    const fileContent = fs.readFileSync(path, 'utf8');

    const window = {};
    eval(fileContent);

    const data = window.HM_DATA;
    const sectionIndex = data.sections.findIndex(s => s.name === "Tablas con Números");

    if (sectionIndex !== -1) {
        const section = data.sections[sectionIndex];
        console.log(`Fixing mid-section exercises (6-10) in: ${section.name}`);

        // Define fixes for indices 5-9 (Exercises 6-10)
        const fixes = {
            5: { // Exercise 6 (Num "6")
                opciones: [
                    { label: "A", text: "(18)" }, { label: "B", text: "(19)" },
                    { label: "C", text: "(20)" }, { label: "D", text: "(21)" }
                ]
            },
            6: { // Exercise 7 (Num "7")
                opciones: [
                    { label: "A", text: "(22)" }, { label: "B", text: "(23)" },
                    { label: "C", text: "(24)" }, { label: "D", text: "(25)" }
                ]
            },
            7: { // Exercise 8 (Num "8")
                opciones: [
                    { label: "A", text: "(14)" }, { label: "B", text: "(15)" },
                    { label: "C", text: "(16)" }, { label: "D", text: "(17)" }
                ]
            },
            8: { // Exercise 9 (Num "9")
                opciones: [
                    { label: "A", text: "(20)" }, { label: "B", text: "(21)" },
                    { label: "C", text: "(22)" }, { label: "D", text: "(24)" }
                ]
            },
            9: { // Exercise 10 (Num "10")
                opciones: [
                    { label: "A", text: "(33)" }, { label: "B", text: "(34)" },
                    { label: "C", text: "(35)" }, { label: "D", text: "(36)" }
                ]
            }
        };

        let updatedCount = 0;

        for (const [indexStr, fix] of Object.entries(fixes)) {
            const index = parseInt(indexStr);
            const ex = section.exercises[index];

            console.log(`Fixing Exercise Index ${index} (Num: ${ex.num})`);

            ex.opciones = fix.opciones;

            // Clean enunciado
            if (ex.enunciado.includes("A)")) {
                const parts = ex.enunciado.split("A)");
                ex.enunciado = parts[0].trim();
                // Ensure there's something left
                if (!ex.enunciado) ex.enunciado = "Encuentra el valor faltante:";
            }

            updatedCount++;
        }

        console.log(`Updated ${updatedCount} exercises.`);

        const newContent = `window.HM_DATA = ${JSON.stringify(data, null, 2)};`;
        fs.writeFileSync(path, newContent);
        console.log("File saved successfully.");

    } else {
        console.error("Section not found.");
    }
} catch (e) {
    console.error("Error modifying file:", e);
}
