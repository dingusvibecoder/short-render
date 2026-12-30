import React from 'react';
import {Composition} from 'remotion';
import {StKschool} from './st-kschool/Full';
export const Root: React.FC = () => <Composition id="StKschool" component={StKschool} width={1080} height={1920} fps={30} durationInFrames={727} />;
