import React from 'react';
import {Composition} from 'remotion';
import {StCake} from './st-cake/Full';
export const Root: React.FC = () => <Composition id="StCake" component={StCake} width={1080} height={1920} fps={30} durationInFrames={1024} />;
