import React from 'react';
import {Composition} from 'remotion';
import {StCrocket} from './st-crocket/Full';
export const Root: React.FC = () => <Composition id="StCrocket" component={StCrocket} width={1080} height={1920} fps={30} durationInFrames={1182} />;
