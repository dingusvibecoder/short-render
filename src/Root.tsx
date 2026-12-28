import React from 'react';
import {Composition} from 'remotion';
import {StHiccup} from './st-hiccup/Full';
export const Root: React.FC = () => <Composition id="StHiccup" component={StHiccup} width={1080} height={1920} fps={30} durationInFrames={1386} />;
