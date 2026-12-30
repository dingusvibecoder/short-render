import React from 'react';
import {Composition} from 'remotion';
import {StVrocket} from './st-vrocket/Full';
export const Root: React.FC = () => <Composition id="StVrocket" component={StVrocket} width={1080} height={1920} fps={30} durationInFrames={928} />;
