import React from 'react';
import {Composition} from 'remotion';
import {StTbanana} from './st-tbanana/Full';
export const Root: React.FC = () => <Composition id="StTbanana" component={StTbanana} width={1080} height={1920} fps={30} durationInFrames={1170} />;
