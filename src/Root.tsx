import React from 'react';
import {Composition} from 'remotion';
import {StBoxes} from './st-boxes/Full';
export const Root: React.FC = () => <Composition id="StBoxes" component={StBoxes} width={1080} height={1920} fps={30} durationInFrames={562} />;
