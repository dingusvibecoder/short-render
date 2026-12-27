import React from 'react';
import {Composition} from 'remotion';
import {Multiply} from './multiply/Full';
export const Root: React.FC = () => <Composition id="Multiply" component={Multiply} width={1080} height={1920} fps={30} durationInFrames={960} />;
