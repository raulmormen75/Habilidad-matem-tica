/** @type {import('tailwindcss').Config} */
export default {
    darkMode: 'class',
    content: [
        "./index.html",
        "./src/**/*.{js,ts,jsx,tsx}",
    ],
    theme: {
        extend: {
            colors: {
                ifr: {
                    blue: '#1C1E5A',       // Deep Blue (Primary)
                    dark: '#14143A',       // Dark Background
                    secondary: '#2B2F8F',  // Lighter Blue
                    accent: '#2CE51E',     // Bright Green
                }
            },
            fontFamily: {
                sans: ['Inter', 'sans-serif'],
                heading: ['Montserrat', 'sans-serif'],
            },
        },
    },
    plugins: [],
}
