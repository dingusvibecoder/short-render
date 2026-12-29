import React from 'react';
import {Composition} from 'remotion';
import {StTdogbank} from './st-tdogbank/Full';
export const Root: React.FC = () => <Composition id="StTdogbank" component={StTdogbank} width={1080} height={1920} fps={30} durationInFrames={1096} />;
