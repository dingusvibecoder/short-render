import React from 'react';
import {Composition} from 'remotion';
import {StClap} from './st-clap/Full';
export const Root: React.FC = () => <Composition id="StClap" component={StClap} width={1080} height={1920} fps={30} durationInFrames={1531} />;
