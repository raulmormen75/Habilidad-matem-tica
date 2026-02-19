import { VisualParams } from '../../types';
import { SequenceRenderer } from './SequenceRenderer';
import { RotationRenderer } from './RotationRenderer';
import { CountingRenderer } from './CountingRenderer';

interface VisualExerciseRendererProps {
    params: VisualParams;
}

export function VisualExerciseRenderer({ params }: VisualExerciseRendererProps) {
    if (!params) return null;

    // Merge subType into config for consistency
    const configWithSubType = {
        ...params.config,
        subType: params.subType
    };

    switch (params.type) {
        case 'sequence':
            return <SequenceRenderer config={configWithSubType} />;
        case 'rotation':
            return <RotationRenderer config={params.config || {}} />;
        case 'counting':
            return <CountingRenderer config={params.config || {}} />;
        default:
            return (
                <div className="p-4 bg-red-100 text-red-700 rounded-lg">
                    Tipo de ejercicio visual desconocido: {params.type}
                </div>
            );
    }
}
