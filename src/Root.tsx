import React from 'react';
import {Composition} from 'remotion';
import {StXgolf} from './st-xgolf/Full';
export const Root: React.FC = () => <Composition id="StXgolf" component={StXgolf} width={1080} height={1920} fps={30} durationInFrames={1321} />;
