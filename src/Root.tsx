import React from 'react';
import {Composition} from 'remotion';
import {Ocean} from './ocean/Full';
export const Root: React.FC = () => <Composition id="Ocean" component={Ocean} width={1080} height={1920} fps={30} durationInFrames={1200} />;
