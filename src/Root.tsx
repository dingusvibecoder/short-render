import React from 'react';
import {Composition} from 'remotion';
import {StRnap} from './st-rnap/Full';
export const Root: React.FC = () => <Composition id="StRnap" component={StRnap} width={1080} height={1920} fps={30} durationInFrames={1001} />;
