import React from 'react';
import {Composition} from 'remotion';
import {StRstairs} from './st-rstairs/Full';
export const Root: React.FC = () => <Composition id="StRstairs" component={StRstairs} width={1080} height={1920} fps={30} durationInFrames={998} />;
