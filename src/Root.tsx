import React from 'react';
import {Composition} from 'remotion';
import {StXsun} from './st-xsun/Full';
export const Root: React.FC = () => <Composition id="StXsun" component={StXsun} width={1080} height={1920} fps={30} durationInFrames={1261} />;
