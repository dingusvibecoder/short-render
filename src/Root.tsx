import React from 'react';
import {Composition} from 'remotion';
import {StXbrain} from './st-xbrain/Full';
export const Root: React.FC = () => <Composition id="StXbrain" component={StXbrain} width={1080} height={1920} fps={30} durationInFrames={1236} />;
