import React from 'react';
import {Composition} from 'remotion';
import {StDogmayor} from './st-dogmayor/Full';
export const Root: React.FC = () => <Composition id="StDogmayor" component={StDogmayor} width={1080} height={1920} fps={30} durationInFrames={1230} />;
