import React from 'react';
import {Composition} from 'remotion';
import {StTchair} from './st-tchair/Full';
export const Root: React.FC = () => <Composition id="StTchair" component={StTchair} width={1080} height={1920} fps={30} durationInFrames={1150} />;
