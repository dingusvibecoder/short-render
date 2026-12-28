import React from 'react';
import {Composition} from 'remotion';
import {StMoon} from './st-moon/Full';
export const Root: React.FC = () => <Composition id="StMoon" component={StMoon} width={1080} height={1920} fps={30} durationInFrames={1114} />;
