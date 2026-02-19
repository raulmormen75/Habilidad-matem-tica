import { useMemo } from 'react';

// Cube dimensions
const TILE_WIDTH = 40;
const TILE_HEIGHT = 20;
const CUBE_HEIGHT = 35;

interface Point3D {
    x: number;
    y: number;
    z: number;
}

export function CountingRenderer({ config }: { config: any }) {
    const { cubes } = config || {};

    const sortedCubes = useMemo(() => {
        if (!cubes) return [];
        return [...cubes].sort((a: Point3D, b: Point3D) => {
            if (a.z !== b.z) return a.z - b.z;
            return (a.x + a.y) - (b.x + b.y);
        });
    }, [cubes]);

    const project = (x: number, y: number, z: number) => {
        const originX = 150;
        const originY = 120; // Moved down for vertical centering
        const screenX = originX + (x - y) * TILE_WIDTH;
        const screenY = originY + (x + y) * TILE_HEIGHT - (z * CUBE_HEIGHT);
        return { x: screenX, y: screenY };
    };

    const renderCube = (cube: Point3D, idx: number) => {
        const { x, y } = project(cube.x, cube.y, cube.z);

        // Top Face (Rhombus)
        const topPath = `
            M ${x} ${y - CUBE_HEIGHT} 
            L ${x + TILE_WIDTH} ${y - TILE_HEIGHT - CUBE_HEIGHT} 
            L ${x} ${y - 2 * TILE_HEIGHT - CUBE_HEIGHT} 
            L ${x - TILE_WIDTH} ${y - TILE_HEIGHT - CUBE_HEIGHT} 
            Z`;

        // Right Face
        const rightPath = `
            M ${x} ${y - CUBE_HEIGHT} 
            L ${x + TILE_WIDTH} ${y - TILE_HEIGHT - CUBE_HEIGHT} 
            L ${x + TILE_WIDTH} ${y - TILE_HEIGHT} 
            L ${x} ${y} 
            Z`;

        // Left Face
        const leftPath = `
            M ${x} ${y - CUBE_HEIGHT} 
            L ${x - TILE_WIDTH} ${y - TILE_HEIGHT - CUBE_HEIGHT} 
            L ${x - TILE_WIDTH} ${y - TILE_HEIGHT} 
            L ${x} ${y} 
            Z`;

        return (
            <g key={idx}>
                {/* Top face - brightest */}
                <path
                    d={topPath}
                    style={{ fill: 'var(--fig-fill-strong)', stroke: 'var(--fig-stroke-strong)', strokeWidth: 1.5 }}
                />
                {/* Right face - medium */}
                <path
                    d={rightPath}
                    style={{ fill: 'var(--fig-fill-muted)', stroke: 'var(--fig-stroke)', strokeWidth: 1.5 }}
                />
                {/* Left face - darkest */}
                <path
                    d={leftPath}
                    style={{ fill: 'var(--surface-2)', stroke: 'var(--fig-stroke)', strokeWidth: 1.5 }}
                />
            </g>
        );
    };

    return (
        <svg
            width="300"
            height="240"
            viewBox="0 0 300 240"
            preserveAspectRatio="xMidYMid meet"
            style={{ filter: 'drop-shadow(0 6px 14px var(--fig-shadow))' }}
        >
            {sortedCubes.map((cube, idx) => renderCube(cube, idx))}
        </svg>
    );
}
