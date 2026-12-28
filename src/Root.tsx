import React from 'react';
import {Composition} from 'remotion';
import {StXbub} from './st-xbub/Full';
export const Root: React.FC = () => <Composition id="StXbub" component={StXbub} width={1080} height={1920} fps={30} durationInFrames={1049} />;
