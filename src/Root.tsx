import React from 'react';
import {Composition} from 'remotion';
import {Tall} from './tall/Full';
export const Root: React.FC = () => <Composition id="Tall" component={Tall} width={1080} height={1920} fps={30} durationInFrames={782} />;
