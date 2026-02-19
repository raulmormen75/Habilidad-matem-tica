
const fs = require('fs');

try {
    const fileContent = fs.readFileSync('c:\\Users\\spart\\IFR\\Habilidad matemática\\ejercicios.js', 'utf8');

    // Evaluate the content to get the HM_DATA object
    // Since the file content is `window.HM_DATA = ...`, we need to mock window
    const window = {};
    eval(fileContent);

    const exercises = window.HM_DATA.sections[0].exercises;

    console.log(`Total exercises in Section 1: ${exercises.length}`);

    // Check exercises 11-15
    const targetExercises = exercises.filter(ex => parseInt(ex.num) >= 11 && parseInt(ex.num) <= 15);

    if (targetExercises.length === 0) {
        console.error("Exercises 11-15 not found!");
    } else {
        targetExercises.forEach(ex => {
            console.log(`Exercise ${ex.num}:`);
            console.log(`  Buttons count: ${ex.opciones.length}`);
            console.log(`  Options: ${JSON.stringify(ex.opciones)}`);
            if (ex.opciones.length === 4) {
                console.log("  [OK] Has 4 options.");
            } else {
                console.error("  [FAIL] Incorrect number of options.");
            }
        });
    }

} catch (error) {
    console.error("Error verifying exercises:", error);
}
