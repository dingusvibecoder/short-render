import React from 'react';
import {Composition} from 'remotion';
import {StCrace} from './st-crace/Full';
export const Root: React.FC = () => <Composition id="StCrace" component={StCrace} width={1080} height={1920} fps={30} durationInFrames={1566} />;
