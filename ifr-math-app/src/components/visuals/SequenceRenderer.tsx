export function SequenceRenderer({ config }: { config: any }) {
    const { subType, sequence, target, isOption } = config || {};

    // --- Linear Lines Logic ---
    if (subType === 'linear_lines') {
        // OPTION MODE: Show just one figure with `target` lines
        if (isOption && target !== undefined) {
            return (
                <svg width="80" height="80" viewBox="0 0 100 100" className="fig-svg-option">
                    {Array.from({ length: target }).map((_, i) => {
                        const spacing = 100 / (target + 1);
                        const x = spacing * (i + 1);
                        return (
                            <line
                                key={i}
                                x1={x} y1="10"
                                x2={x} y2="90"
                                style={{ stroke: 'var(--fig-accent)' }}
                                strokeWidth="4"
                                strokeLinecap="round"
                            />
                        );
                    })}
                </svg>
            );
        }

        // QUESTION MODE: Show full sequence + question mark
        return (
            <div className="flex gap-4 justify-center items-center flex-wrap">
                {sequence?.map((val: number, idx: number) => (
                    <div key={idx} className="flex flex-col items-center">
                        <span className="mb-2 text-xs font-bold" style={{ color: 'var(--text-muted)' }}>Fig {idx + 1}</span>
                        <svg width="100" height="100" viewBox="0 0 100 100" className="fig-svg">
                            <rect
                                x="2" y="2" width="96" height="96"
                                rx="8" ry="8"
                                style={{ fill: 'var(--fig-fill-muted)', stroke: 'var(--fig-stroke)', strokeWidth: 2 }}
                            />
                            {Array.from({ length: val }).map((_, i) => {
                                const spacing = 100 / (val + 1);
                                const x = spacing * (i + 1);
                                return (
                                    <line
                                        key={i}
                                        x1={x} y1="15"
                                        x2={x} y2="85"
                                        style={{ stroke: 'var(--fig-accent)' }}
                                        strokeWidth="4"
                                        strokeLinecap="round"
                                    />
                                );
                            })}
                        </svg>
                    </div>
                ))}
                <div className="flex flex-col items-center">
                    <span className="mb-2 text-xs font-bold" style={{ color: 'var(--fig-accent)' }}>?</span>
                    <div
                        className="w-[100px] h-[100px] flex items-center justify-center rounded-lg"
                        style={{
                            border: '2px dashed var(--fig-accent)',
                            background: 'var(--fig-fill-muted)'
                        }}
                    >
                        <span className="text-4xl font-bold" style={{ color: 'var(--fig-accent)' }}>?</span>
                    </div>
                </div>
            </div>
        );
    }

    // --- Quadrant Fill Logic ---
    if (subType === 'quadrant_fill') {
        const quadrants = [
            "M 50 50 L 50 0 A 50 50 0 0 1 100 50 Z", // NE (0)
            "M 50 50 L 100 50 A 50 50 0 0 1 50 100 Z", // SE (1)
            "M 50 50 L 50 100 A 50 50 0 0 1 0 50 Z",   // SW (2)
            "M 50 50 L 0 50 A 50 50 0 0 1 50 0 Z"      // NW (3)
        ];

        // OPTION MODE: Show just one quadrant
        if (isOption && target !== undefined) {
            return (
                <svg width="80" height="80" viewBox="0 0 100 100" className="fig-svg-option">
                    <circle cx="50" cy="50" r="48" style={{ stroke: 'var(--fig-stroke)', fill: 'var(--fig-fill-muted)' }} strokeWidth="2" />
                    <line x1="50" y1="0" x2="50" y2="100" style={{ stroke: 'var(--fig-stroke)' }} strokeWidth="1.5" />
                    <line x1="0" y1="50" x2="100" y2="50" style={{ stroke: 'var(--fig-stroke)' }} strokeWidth="1.5" />
                    <path d={quadrants[target]} style={{ fill: 'var(--fig-fill-strong)' }} />
                </svg>
            );
        }

        // QUESTION MODE: Show full sequence + question mark
        return (
            <div className="flex gap-4 justify-center items-center flex-wrap">
                {sequence?.map((qIdx: number, idx: number) => (
                    <div key={idx} className="flex flex-col items-center">
                        <span className="mb-2 text-xs font-bold" style={{ color: 'var(--text-muted)' }}>Fig {idx + 1}</span>
                        <svg width="100" height="100" viewBox="0 0 100 100" className="fig-svg">
                            <circle cx="50" cy="50" r="48" style={{ stroke: 'var(--fig-stroke-strong)', fill: 'var(--fig-fill-muted)' }} strokeWidth="2.2" />
                            <line x1="50" y1="2" x2="50" y2="98" style={{ stroke: 'var(--fig-stroke)' }} strokeWidth="1.5" />
                            <line x1="2" y1="50" x2="98" y2="50" style={{ stroke: 'var(--fig-stroke)' }} strokeWidth="1.5" />
                            <path d={quadrants[qIdx]} style={{ fill: 'var(--fig-fill-strong)' }} />
                        </svg>
                    </div>
                ))}
                <div className="flex flex-col items-center">
                    <span className="mb-2 text-xs font-bold" style={{ color: 'var(--fig-accent)' }}>?</span>
                    <div
                        className="w-[100px] h-[100px] rounded-full flex items-center justify-center"
                        style={{
                            border: '2px dashed var(--fig-accent)',
                            background: 'var(--fig-fill-muted)'
                        }}
                    >
                        <span className="text-4xl font-bold" style={{ color: 'var(--fig-accent)' }}>?</span>
                    </div>
                </div>
            </div>
        );
    }

    return <div style={{ color: 'var(--text-muted)' }}>Unknown Sequence Type</div>;
}
