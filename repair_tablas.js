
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
        console.log(`Repairing section: ${section.name}`);

        // Repair Index 0-4 (Restore Ex 1-5) and Index 10 (Fix Ex 11)

        // Exercise 1 (Index 0)
        section.exercises[0].num = "1";
        section.exercises[0].opciones = [{ label: "A", text: "(82)" }, { label: "B", text: "(83)" }, { label: "C", text: "(84)" }, { label: "D", text: "(85)" }];

        // Exercise 2 (Index 1)
        section.exercises[1].num = "2";
        section.exercises[1].opciones = [{ label: "A", text: "(18)" }, { label: "B", text: "(19)" }, { label: "C", text: "(20)" }, { label: "D", text: "(21)" }];

        // Exercise 3 (Index 2)
        section.exercises[2].num = "3";
        section.exercises[2].opciones = [{ label: "A", text: "(17)" }, { label: "B", text: "(18)" }, { label: "C", text: "(19)" }, { label: "D", text: "(20)" }];

        // Exercise 4 (Index 3)
        section.exercises[3].num = "4";
        section.exercises[3].opciones = [{ label: "A", text: "(47)" }, { label: "B", text: "(48)" }, { label: "C", text: "(49)" }, { label: "D", text: "(50)" }];

        // Exercise 5 (Index 4)
        section.exercises[4].num = "5";
        section.exercises[4].opciones = [{ label: "A", text: "(20)" }, { label: "B", text: "(21)" }, { label: "C", text: "(22)" }, { label: "D", text: "(23)" }];

        // Exercise 11 (Index 10) - Formerly duplicate "1"
        // Previous script set it to Num 11 but with Ex 1 options (82...). It should be 18...
        section.exercises[10].num = "11";
        section.exercises[10].opciones = [{ label: "A", text: "(18)" }, { label: "B", text: "(19)" }, { label: "C", text: "(20)" }, { label: "D", text: "(21)" }];

        console.log("Repaired indices 0-4 and 10.");

        // Indices 11-14 (Ex 12-15) should be correct from previous script, but let's confirm numbers just to be safe.
        // They were duplicate 2,3,4,5 so they mapped correctly in the previous script.
        // We verify their nums are 12-15.
        if (section.exercises[11].num !== "12") console.warn("Warning: Ex 11 num mismatch");
        if (section.exercises[12].num !== "13") console.warn("Warning: Ex 12 num mismatch");
        if (section.exercises[13].num !== "14") console.warn("Warning: Ex 13 num mismatch");
        if (section.exercises[14].num !== "15") console.warn("Warning: Ex 14 num mismatch");

        const newContent = `window.HM_DATA = ${JSON.stringify(data, null, 2)};`;
        fs.writeFileSync(path, newContent);
        console.log("File saved successfully.");

    } else {
        console.error("Section not found.");
    }
} catch (e) {
    console.error("Error repairing file:", e);
}
