import React from 'react';
import {Composition} from 'remotion';
import {StRsneeze} from './st-rsneeze/Full';
export const Root: React.FC = () => <Composition id="StRsneeze" component={StRsneeze} width={1080} height={1920} fps={30} durationInFrames={982} />;
