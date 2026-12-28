import React from 'react';
import {Composition} from 'remotion';
import {StStill} from './st-still/Full';
export const Root: React.FC = () => <Composition id="StStill" component={StStill} width={1080} height={1920} fps={30} durationInFrames={1485} />;
