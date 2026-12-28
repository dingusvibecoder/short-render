import React from 'react';
import {Composition} from 'remotion';
import {StXice} from './st-xice/Full';
export const Root: React.FC = () => <Composition id="StXice" component={StXice} width={1080} height={1920} fps={30} durationInFrames={1271} />;
