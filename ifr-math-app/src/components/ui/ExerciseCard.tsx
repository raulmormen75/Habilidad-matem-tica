import { useState } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import { CheckCircle, XCircle, ChevronRight } from 'lucide-react';
import confetti from 'canvas-confetti';
import { VisualExerciseRenderer } from '../visuals/VisualExerciseRenderer';
import { Exercise } from '../../types';

interface ExerciseCardProps {
    exercise: Exercise;
    onComplete: (isCorrect: boolean) => void;
    currentIndex?: number;
    totalExercises?: number;
}

// Confetti celebration
const fireConfetti = () => {
    confetti({
        particleCount: 100,
        spread: 70,
        origin: { y: 0.6 },
        colors: ['#1C1E5A', '#2CE51E', '#2B2F8F']
    });
};

// Animation variants
const cardVariants = {
    enter: { x: 40, opacity: 0 },
    center: { x: 0, opacity: 1 },
    exit: { x: -40, opacity: 0 }
};

const shakeVariants = {
    shake: {
        x: [0, -8, 8, -8, 8, 0],
        transition: { duration: 0.4 }
    }
};

export function ExerciseCard({ exercise, onComplete, currentIndex = 0, totalExercises = 1 }: ExerciseCardProps) {
    const [selectedOption, setSelectedOption] = useState<number | null>(null);
    const [isSubmitted, setIsSubmitted] = useState(false);
    const [shouldShake, setShouldShake] = useState(false);

    const isCorrect = selectedOption === exercise.correctAnswer;

    const handleSelect = (index: number) => {
        if (isSubmitted && isCorrect) return;
        setSelectedOption(index);
        setIsSubmitted(false);
        setShouldShake(false);
    };

    const checkAnswer = () => {
        if (selectedOption === null) return;
        setIsSubmitted(true);

        if (selectedOption === exercise.correctAnswer) {
            fireConfetti();
        } else {
            setShouldShake(true);
            setTimeout(() => setShouldShake(false), 500);
        }
    };

    const handleNext = () => {
        onComplete(isCorrect);
        setSelectedOption(null);
        setIsSubmitted(false);
    };

    return (
        <AnimatePresence mode="wait">
            <motion.div
                key={exercise.id}
                variants={cardVariants}
                initial="enter"
                animate="center"
                exit="exit"
                transition={{ type: "spring", stiffness: 300, damping: 30 }}
                className="card overflow-hidden"
            >
                {/* Header */}
                <div className="p-5 sm:p-6" style={{ borderBottom: '1px solid var(--border)' }}>
                    {/* Question */}
                    <h2 className="text-card-title mb-2" style={{ fontFamily: 'var(--font-heading)', color: 'var(--text)', lineHeight: '1.4' }}>
                        {exercise.question}
                    </h2>
                    <p className="text-small" style={{ color: 'var(--text-muted)' }}>
                        Selecciona una opción
                    </p>

                    {/* Visual (if any) */}
                    {exercise.visualParams && (
                        <div className="figure-container mt-5">
                            <VisualExerciseRenderer params={exercise.visualParams} />
                        </div>
                    )}
                </div>

                {/* Options */}
                <motion.div
                    className="p-5 sm:p-6"
                    style={{ display: 'flex', flexDirection: 'column', gap: '12px' }}
                    animate={shouldShake ? "shake" : ""}
                    variants={shakeVariants}
                >
                    {exercise.options.map((option, index) => {
                        const isSelected = selectedOption === index;
                        const showCorrect = isSubmitted && isSelected && index === exercise.correctAnswer;
                        const showIncorrect = isSubmitted && isSelected && index !== exercise.correctAnswer;
                        const visualOptionConfig = exercise.visualParams?.optionsConfig?.[index];
                        const letter = String.fromCharCode(65 + index);

                        let className = 'option-btn';
                        if (isSelected && !isSubmitted) className += ' selected';
                        if (showCorrect) className += ' correct';
                        if (showIncorrect) className += ' incorrect';

                        return (
                            <motion.button
                                key={index}
                                whileHover={{ scale: (isSubmitted && isCorrect) ? 1 : 1.01 }}
                                whileTap={{ scale: (isSubmitted && isCorrect) ? 1 : 0.99 }}
                                onClick={() => handleSelect(index)}
                                disabled={isSubmitted && isCorrect}
                                className={className}
                            >
                                <span className="option-letter">{letter}</span>

                                {visualOptionConfig ? (
                                    <span className="option-text flex-1 flex justify-center pointer-events-none">
                                        <VisualExerciseRenderer
                                            params={{
                                                ...exercise.visualParams!,
                                                config: { ...visualOptionConfig, isOption: true }
                                            }}
                                        />
                                    </span>
                                ) : (
                                    <span className="option-text">{option}</span>
                                )}

                                {showCorrect && <CheckCircle size={22} style={{ color: 'var(--success)', flexShrink: 0 }} />}
                                {showIncorrect && <XCircle size={22} style={{ color: 'var(--error)', flexShrink: 0 }} />}
                            </motion.button>
                        );
                    })}
                </motion.div>

                {/* Feedback & Actions */}
                <div className="p-5 sm:p-6" style={{ backgroundColor: 'var(--bg-secondary)', borderTop: '1px solid var(--border)' }}>
                    {/* Feedback Message */}
                    <AnimatePresence mode="wait">
                        {isSubmitted && !isCorrect && (
                            <motion.div
                                key="error"
                                initial={{ opacity: 0, y: 8 }}
                                animate={{ opacity: 1, y: 0 }}
                                exit={{ opacity: 0, y: -8 }}
                                className="mb-4 p-4 rounded-lg"
                                style={{ backgroundColor: 'var(--error-bg)', borderLeft: '4px solid var(--error)' }}
                            >
                                <p className="text-small font-medium" style={{ color: 'var(--error-text)' }}>
                                    <strong>Incorrecto.</strong> Intenta de nuevo.
                                </p>
                            </motion.div>
                        )}
                        {isSubmitted && isCorrect && (
                            <motion.div
                                key="success"
                                initial={{ opacity: 0, scale: 0.95 }}
                                animate={{ opacity: 1, scale: 1 }}
                                className="mb-4 p-4 rounded-lg"
                                style={{ backgroundColor: 'var(--success-bg)', borderLeft: '4px solid var(--success)' }}
                            >
                                <p className="text-small font-medium" style={{ color: 'var(--success-text)' }}>
                                    <strong>¡Correcto!</strong> {exercise.explanation}
                                </p>
                            </motion.div>
                        )}
                    </AnimatePresence>

                    {/* Action Buttons */}
                    <div className="flex items-center justify-end gap-3">
                        {!isCorrect ? (
                            <motion.button
                                whileTap={{ scale: 0.98 }}
                                onClick={checkAnswer}
                                disabled={selectedOption === null}
                                className="btn btn-primary"
                            >
                                Comprobar
                            </motion.button>
                        ) : (
                            <motion.button
                                initial={{ scale: 0.9 }}
                                animate={{ scale: 1 }}
                                whileTap={{ scale: 0.98 }}
                                onClick={handleNext}
                                className="btn btn-success"
                            >
                                Siguiente <ChevronRight size={18} />
                            </motion.button>
                        )}
                    </div>
                </div>
            </motion.div>
        </AnimatePresence>
    );
}
