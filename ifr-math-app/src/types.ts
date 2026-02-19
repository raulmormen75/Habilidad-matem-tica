export type ExerciseType = 'text' | 'visual';

export interface VisualParams {
    type: 'sequence' | 'rotation' | 'counting';
    subType?: string;
    config?: any; // The main problem configuration
    optionsConfig?: any[]; // Specific configurations for the 4 options (A, B, C, D)
}

export interface Exercise {
    id: string;
    number: number;
    question: string;
    options: string[]; // ["(A)", "(B)", "(C)", "(D)"] or similar
    correctAnswer: number; // Index 0-3
    explanation: string;
    visualParams?: VisualParams;
}

export interface Topic {
    id: string;
    title: string;
    description: string;
    exercises: Exercise[];
}
