import React from 'react';
import {Composition} from 'remotion';
import {StVambul} from './st-vambul/Full';
export const Root: React.FC = () => <Composition id="StVambul" component={StVambul} width={1080} height={1920} fps={30} durationInFrames={923} />;
