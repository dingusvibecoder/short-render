import React from 'react';
import {Composition} from 'remotion';
import {StCbus} from './st-cbus/Full';
export const Root: React.FC = () => <Composition id="StCbus" component={StCbus} width={1080} height={1920} fps={30} durationInFrames={1026} />;
