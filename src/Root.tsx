import React from 'react';
import {Composition} from 'remotion';
import {StTbless} from './st-tbless/Full';
export const Root: React.FC = () => <Composition id="StTbless" component={StTbless} width={1080} height={1920} fps={30} durationInFrames={1100} />;
