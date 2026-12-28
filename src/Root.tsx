import React from 'react';
import {Composition} from 'remotion';
import {StXcan} from './st-xcan/Full';
export const Root: React.FC = () => <Composition id="StXcan" component={StXcan} width={1080} height={1920} fps={30} durationInFrames={1441} />;
