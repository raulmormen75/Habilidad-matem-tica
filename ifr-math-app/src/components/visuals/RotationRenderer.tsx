export function RotationRenderer({ config }: { config: any }) {
    const { shape, rotation, direction } = config || {};

    const getShapePath = (shapeType: string) => {
        switch (shapeType) {
            case 'L_shape':
                return "M 30 20 L 50 20 L 50 60 L 70 60 L 70 80 L 30 80 Z";
            case 'T_shape':
                return "M 30 20 L 70 20 L 70 40 L 60 40 L 60 80 L 40 80 L 40 40 L 30 40 Z";
            case 'arrow':
                return "M 50 20 L 80 50 L 60 50 L 60 80 L 40 80 L 40 50 L 20 50 Z";
            default:
                return "M 20 20 L 80 20 L 80 80 L 20 80 Z";
        }
    };

    // Option View: Just show the rotated shape
    if (config.isOption) {
        return (
            <svg width="80" height="80" viewBox="0 0 100 100" className="fig-svg-option">
                <g style={{ transformOrigin: '50px 50px', transform: `rotate(${rotation || 0}deg)` }}>
                    <path
                        d={getShapePath(shape)}
                        style={{ fill: 'var(--fig-fill-strong)', stroke: 'var(--fig-stroke-strong)', strokeWidth: 2 }}
                    />
                </g>
            </svg>
        );
    }

    // Question View
    return (
        <div className="flex flex-col items-center gap-6">
            <div className="flex flex-col md:flex-row items-center gap-6">

                {/* Original Shape */}
                <div className="flex flex-col items-center">
                    <span className="text-sm font-bold mb-2" style={{ color: 'var(--text-muted)' }}>Original</span>
                    <svg
                        width="120" height="120" viewBox="0 0 100 100"
                        className="fig-svg rounded-xl"
                        style={{ background: 'var(--fig-fill-muted)', border: '2px solid var(--fig-stroke)' }}
                    >
                        <path
                            d={getShapePath(shape)}
                            style={{ fill: 'var(--fig-fill-strong)', stroke: 'var(--fig-stroke-strong)', strokeWidth: 2 }}
                        />
                    </svg>
                </div>

                {/* Operation Arrow */}
                <div className="flex flex-col items-center">
                    <span className="text-2xl" style={{ color: 'var(--fig-stroke)' }}>➔</span>
                    <span className="text-xs font-bold" style={{ color: 'var(--fig-accent)' }}>
                        Girar {rotation}° {direction === 'clockwise' ? 'Horario' : 'Anti-horario'}
                    </span>
                </div>

                {/* Target Placeholder (Question Mark) */}
                <div className="flex flex-col items-center">
                    <span className="text-sm font-bold mb-2" style={{ color: 'var(--text-muted)' }}>Resultado</span>
                    <div
                        className="w-[120px] h-[120px] rounded-xl flex items-center justify-center"
                        style={{
                            border: '2px dashed var(--fig-accent)',
                            background: 'var(--fig-fill-muted)'
                        }}
                    >
                        <span className="text-5xl font-bold" style={{ color: 'var(--fig-accent)' }}>?</span>
                    </div>
                </div>

            </div>
        </div>
    );
}
