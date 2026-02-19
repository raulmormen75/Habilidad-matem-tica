import { create } from 'zustand';

// Get initial theme from localStorage or system preference
const getInitialTheme = (): 'light' | 'dark' => {
    if (typeof window !== 'undefined') {
        const stored = localStorage.getItem('ifr-theme');
        if (stored === 'light' || stored === 'dark') {
            return stored;
        }
        // Check system preference
        if (window.matchMedia?.('(prefers-color-scheme: dark)').matches) {
            return 'dark';
        }
    }
    return 'light';
};

interface AppState {
    theme: 'light' | 'dark';
    toggleTheme: () => void;
    completedExercises: string[];
    markExerciseAsCompleted: (exerciseId: string) => void;
}

export const useAppStore = create<AppState>((set) => ({
    theme: getInitialTheme(),
    toggleTheme: () => set((state) => {
        const newTheme = state.theme === 'light' ? 'dark' : 'light';
        return { theme: newTheme };
    }),
    completedExercises: [],
    markExerciseAsCompleted: (id) => set((state) => ({
        completedExercises: [...state.completedExercises, id]
    })),
}));
