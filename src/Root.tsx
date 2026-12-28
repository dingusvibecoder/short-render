import React from 'react';
import {Composition} from 'remotion';
import {StXgap} from './st-xgap/Full';
export const Root: React.FC = () => <Composition id="StXgap" component={StXgap} width={1080} height={1920} fps={30} durationInFrames={1004} />;
