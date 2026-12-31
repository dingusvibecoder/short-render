import React from 'react';
import {Composition} from 'remotion';
import {StSobroke} from './st-sobroke/Full';
export const Root: React.FC = () => <Composition id="StSobroke" component={StSobroke} width={1080} height={1920} fps={30} durationInFrames={456} />;
