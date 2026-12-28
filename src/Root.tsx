import React from 'react';
import {Composition} from 'remotion';
import {StXfire} from './st-xfire/Full';
export const Root: React.FC = () => <Composition id="StXfire" component={StXfire} width={1080} height={1920} fps={30} durationInFrames={1251} />;
