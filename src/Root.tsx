import React from 'react';
import {Composition} from 'remotion';
import {ExPlane} from './ex-plane/Full';
export const Root: React.FC = () => <Composition id="ExPlane" component={ExPlane} width={1080} height={1920} fps={30} durationInFrames={932} />;
