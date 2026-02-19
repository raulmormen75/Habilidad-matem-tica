import { useState } from 'react';
import { useParams, useNavigate, Link } from 'react-router-dom';
import { ArrowLeft, Home } from 'lucide-react';
import { ExerciseCard } from '../components/ui/ExerciseCard';
import exercisesData from '../data/exercises.json';
import visualExercisesData from '../data/visual_exercises.json';
import { Topic } from '../types';
import { useAppStore } from '../store/useAppStore';

export function TopicView() {
    const { topicId } = useParams();
    const navigate = useNavigate();
    const [currentExerciseIndex, setCurrentExerciseIndex] = useState(0);
    const { markExerciseAsCompleted } = useAppStore();

    const allTopics = [...exercisesData, ...visualExercisesData] as Topic[];
    const topic = allTopics.find(t => t.id === topicId);

    if (!topic) {
        return (
            <div className="text-center py-16">
                <p style={{ color: 'var(--text-muted)' }}>Tema no encontrado</p>
                <Link to="/" className="btn btn-primary mt-4 inline-flex">Volver al inicio</Link>
            </div>
        );
    }

    const totalExercises = topic.exercises.length;
    const currentExercise = topic.exercises[currentExerciseIndex];

    const handleExerciseComplete = (isCorrect: boolean) => {
        if (isCorrect) {
            markExerciseAsCompleted(currentExercise.id);

            if (currentExerciseIndex < totalExercises - 1) {
                setCurrentExerciseIndex((prev) => prev + 1);
            } else {
                // Topic Completed
                alert("¡Tema completado! Felicidades.");
                navigate('/');
            }
        }
    };

    return (
        <div className="max-w-3xl mx-auto">
            {/* Header Bar */}
            <div className="flex items-center justify-between mb-6">
                {/* Left: Exit button */}
                <button
                    onClick={() => navigate('/')}
                    className="btn btn-ghost"
                    style={{ padding: '10px 16px' }}
                >
                    <ArrowLeft size={18} />
                    <span className="hidden sm:inline">Salir</span>
                </button>

                {/* Center: Progress */}
                <div className="flex items-center gap-3">
                    <span className="text-small font-medium" style={{ color: 'var(--text-secondary)' }}>
                        Pregunta {currentExerciseIndex + 1} de {totalExercises}
                    </span>
                    <div className="progress-bar hidden sm:block" style={{ width: '120px' }}>
                        <div className="progress-fill" style={{ width: `${((currentExerciseIndex + 1) / totalExercises) * 100}%` }} />
                    </div>
                </div>

                {/* Right: Home */}
                <Link to="/" className="btn btn-ghost btn-icon">
                    <Home size={20} />
                </Link>
            </div>

            {/* Exercise Card */}
            <ExerciseCard
                key={currentExercise.id}
                exercise={currentExercise}
                onComplete={handleExerciseComplete}
                currentIndex={currentExerciseIndex}
                totalExercises={totalExercises}
            />
        </div>
    );
}
