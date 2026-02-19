import { Link } from 'react-router-dom';
import { useAppStore } from '../../store/useAppStore';
import { Sun, Moon, Home } from 'lucide-react';

export function Navbar() {
    const { theme, toggleTheme } = useAppStore();

    return (
        <nav className="navbar">
            <div className="container">
                <div className="navbar-content">

                    {/* Left: Logo & Title */}
                    <Link to="/" className="navbar-logo">
                        <img
                            src="https://i.postimg.cc/G8VMfXhR/274744310_104329305530428_353308199971240379_n.jpg"
                            alt="Logo Instituto Fernando Ramírez"
                        />
                        <div className="hidden sm:block">
                            <div className="navbar-title">Instituto Fernando Ramírez</div>
                            <div className="navbar-subtitle">Habilidad Matemática</div>
                        </div>
                    </Link>

                    {/* Right: Actions */}
                    <div className="navbar-actions">
                        <Link to="/" className="navbar-btn">
                            <Home size={20} />
                            <span className="hidden sm:inline">Inicio</span>
                        </Link>

                        <button
                            onClick={toggleTheme}
                            className="navbar-btn"
                            aria-label={theme === 'light' ? 'Activar modo oscuro' : 'Activar modo claro'}
                        >
                            {theme === 'light' ? <Moon size={20} /> : <Sun size={20} />}
                        </button>
                    </div>
                </div>
            </div>
        </nav>
    );
}
