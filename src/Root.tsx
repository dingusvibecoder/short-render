import React from 'react';
import {Composition} from 'remotion';
import {StKsleep} from './st-ksleep/Full';
export const Root: React.FC = () => <Composition id="StKsleep" component={StKsleep} width={1080} height={1920} fps={30} durationInFrames={927} />;
