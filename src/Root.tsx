import React from 'react';
import {Composition} from 'remotion';
import {StVking} from './st-vking/Full';
export const Root: React.FC = () => <Composition id="StVking" component={StVking} width={1080} height={1920} fps={30} durationInFrames={884} />;
