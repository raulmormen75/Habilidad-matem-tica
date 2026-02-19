import { Routes, Route } from 'react-router-dom';
import { Navbar } from './components/layout/Navbar';
import { Home } from './pages/Home';
import { TopicView } from './pages/TopicView';
import { useEffect } from 'react';
import { useAppStore } from './store/useAppStore';

function App() {
    const { theme } = useAppStore();

    useEffect(() => {
        // Set data-theme attribute on html element for CSS variables
        document.documentElement.setAttribute('data-theme', theme);
        // Persist to localStorage
        localStorage.setItem('ifr-theme', theme);
    }, [theme]);

    return (
        <div className="min-h-screen flex flex-col" style={{ backgroundColor: 'var(--bg)' }}>
            <Navbar />

            <main className="flex-1 py-8">
                <div className="container">
                    <Routes>
                        <Route path="/" element={<Home />} />
                        <Route path="/topic/:topicId" element={<TopicView />} />
                    </Routes>
                </div>
            </main>

            {/* Footer */}
            <footer className="py-6 text-center text-sm" style={{ color: 'var(--text-muted)', borderTop: '1px solid var(--border)' }}>
                <div className="container">
                    <p>© 2026 Instituto Fernando Ramírez. Todos los derechos reservados.</p>
                </div>
            </footer>
        </div>
    );
}

export default App;
