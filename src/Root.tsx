import React from 'react';
import {Composition} from 'remotion';
import {StCbox} from './st-cbox/Full';
export const Root: React.FC = () => <Composition id="StCbox" component={StCbox} width={1080} height={1920} fps={30} durationInFrames={1249} />;
