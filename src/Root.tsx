import React from 'react';
import {Composition} from 'remotion';
import {StXfeel} from './st-xfeel/Full';
export const Root: React.FC = () => <Composition id="StXfeel" component={StXfeel} width={1080} height={1920} fps={30} durationInFrames={1166} />;
