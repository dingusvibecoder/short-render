import React from 'react';
import {Composition} from 'remotion';
import {BPlane} from './b-plane/Full';
export const Root: React.FC = () => <Composition id="BPlane" component={BPlane} width={1080} height={1920} fps={30} durationInFrames={1451} />;
