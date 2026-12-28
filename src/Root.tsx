import React from 'react';
import {Composition} from 'remotion';
import {StYawn} from './st-yawn/Full';
export const Root: React.FC = () => <Composition id="StYawn" component={StYawn} width={1080} height={1920} fps={30} durationInFrames={1102} />;
