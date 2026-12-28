import React from 'react';
import {Composition} from 'remotion';
import {StXcap} from './st-xcap/Full';
export const Root: React.FC = () => <Composition id="StXcap" component={StXcap} width={1080} height={1920} fps={30} durationInFrames={1032} />;
