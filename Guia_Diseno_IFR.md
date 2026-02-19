# IFR Design System Guide (2026)

Este documento define la fuente de verdad para el diseño de la Web App del Instituto Fernando Ramírez (IFR).

## 1. Paleta de Colores Institucional

### Colores Base
- **Azul Institucional Profundo:** `#1C1E5A` (Uso principal, Navbar, Botones primarios)
- **Azul Oscuro:** `#14143A` (Fondos en modo oscuro)
- **Azul Secundario:** `#2B2F8F` (Estados hover, elementos secundarios)
- **Verde Acento:** `#2CE51E` (Indicadores de éxito, iconos activos, highlights)
- **Blanco:** `#FFFFFF` (Texto en modo oscuro, fondo de tarjetas en modo oscuro)

### Mapeo de Temas (Light vs Dark)

| Elemento UI | Modo Claro (Light) | Modo Oscuro (Dark) |
| :--- | :--- | :--- |
| **Fondo Principal** | `#F2F2EE` (Marfil claro/Off-white) | `#14143A` (Azul Oscuro) |
| **Fondo de Tarjetas (Cards)** | `#FFFFFF` | `#1C1E5A` (Azul Profundo) |
| **Texto Principal** | `#0B0B0B` (Negro Profundo) | `#FFFFFF` (Blanco) |
| **Texto Secundario** | `#2E2E2E` (Grafito) | `#D1D5DB` (Gris claro) |
| **Borde / Separador** | `#E5E7EB` | `#2B2F8F` |
| **Acento / Éxito** | `#2CE51E` | `#2CE51E` |

## 2. Tipografía

- **Familia Principal (Títulos):** `Montserrat` o `Poppins` (Sans-serif, geométrica, moderna).
- **Familia Cuerpo (Lectura):** `Inter` o `Nunito` (Legibilidad alta para explicaciones largas).
- **Estilo:** Limpio, con buen espaciado (leading-relaxed) para facilitar la lectura en jóvenes.

## 3. Componentes UI

### Botones
- **Primario:** Fondo `#1C1E5A`, Texto `#FFFFFF`. Border Radius: `rounded-lg` o `rounded-xl` (Estilo moderno 2026).
- **Secundario:** Borde `#1C1E5A` (2px), Texto `#1C1E5A`.
- **Acción/Next:** Fondo `#2CE51E` (si se quiere destacar avance), Texto `#1C1E5A` (para alto contraste).

### Feedback Visual
- **Correcto:** Animación de confeti + Borde verde `#2CE51E` brillante.
- **Incorrecto:** Animación de vibración (shake) + Borde rojo suave (ej. `#EF4444`).

## 4. Assets Gráficos
- **Logo:** `https://i.postimg.cc/G8VMfXhR/274744310_104329305530428_353308199971240379_n.jpg`
- **Iconografía:** Usar íconos minimalistas (tipo Heroicons o Lucide React). En modo oscuro, los íconos deben ser blancos o verdes (#2CE51E).