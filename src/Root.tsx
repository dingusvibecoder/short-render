import React from 'react';
import {Composition} from 'remotion';
import {Marbles} from './marbles/Full';
export const Root: React.FC = () => <Composition id="Marbles" component={Marbles} width={1080} height={1920} fps={30} durationInFrames={1021} />;
