import React from 'react';
import {Composition} from 'remotion';
import {StDoors} from './st-doors/Full';
export const Root: React.FC = () => <Composition id="StDoors" component={StDoors} width={1080} height={1920} fps={30} durationInFrames={699} />;
