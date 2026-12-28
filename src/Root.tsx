import React from 'react';
import {Composition} from 'remotion';
import {StCpirate} from './st-cpirate/Full';
export const Root: React.FC = () => <Composition id="StCpirate" component={StCpirate} width={1080} height={1920} fps={30} durationInFrames={1114} />;
