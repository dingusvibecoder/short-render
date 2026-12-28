import React from 'react';
import {Composition} from 'remotion';
import {StCice} from './st-cice/Full';
export const Root: React.FC = () => <Composition id="StCice" component={StCice} width={1080} height={1920} fps={30} durationInFrames={1102} />;
