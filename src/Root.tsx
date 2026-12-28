import React from 'react';
import {Composition} from 'remotion';
import {StClimo} from './st-climo/Full';
export const Root: React.FC = () => <Composition id="StClimo" component={StClimo} width={1080} height={1920} fps={30} durationInFrames={1596} />;
