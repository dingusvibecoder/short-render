import React from 'react';
import {Composition} from 'remotion';
import {StVtank} from './st-vtank/Full';
export const Root: React.FC = () => <Composition id="StVtank" component={StVtank} width={1080} height={1920} fps={30} durationInFrames={913} />;
