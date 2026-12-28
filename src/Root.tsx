import React from 'react';
import {Composition} from 'remotion';
import {StXwave} from './st-xwave/Full';
export const Root: React.FC = () => <Composition id="StXwave" component={StXwave} width={1080} height={1920} fps={30} durationInFrames={1321} />;
