import React from 'react';
import {Composition} from 'remotion';
import {StCtank} from './st-ctank/Full';
export const Root: React.FC = () => <Composition id="StCtank" component={StCtank} width={1080} height={1920} fps={30} durationInFrames={1082} />;
