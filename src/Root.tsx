import React from 'react';
import {Composition} from 'remotion';
import {StTwhisper} from './st-twhisper/Full';
export const Root: React.FC = () => <Composition id="StTwhisper" component={StTwhisper} width={1080} height={1920} fps={30} durationInFrames={1076} />;
