import React from 'react';
import {Composition} from 'remotion';
import {BCar} from './b-car/Full';
export const Root: React.FC = () => <Composition id="BCar" component={BCar} width={1080} height={1920} fps={30} durationInFrames={1524} />;
