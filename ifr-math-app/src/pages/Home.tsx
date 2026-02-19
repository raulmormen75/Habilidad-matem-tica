import { Link } from 'react-router-dom';
import { motion } from 'framer-motion';
import { ChevronRight, BookOpen } from 'lucide-react';
import exercisesData from '../data/exercises.json';
import visualExercisesData from '../data/visual_exercises.json';
import { Topic } from '../types';

export function Home() {
    const allTopics = [...exercisesData, ...visualExercisesData] as Topic[];

    // Sort topics by number
    allTopics.sort((a, b) => {
        const numA = parseInt(a.title.split('.')[0]) || 0;
        const numB = parseInt(b.title.split('.')[0]) || 0;
        return numA - numB;
    });

    return (
        <div>
            {/* Page Header */}
            <header className="mb-8">
                <h1 className="text-page-title mb-2" style={{ fontFamily: 'var(--font-heading)', color: 'var(--text)' }}>
                    Habilidad Matemática
                </h1>
                <p className="text-body" style={{ color: 'var(--text-secondary)' }}>
                    Entrenamiento ECOEMS 2026. Selecciona un tema para comenzar.
                </p>
            </header>

            {/* Topics Grid */}
            <div className="topics-grid">
                {allTopics.map((topic, index) => (
                    <TopicCard key={topic.id} topic={topic} index={index} />
                ))}
            </div>
        </div>
    );
}

interface TopicCardProps {
    topic: Topic;
    index: number;
}

function TopicCard({ topic, index }: TopicCardProps) {
    const exerciseCount = topic.exercises?.length || 10;
    const progress = 0; // TODO: Get from store

    return (
        <Link to={`/topic/${topic.id}`}>
            <motion.article
                initial={{ opacity: 0, y: 16 }}
                animate={{ opacity: 1, y: 0 }}
                transition={{ delay: index * 0.04, duration: 0.3 }}
                className="card card-interactive h-full flex flex-col p-5"
            >
                {/* Top Row: Topic Badge + Progress Badge */}
                <div className="flex items-center justify-between mb-3">
                    <span className="badge badge-accent">
                        Tema {index + 1}
                    </span>
                    <span className="badge badge-default">
                        {progress}%
                    </span>
                </div>

                {/* Title - NO underline */}
                <h2 className="text-card-title mb-2" style={{ fontFamily: 'var(--font-heading)', color: 'var(--text)' }}>
                    {topic.title}
                </h2>

                {/* Description - NO underline */}
                <p className="text-small mb-4 flex-grow" style={{ color: 'var(--text-secondary)' }}>
                    {topic.description}
                </p>

                {/* Footer Row */}
                <div className="mt-auto pt-4 flex items-center justify-between" style={{ borderTop: '1px solid var(--border)' }}>
                    <span className="text-muted flex items-center gap-1">
                        <BookOpen size={14} />
                        {exerciseCount} ejercicios
                    </span>
                    <span className="btn-cta flex items-center gap-1">
                        Empezar <ChevronRight size={16} />
                    </span>
                </div>

                {/* Progress bar */}
                <div className="progress-bar mt-3">
                    <div className="progress-fill" style={{ width: `${progress}%` }} />
                </div>
            </motion.article>
        </Link>
    );
}
