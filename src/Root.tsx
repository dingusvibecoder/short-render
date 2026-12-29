import React from 'react';
import {Composition} from 'remotion';
import {StTfridge} from './st-tfridge/Full';
export const Root: React.FC = () => <Composition id="StTfridge" component={StTfridge} width={1080} height={1920} fps={30} durationInFrames={1147} />;
