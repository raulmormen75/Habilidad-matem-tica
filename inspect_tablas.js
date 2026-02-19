
const fs = require('fs');

try {
    const fileContent = fs.readFileSync('c:\\Users\\spart\\IFR\\Habilidad matemática\\ejercicios.js', 'utf8');

    const window = {};
    eval(fileContent);

    // Find "Tablas con Números" section
    const tablasSection = window.HM_DATA.sections.find(s => s.name === "Tablas con Números");

    if (!tablasSection) {
        console.error("Section 'Tablas con Números' not found!");
    } else {
        console.log(`Exercises in '${tablasSection.name}': ${tablasSection.exercises.length}`);
        tablasSection.exercises.forEach((ex, index) => {
            console.log(`[Index ${index}] Num: ${ex.num}`);
            console.log(`   Enunciado start: ${ex.enunciado.substring(0, 50).replace(/\n/g, ' ')}...`);
            console.log(`   Options count: ${ex.opciones ? ex.opciones.length : 0}`);
            if (ex.opciones && ex.opciones.length > 0) {
                console.log(`   First Option: ${ex.opciones[0].label}) ${ex.opciones[0].text}`);
                console.log(`   Last Option: ${ex.opciones[ex.opciones.length - 1].label}) ${ex.opciones[ex.opciones.length - 1].text}`);
            }
            console.log("---------------------------------------------------");
        });
    }

} catch (error) {
    console.error("Error inspecting exercises:", error);
}
